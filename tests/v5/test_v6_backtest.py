from __future__ import annotations

from dataclasses import replace
from datetime import UTC, datetime, timedelta

import numpy as np
import pandas as pd

from bottrade.v5.v6_backtest import (
    V6StrategyConfig,
    format_ablation_markdown,
    run_v6_ablation_suite,
    run_v6_backtest,
)


def _synthetic_market(n_bars: int = 1600) -> dict[str, pd.DataFrame]:
    start = datetime(2024, 1, 1, 0, 0, tzinfo=UTC)
    times = [start + timedelta(hours=i) for i in range(n_bars)]
    as_ofs = [t + timedelta(hours=1) for t in times]

    # Build distinct multi-phase trends (down -> rally -> up) to exercise LONG, SHORT, stops, and locks
    btc = np.concatenate(
        [
            np.linspace(100.0, 140.0, 500),
            np.linspace(140.0, 95.0, 600),
            np.linspace(95.0, 155.0, n_bars - 1100),
        ]
    )
    eth = np.concatenate(
        [
            np.linspace(200.0, 120.0, 800),
            np.linspace(120.0, 145.0, 120),  # Bear-market bounce (LONG while MACRO_BEAR)
            np.linspace(145.0, 100.0, n_bars - 920),
        ]
    )
    sol = np.full(n_bars, 50.0)

    out: dict[str, pd.DataFrame] = {}
    for sym, close in (("BTCUSDT", btc), ("ETHUSDT", eth), ("SOLUSDT", sol)):
        high = close * 1.008
        low = close * 0.992
        # Inject one sharp intra-hour wick mid-trend that recovers by bar close
        high[700] = close[700] * 1.07
        low[1300] = close[1300] * 0.93
        out[sym] = pd.DataFrame(
            {
                "open_time": pd.to_datetime(times, utc=True),
                "as_of": pd.to_datetime(as_ofs, utc=True),
                "open": close,
                "high": high,
                "low": low,
                "close": close,
                "is_closed": np.ones(n_bars, dtype=bool),
            }
        )
    return out


def test_v6_backtest_runs_deterministically_and_respects_bear_long_gate() -> None:
    market = _synthetic_market()
    prod_cfg = V6StrategyConfig(name="V6.1_Production")
    res_prod = run_v6_backtest(market, prod_cfg, start_date="2024-02-05", end_date="2024-03-08")
    res_prod_2 = run_v6_backtest(market, prod_cfg, start_date="2024-02-05", end_date="2024-03-08")

    assert res_prod.metrics == res_prod_2.metrics
    assert res_prod.alignment_metrics["MACRO_BEAR_LONG"]["trades"] == 0
    assert not res_prod.equity_curve.empty
    assert (res_prod.equity_curve["equity"] > 0).all()

    # Allowing bear longs enables MACRO_BEAR_LONG entries on ETH's bear bounce
    allow_cfg = replace(prod_cfg, name="AllowBearLong", counter_trend_bear_long_scale=0.45)
    res_allow = run_v6_backtest(market, allow_cfg, start_date="2024-02-05", end_date="2024-03-08")
    assert res_allow.alignment_metrics["MACRO_BEAR_LONG"]["trades"] >= 1


def test_v6_backtest_hybrid_closed_chandelier_ignores_7pct_intrabar_wick() -> None:
    market = _synthetic_market()
    hybrid = V6StrategyConfig(name="Hybrid", intrabar_stop_check=False, intrabar_hard_stop=True)
    intrabar = replace(hybrid, name="Intrabar", intrabar_stop_check=True)

    res_h = run_v6_backtest(market, hybrid, start_date="2024-01-25", end_date="2024-03-08")
    res_i = run_v6_backtest(market, intrabar, start_date="2024-01-25", end_date="2024-03-08")

    # Hybrid closed-bar Chandelier should avoid the synthetic 7% wick stop-out
    assert res_h.metrics["closed_trades"] <= res_i.metrics["closed_trades"]
    assert res_h.metrics["total_return_pct"] != res_i.metrics["total_return_pct"]


def test_v6_ablation_suite_and_markdown_formatting() -> None:
    market = _synthetic_market()
    cfgs = [
        V6StrategyConfig(name="V6.1_Production"),
        V6StrategyConfig(name="V6.0_Intrabar", counter_trend_bear_long_scale=0.45, intrabar_stop_check=True),
    ]
    rows = run_v6_ablation_suite(
        market,
        configs=cfgs,
        is_start="2024-01-25",
        is_end="2024-02-15",
        oos_start="2024-02-16",
        oos_end="2024-03-08",
    )
    assert len(rows) == 2
    md = format_ablation_markdown(rows)
    assert "V6.1_Production" in md
    assert "V6.0_Intrabar" in md
    assert "Stress 32bps" in md
