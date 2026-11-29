"""Compact V3 archive: export, deterministic rebuild and scoring on the rebuilt journal."""
import gzip
import hashlib
import json
from pathlib import Path

import pytest

from src.config import PROJECT_ROOT
from src.ssi_api import v3_rebuild
from src.ssi_api.v3_sample import save_v3_sample

REAL = PROJECT_ROOT / "evidence" / "v3_replay"


@pytest.fixture()
def recorded(tmp_path):
    database = tmp_path / "original.sqlite"
    result = save_v3_sample(database)  # synthetic run with a disconnect and a new baseline
    return database, result["run"]


def test_rebuild_reproduces_every_event_of_the_original_journal(recorded, tmp_path):
    original, run = recorded
    exported = v3_rebuild.export_archive(original, run, tmp_path / "run.jsonl.gz")
    assert exported["counts"]["ssiRaw"] > 0 and exported["counts"]["universe"] >= 2
    rebuilt = v3_rebuild.rebuild(tmp_path / "run.jsonl.gz", tmp_path / "rebuilt.sqlite")
    assert rebuilt["counts"]["merged"] > 0 and rebuilt["counts"]["decode_errors"] == 0
    check = v3_rebuild.compare(original, tmp_path / "rebuilt.sqlite", run)
    assert check["identical"], check
    assert set(check["channels"]) >= {"ssiRaw", "ssiDecoded", "ssiMerged", "universe", "connection"}


def test_archive_keeps_only_received_information_and_is_byte_stable(recorded, tmp_path):
    original, run = recorded
    first = v3_rebuild.export_archive(original, run, tmp_path / "a.jsonl.gz")
    second = v3_rebuild.export_archive(original, run, tmp_path / "other-name.jsonl.gz")
    assert first["sha256"] == second["sha256"]
    with gzip.open(tmp_path / "a.jsonl.gz", "rt", encoding="utf-8") as handle:
        header = json.loads(handle.readline())
        records = [json.loads(line) for line in handle]
    assert header["format"] == v3_rebuild.FORMAT and header["run"] == run
    assert {channel for _, channel, _ in records} <= set(v3_rebuild.KEPT)
    assert not [p for _, c, p in records if c == "connection" and p.get("state") in v3_rebuild.OUTCOMES]


def test_rebuild_refuses_a_store_that_already_holds_the_run(recorded, tmp_path):
    original, run = recorded
    v3_rebuild.export_archive(original, run, tmp_path / "run.jsonl.gz")
    with pytest.raises(v3_rebuild.ArchiveError):
        v3_rebuild.rebuild(tmp_path / "run.jsonl.gz", original)


@pytest.mark.parametrize("lines", [
    [{"format": "other", "source": "ssi", "run": "x"}],
    [{"format": v3_rebuild.FORMAT, "source": "neo", "run": "x"}],
    [{"format": v3_rebuild.FORMAT, "source": "ssi", "run": "x"}, ["2026-11-09T13:00:00+07:00", "ssiMerged", {}]],
])
def test_malformed_archives_are_rejected(tmp_path, lines):
    path = tmp_path / "bad.jsonl.gz"
    with gzip.open(path, "wt", encoding="utf-8") as handle:
        handle.write("\n".join(json.dumps(line) for line in lines) + "\n")
    with pytest.raises(v3_rebuild.ArchiveError):
        header, records = v3_rebuild.read_archive(path)
        list(records)


def test_scores_on_rebuilt_journal_match_the_original(recorded, tmp_path):
    original, run = recorded
    v3_rebuild.export_archive(original, run, tmp_path / "run.jsonl.gz")
    v3_rebuild.rebuild(tmp_path / "run.jsonl.gz", tmp_path / "rebuilt.sqlite")
    for at in ("2026-11-04T10:00:20+07:00", "2026-11-04T10:00:45+07:00", "2026-11-04T10:01:05+07:00"):
        _, a, reasons_a = v3_rebuild.score_at(original, run, at)
        _, b, reasons_b = v3_rebuild.score_at(tmp_path / "rebuilt.sqlite", run, at)
        columns = ["symbol", "rank", "total_score"]
        assert a[columns].sort_values("symbol").reset_index(drop=True).equals(b[columns].sort_values("symbol").reset_index(drop=True))
        assert reasons_a == reasons_b


def test_committed_real_archive_matches_its_manifest():
    manifest = json.loads((REAL / "manifest.json").read_text(encoding="utf-8"))
    archive = REAL / manifest["archive"]["file"]
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == manifest["archive"]["sha256"]
    header, records = v3_rebuild.read_archive(archive)
    assert header["source"] == "ssi" and header["run"] == manifest["run"]
    assert manifest["rebuild_check"]["identical"] is True


def test_long_run_timeline_samples_one_data_point_per_minute(recorded):
    from src.data.ssi_journal import LIFECYCLE, SSIJournal
    original, run = recorded
    with SSIJournal(original) as journal:
        full = journal.timeline(run, limit=1000)
        sampled = journal.timeline(run, limit=12)
    assert len(full) > 12 and len(sampled) <= 12
    data = [p["received_at"][:16] for p in sampled if p["channel"] == "ssiDecoded"]
    assert data and len(data) == len(set(data))
    assert all(p["state"] in LIFECYCLE for p in sampled if p["channel"] == "connection")
    assert [p["event_id"] for p in sampled] == sorted(p["event_id"] for p in sampled)
