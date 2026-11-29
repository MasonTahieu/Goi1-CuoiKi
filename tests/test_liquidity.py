"""Relative liquidity: today's matched value against the stock's own previous sessions."""
import pandas as pd
import pytest

from src.analytics.liquidity import relative_liquidity, size_check, turnover_table


def frame(values):
    rows = []
    for day, by_symbol in values.items():
        rows.append({"tradingDate": day, "symbol": "VN30", "index_group": "INDEX", "totalTradingValue": 1e12})
        for symbol, value in by_symbol.items():
            rows.append({"tradingDate": day, "symbol": symbol, "index_group": "VN30", "totalTradingValue": value})
    return pd.DataFrame(rows)


DAYS = [f"2026-11-{d:02d}" for d in range(1, 13)]


def test_relative_is_today_over_previous_window_mean_and_skips_the_index_row():
    data = {day: {"AAA": 100.0, "BBB": 50.0} for day in DAYS[:10]}
    data[DAYS[10]] = {"AAA": 300.0, "BBB": 25.0}
    table = turnover_table(frame(data))
    assert list(table.columns) == ["AAA", "BBB"]
    result = relative_liquidity(table, DAYS[10], window=10)
    assert result["AAA"] == pytest.approx((3.0, 100.0)) and result["BBB"] == pytest.approx((0.5, 50.0))


def test_missing_history_or_bad_values_give_no_relative():
    data = {day: {"AAA": 100.0, "BBB": 50.0} for day in DAYS[:11]}
    data[DAYS[4]]["BBB"] = None          # a gap inside the window
    data[DAYS[10]]["AAA"] = -5           # invalid value today
    table = turnover_table(frame(data))
    result = relative_liquidity(table, DAYS[10], window=10)
    assert result == {"AAA": (None, None), "BBB": (None, None)}
    assert relative_liquidity(table, DAYS[3], window=10)["AAA"] == (None, None)  # not enough sessions yet
    assert relative_liquidity(table, "2026-12-31") == {}


def test_size_check_reports_persistence_of_absolute_turnover():
    symbols = [f"S{i:02d}" for i in range(12)]
    data = {day: {s: 1000.0 * (i + 1) * (1 + 0.01 * n) for i, s in enumerate(symbols)} for n, day in enumerate(DAYS)}
    report = size_check(turnover_table(frame(data)), window=10)
    assert report["mean_absolute_vs_previous_day"] == pytest.approx(1.0)
    assert report["days_with_relative"] == 2
