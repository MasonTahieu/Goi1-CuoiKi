"""Relative liquidity: today's matched value against the stock's own recent average.

The daily-v2 liquidity factor ranks matched value in VND, so it largely measures company size:
the same large caps lead every day. Relative liquidity asks a different question, "is this stock
trading more than usual?", by dividing today's matched value by the mean of the previous
``window`` sessions of the same stock. It is shown beside the score as context and is not part of
the daily-v2 total score.
"""
import math

import numpy as np
import pandas as pd

WINDOW = 10


def _value(raw):
    try:
        number = float(raw)
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) and number > 0 else None


def turnover_table(frame):
    """Matched value per (trading day, symbol) of VN30 members; the index's own row is excluded."""
    if frame.empty:
        return pd.DataFrame()
    data = frame[frame["index_group"].eq("VN30") & frame["symbol"].ne("VN30")]
    values = data.assign(value=[_value(v) for v in data["totalTradingValue"]])
    return values.pivot_table(index="tradingDate", columns="symbol", values="value", aggfunc="last").sort_index()


def relative_liquidity(table, day, window=WINDOW):
    """{symbol: (relative, average)} for ``day``; None when any of the previous ``window`` sessions is missing."""
    if table.empty or day not in table.index:
        return {}
    position = table.index.get_loc(day)
    if position < window:
        return {symbol: (None, None) for symbol in table.columns}
    history, today = table.iloc[position - window:position], table.iloc[position]
    result = {}
    for symbol in table.columns:
        past, value = history[symbol], today[symbol]
        if past.isna().any() or pd.isna(value):
            result[symbol] = (None, None)
            continue
        average = float(past.mean())
        result[symbol] = (float(value) / average, average)
    return result


def _spearman(a, b):
    pair = pd.DataFrame({"a": a, "b": b}).dropna()
    if len(pair) < 10:
        return None
    x, y = pair["a"].rank().to_numpy(float), pair["b"].rank().to_numpy(float)
    return None if np.std(x) == 0 or np.std(y) == 0 else float(np.corrcoef(x, y)[0, 1])


def size_check(table, window=WINDOW):
    """Per day: does absolute matched value just repeat yesterday's size ranking, and how does it relate to relative liquidity?"""
    rows = []
    for position, day in enumerate(table.index):
        if position == 0:
            continue
        today, previous = table.iloc[position], table.iloc[position - 1]
        relative = relative_liquidity(table, day, window)
        rows.append({"date": day,
                     "absolute_vs_previous_day": _spearman(today, previous),
                     "absolute_vs_relative": _spearman(today, pd.Series({s: r for s, (r, _) in relative.items()}))})
    frame = pd.DataFrame(rows)
    mean = lambda column: float(frame[column].dropna().mean()) if not frame.empty and frame[column].notna().any() else None
    return {"window": window, "days": int(len(table.index)),
            "days_with_relative": int(frame["absolute_vs_relative"].notna().sum()) if not frame.empty else 0,
            "mean_absolute_vs_previous_day": mean("absolute_vs_previous_day"),
            "mean_absolute_vs_relative": mean("absolute_vs_relative"), "per_day": rows}
