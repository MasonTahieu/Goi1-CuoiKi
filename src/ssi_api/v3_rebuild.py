"""Compact archive of a recorded FastConnect V3 run and a deterministic rebuild of its journal.

A live journal is large (about 1.2 GB for one 90-minute half session) because every frame is
stored three times: as the retained raw frame (``ssiRaw``), as the decoded patch (``ssiDecoded``)
and as the merged per-symbol state (``ssiMerged``). Only the first is information; the other two
are computed. The archive therefore keeps, in journal order:

* ``ssiRaw`` frames exactly as journaled (already reduced to fields the decoder reads),
* ``universe`` events (members of each connection),
* ``connection`` lifecycle events (connecting, connected, disconnected, decode_error, ...).

``rebuild`` feeds the archive through the same decoder and ``PatchState`` merge as live
collection and writes through the same ``EventStore``. With the same run id the rebuilt events
get the same SHA-256 fingerprints, so ``compare`` can check the rebuild event for event against
the original journal.
"""
import gzip
import hashlib
import json
from pathlib import Path
import sqlite3

from src.data.ssi_journal import BufferedSink
from src.data.store import EventStore, timestamp
from src.ssi_api import v3_decoder
from src.ssi_api.decoder import DecodeError
from src.ssi_api.stream_collector import PatchState

FORMAT = "ssi-v3-raw-archive-1"
# Connection events that collect_stream emits as the outcome of a merge; rebuild recomputes them.
OUTCOMES = {"duplicate", "outside_universe", "market_mismatch", "source_time_missing", "wrong_day",
            "source_time_in_future", "no_new_fields"}
KEPT = ("ssiRaw", "universe", "connection")


class ArchiveError(ValueError):
    pass


def _open_ro(path):
    path = Path(path).resolve()
    if not path.is_file():
        raise ArchiveError("Không tìm thấy kho nhật ký SQLite.")
    return sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def export_archive(db, run, output):
    """Write the compact archive of ``run`` as gzip JSON lines; returns counts and SHA-256."""
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    counts = {channel: 0 for channel in KEPT}
    with _open_ro(db) as conn:
        found = conn.execute("SELECT source, MIN(received_at), MAX(received_at) FROM events WHERE run=?", (run,)).fetchone()
        if not found or found[0] is None:
            raise ArchiveError("Lần thu thập không có trong kho.")
        source, first, last = found
        header = {"format": FORMAT, "run": run, "source": source, "profile": "fastconnect_v3",
                  "first_received_at": first, "last_received_at": last}
        rows = conn.execute("SELECT received_at, channel, payload FROM events WHERE run=? AND channel IN (?,?,?) ORDER BY id",
                            (run, *KEPT))
        # No file name and mtime=0 in the gzip header: exporting twice gives byte-identical archives.
        with open(output, "wb") as raw, gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0, compresslevel=9) as handle:
            handle.write((json.dumps(header, ensure_ascii=False, sort_keys=True) + "\n").encode())
            for received_at, channel, payload in rows:
                data = json.loads(payload)
                if channel == "connection" and data.get("state") in OUTCOMES:
                    continue
                counts[channel] += 1
                handle.write((json.dumps([received_at, channel, data], ensure_ascii=False, sort_keys=True) + "\n").encode())
    return {"output": str(output), "sha256": _sha256(output), "bytes": output.stat().st_size, "header": header, "counts": counts}


def read_archive(path):
    """Header and an iterator of ``(received_at, channel, payload)`` records."""
    handle = gzip.open(path, "rt", encoding="utf-8")
    try:
        header = json.loads(handle.readline())
    except (OSError, ValueError):
        handle.close()
        raise ArchiveError("Tệp lưu trữ không đọc được.") from None
    if not isinstance(header, dict) or header.get("format") != FORMAT or header.get("source") not in {"ssi", "synthetic"}:
        handle.close()
        raise ArchiveError("Tệp lưu trữ không đúng định dạng nhật ký V3.")

    def records():
        with handle:
            for number, line in enumerate(handle, start=2):
                try:
                    received_at, channel, payload = json.loads(line)
                except ValueError:
                    raise ArchiveError(f"Dòng {number} của tệp lưu trữ bị hỏng.") from None
                if channel not in KEPT or not isinstance(payload, dict):
                    raise ArchiveError(f"Dòng {number} có kênh hoặc nội dung không hợp lệ.")
                yield received_at, channel, payload
    return header, records()


def rebuild(archive, db, *, batch_size=256):
    """Recreate the full journal (raw, decoded, merged, outcomes) of the archived run in ``db``."""
    header, records = read_archive(archive)
    source, run = header["source"], header["run"]
    db = Path(db)
    if db.exists():
        with _open_ro(db) as conn:
            if conn.execute("SELECT 1 FROM sqlite_master WHERE name='events'").fetchone() and \
                    conn.execute("SELECT 1 FROM events WHERE run=? LIMIT 1", (run,)).fetchone():
                raise ArchiveError("Kho đích đã có lần thu thập này; chọn tệp kho mới.")
    store = EventStore(db)
    sink = BufferedSink(store, batch_size=batch_size)
    counts = {k: 0 for k in ("frames", "decoded", "merged", "rejected", "decode_errors")}
    merger = None

    def emit(channel, payload, at):
        sink(source=source, run=run, received_at=at, channel=channel, payload=payload)
    try:
        for received_at, channel, payload in records:
            if channel == "universe":
                merger = PatchState(payload["members"], timestamp(received_at).date())
                emit(channel, payload, received_at)
            elif channel == "connection":
                if payload.get("state") in {"connecting", "disconnected", "adapter_error", "auth_failed", "stopped"}:
                    merger = None  # collect_stream never carries a baseline across a connection gap
                emit(channel, payload, received_at)
            else:
                if merger is None:
                    raise ArchiveError("Gói dữ liệu nằm ngoài một kết nối có danh sách mã.")
                epoch = payload["connection_epoch"]
                counts["frames"] += 1
                emit("ssiRaw", payload, received_at)
                try:
                    decoded = v3_decoder.decode_v3(payload["message"], received_at=received_at, source=source)
                except DecodeError:
                    counts["decode_errors"] += 1  # live collection would not have journaled this frame
                    continue
                for item in v3_decoder.fan_out(decoded, merger.members):
                    item = {k: v for k, v in item.items() if k != "scope"}
                    counts["decoded"] += 1
                    emit("ssiDecoded", {**item, "connection_epoch": epoch}, received_at)
                    state, outcome = merger.apply(item)
                    if outcome == "merged":
                        counts["merged"] += 1
                        emit("ssiMerged", {**state, "connection_epoch": epoch}, received_at)
                    else:
                        counts["rejected"] += 1
                        emit("connection", {"state": outcome, "connection_epoch": epoch}, received_at)
        sink.flush()
    finally:
        store.close()
    return {"run": run, "source": source, "database": str(db), "counts": counts}


def score_at(db, run, as_of):
    """Four-factor ranking of a rebuilt real journal at ``as_of`` (replay -> quality -> ranking).

    Scoring is enabled because the recorded day passed the five checks of docs/V3_KET_NOI.md §4
    (units, matched value and foreign totals reconciled with REST at the 09/11 close, session flags
    observed). Quality rules still apply: outside LO, stale or incomplete stocks are not ranked.
    """
    from src.analytics.sessions import report_frame
    from src.ranking.engine import rank_groups
    from src.ssi_api.replay import replay
    report = replay(db, run, as_of=as_of)
    frame = report_frame(report)
    ranked = rank_groups(frame, semantics_verified=True) if not frame.empty else frame
    reasons = {row["symbol"]: row["reasons"] for row in report["rows"]}
    return report, ranked, reasons


def compare(original, rebuilt, run):
    """Event-for-event check: per-channel counts and fingerprints present on only one side."""
    def fingerprints(path):
        with _open_ro(path) as conn:
            rows = conn.execute("SELECT channel, fingerprint FROM events WHERE run=?", (run,)).fetchall()
        result = {}
        for channel, fingerprint in rows:
            result.setdefault(channel, set()).add(fingerprint)
        return result
    left, right = fingerprints(original), fingerprints(rebuilt)
    channels = {}
    for channel in sorted(set(left) | set(right)):
        a, b = left.get(channel, set()), right.get(channel, set())
        channels[channel] = {"original": len(a), "rebuilt": len(b), "only_original": len(a - b), "only_rebuilt": len(b - a)}
    identical = all(v["only_original"] == 0 and v["only_rebuilt"] == 0 for v in channels.values())
    return {"run": run, "identical": identical, "channels": channels}
