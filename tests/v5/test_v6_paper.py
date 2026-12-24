from __future__ import annotations

import json
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from bottrade.config import load_config
from bottrade.domain import Asset
from bottrade.v5.config import V5Config
from bottrade.v5.paper import V6_ENGINE_VERSION, PaperTradingV5


def _make_klines(
    prices: np.ndarray,
    *,
    start: datetime,
    unclosed_tail_price: float | None = None,
) -> pd.DataFrame:
    n = len(prices)
    open_times = [start + timedelta(hours=i) for i in range(n)]
    as_ofs = [t + timedelta(hours=1) for t in open_times]
    df = pd.DataFrame(
        {
            "open_time": pd.to_datetime(open_times, utc=True),
            "open": prices,
            "high": prices * 1.006,
            "low": prices * 0.994,
            "close": prices,
            "volume": np.full(n, 1000.0),
            "close_time": pd.to_datetime(as_ofs, utc=True),
            "quote_volume": prices * 1000.0,
            "trade_count": np.full(n, 500),
            "taker_buy_base_volume": np.full(n, 500.0),
            "taker_buy_quote_volume": prices * 500.0,
            "as_of": pd.to_datetime(as_ofs, utc=True),
            "is_closed": np.ones(n, dtype=bool),
        }
    )
    if unclosed_tail_price is not None:
        t_open = open_times[-1] + timedelta(hours=1)
        t_close = t_open + timedelta(hours=1)
        extra = pd.DataFrame(
            {
                "open_time": [pd.Timestamp(t_open)],
                "open": [unclosed_tail_price],
                "high": [unclosed_tail_price],
                "low": [unclosed_tail_price],
                "close": [unclosed_tail_price],
                "volume": [10.0],
                "close_time": [pd.Timestamp(t_close)],
                "quote_volume": [unclosed_tail_price * 10.0],
                "trade_count": [5],
                "taker_buy_base_volume": [5.0],
                "taker_buy_quote_volume": [unclosed_tail_price * 5.0],
                "as_of": [pd.Timestamp(t_close)],
                "is_closed": [False],
            }
        )
        df = pd.concat([df, extra], ignore_index=True)
    return df


class _ConstantEnsemble:
    def __init__(self, pred_decimal: float) -> None:
        self._pred = pred_decimal
        self.members = [self] * 5

    def predict(self, x: np.ndarray) -> np.ndarray:
        return np.full((len(x),), self._pred, dtype=np.float32)


def _make_engine(tmp_path: Path) -> PaperTradingV5:
    app_config = load_config(Path("config/default.yaml"))
    app_config = app_config.model_copy(
        update={
            "runtime": app_config.runtime.model_copy(
                update={
                    "database_url": f"sqlite:///{tmp_path / 'paper.db'}",
                    "telegram_bot_token": None,
                    "telegram_chat_id": None,
                }
            )
        }
    )
    return PaperTradingV5(
        v5_config=V5Config(),
        app_config=app_config,
        ledger_name="paper_test",
        state_path=tmp_path / "paper_state.json",
    )


def test_cta_indicators_filter_unclosed_candle_and_preserve_live_price() -> None:
    start = datetime(2026, 10, 1, 0, 0, tzinfo=UTC)
    prices = np.linspace(120.0, 80.0, 800)
    df_closed_only = _make_klines(prices, start=start)
    df_with_unclosed = _make_klines(prices, start=start, unclosed_tail_price=250.0)

    ind_closed = PaperTradingV5._compute_cta_indicators(df_closed_only)
    ind_live = PaperTradingV5._compute_cta_indicators(df_with_unclosed)

    assert ind_live["close"] == 250.0
    assert ind_live["closed_close"] == ind_closed["closed_close"]
    for key in ("ema_48", "ema_168", "ema_720", "atr_72", "vol_168", "ann_vol", "trend_spread"):
        assert ind_live[key] == ind_closed[key], f"unclosed candle leaked into {key}"


def test_stop_lock_one_shot_until_flat_or_flip_and_legacy_compat() -> None:
    t0 = datetime(2026, 12, 10, 0, 0, tzinfo=UTC)

    # 1. Legacy string entry normalizes and stays locked even when raw_dir is None or after >36h
    stopped: dict[str, Any] = {"BTCUSDT": "SHORT"}
    last_exits = {"BTCUSDT": t0.isoformat()}
    side_none = PaperTradingV5._resolve_stop_lock(
        asset_name="BTCUSDT",
        stopped_sides=stopped,
        last_exits=last_exits,
        raw_dir=None,
        now_utc=t0 + timedelta(hours=72),
    )
    assert side_none == "SHORT"
    assert isinstance(stopped["BTCUSDT"], dict)

    side_same = PaperTradingV5._resolve_stop_lock(
        asset_name="BTCUSDT",
        stopped_sides=stopped,
        last_exits=last_exits,
        raw_dir="SHORT",
        now_utc=t0 + timedelta(hours=120),
    )
    assert side_same == "SHORT"

    # 2. Clears immediately when trend neutralizes to FLAT
    side_flat = PaperTradingV5._resolve_stop_lock(
        asset_name="BTCUSDT",
        stopped_sides=stopped,
        last_exits=last_exits,
        raw_dir="FLAT",
        now_utc=t0 + timedelta(hours=121),
    )
    assert side_flat is None
    assert "BTCUSDT" not in stopped

    # 3. Clears immediately when trend flips to opposite direction
    stopped["ETHUSDT"] = {"side": "LONG", "locked_at": t0.isoformat()}
    side_flip = PaperTradingV5._resolve_stop_lock(
        asset_name="ETHUSDT",
        stopped_sides=stopped,
        last_exits=last_exits,
        raw_dir="SHORT",
        now_utc=t0 + timedelta(hours=2),
    )
    assert side_flip is None
    assert "ETHUSDT" not in stopped


def test_ml_circuit_breaker_blocks_negative_ic_and_enables_positive_ic(tmp_path: Path) -> None:
    engine = _make_engine(tmp_path)
    now = datetime(2026, 12, 23, 19, 0, tzinfo=UTC)

    health_empty = engine._evaluate_ml_health(now)
    assert health_empty["BTCUSDT"]["tilt_enabled"] is False
    assert health_empty["BTCUSDT"]["reason"] == "insufficient_oos_samples"

    decisions_path = tmp_path / "decisions.jsonl"
    start = now - timedelta(hours=180)
    rng = np.random.default_rng(7)
    btc_prices = 50000.0 * np.exp(np.cumsum(rng.normal(0.0, 0.005, size=181)))
    eth_prices = 1500.0 * np.exp(np.cumsum(rng.normal(0.0, 0.005, size=181)))
    sol_prices = 60.0 * np.exp(np.cumsum(rng.normal(0.0, 0.005, size=181)))

    lines: list[str] = []
    for i in range(181):
        ts = (start + timedelta(hours=i)).strftime("%Y-%m-%d %H:%M:%S UTC")
        btc_fut = (btc_prices[i + 12] / btc_prices[i] - 1.0) * 10_000.0 if i + 12 < 181 else 0.0
        eth_fut = (eth_prices[i + 12] / eth_prices[i] - 1.0) * 10_000.0 if i + 12 < 181 else 0.0
        rec = {
            "timestamp": ts,
            "engine_version": V6_ENGINE_VERSION,
            "signals": [
                {"asset": "BTCUSDT", "price": float(btc_prices[i]), "pred_mean_bps": float(-btc_fut)},
                {"asset": "ETHUSDT", "price": float(eth_prices[i]), "pred_mean_bps": float(eth_fut)},
                {"asset": "SOLUSDT", "price": float(sol_prices[i]), "pred_mean_bps": 10.0},
            ],
        }
        lines.append(json.dumps(rec))
    decisions_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    health = engine._evaluate_ml_health(now)
    assert health["BTCUSDT"]["tilt_enabled"] is False
    assert health["BTCUSDT"]["spearman_ic"] < 0.0
    assert health["ETHUSDT"]["tilt_enabled"] is True
    assert health["ETHUSDT"]["spearman_ic"] > 0.9
    assert health["SOLUSDT"]["tilt_enabled"] is False


def test_ml_circuit_breaker_trips_on_live_stale_decisions_log(tmp_path: Path) -> None:
    live_log = Path("reports/decisions.jsonl")
    if not live_log.exists():
        return
    engine = _make_engine(tmp_path)
    engine.state_path = Path("reports/paper_state.json")
    health = engine._evaluate_ml_health(datetime(2026, 12, 23, 19, 15, tzinfo=UTC))
    for asset in ("BTCUSDT", "ETHUSDT", "SOLUSDT"):
        assert health[asset]["tilt_enabled"] is False
        assert health[asset]["n_samples"] >= 120
        assert health[asset]["spearman_ic"] is not None
        assert health[asset]["spearman_ic"] <= 0.0


def test_v6_counters_seeded_accurately_from_mixed_v5_v6_state(tmp_path: Path) -> None:
    state_file = tmp_path / "paper_state.json"
    mixed = {
        "ledger": "paper_test",
        "cash": 990.0,
        "realized_pnl_usdt": -10.0,
        "closed_trades_count": 4,
        "winning_trades_count": 1,
        "positions": {},
        "stopped_sides": {},
        "last_exit_times": {},
        "trade_history": [
            {"asset": "BTCUSDT", "side": "SHORT", "opened_at": "2026-12-03T06:15:00+00:00", "net_pnl_usdt": 25.0},
            {"asset": "ETHUSDT", "side": "LONG", "opened_at": "2026-12-18T22:00:00+00:00", "net_pnl_usdt": -5.0},
            {"asset": "ETHUSDT", "opened_at": "2026-10-29T19:47:00+00:00", "net_pnl_usdt": -15.0},
            {"asset": "BTCUSDT", "opened_at": "2026-10-28T10:02:00+00:00", "net_pnl_usdt": -15.0},
        ],
    }
    state_file.write_text(json.dumps(mixed), encoding="utf-8")

    engine = _make_engine(tmp_path)
    loaded = engine._load_portfolio_state()
    assert loaded["v6_closed_trades_count"] == 2
    assert loaded["v6_winning_trades_count"] == 1
    assert loaded["v6_realized_pnl_usdt"] == 20.0
    assert loaded["closed_trades_count"] == 4
    assert loaded["realized_pnl_usdt"] == -10.0


def test_execute_cycle_hybrid_stops_one_shot_lock_and_bear_long_filter(tmp_path: Path, monkeypatch: Any) -> None:
    engine = _make_engine(tmp_path)
    start = datetime(2026, 10, 1, 0, 0, tzinfo=UTC)
    cycle_time = [start + timedelta(hours=900)]
    monkeypatch.setattr("bottrade.v5.paper.utc_now", lambda: cycle_time[0])

    for asset in (Asset.BTCUSDT, Asset.ETHUSDT, Asset.SOLUSDT):
        cols = json.loads(
            Path(f"artifacts/v5/champion/{asset.value}/features.json").read_text(encoding="utf-8")
        )
        engine.models[asset.value] = _ConstantEnsemble(0.005)
        engine.feature_columns[asset.value] = cols

    down_prices = np.linspace(150.0, 90.0, 820)
    flat_prices = np.full(820, 100.0)
    # Bear-market dead-cat bounce: long-term MACRO_BEAR (EMA168 < EMA720), short-term LONG spread (> +0.8%)
    bear_bounce = np.concatenate([np.linspace(180.0, 90.0, 720), np.linspace(90.0, 108.0, 100)])

    # Cycle 1: BTC downtrend -> opens SHORT; ETH bear bounce -> LONG blocked in MACRO_BEAR; SOL flat -> CASH
    market_1 = {
        "BTCUSDT": _make_klines(down_prices, start=start, unclosed_tail_price=89.5),
        "ETHUSDT": _make_klines(bear_bounce, start=start, unclosed_tail_price=108.5),
        "SOLUSDT": _make_klines(flat_prices, start=start, unclosed_tail_price=100.0),
    }
    monkeypatch.setattr(engine, "_fetch_market_frames", lambda live=True: market_1)

    signals_1 = engine.execute_cycle(live=False)
    sig_map_1 = {s.asset: s for s in signals_1}
    assert sig_map_1["BTCUSDT"].signal == "SHORT"
    assert sig_map_1["BTCUSDT"].filters["ml_tilt_active"] is False
    assert sig_map_1["ETHUSDT"].signal == "CASH"
    assert sig_map_1["ETHUSDT"].filters["bear_long_blocked"] is True
    assert sig_map_1["SOLUSDT"].signal == "CASH"

    state_1 = json.loads((tmp_path / "paper_state.json").read_text(encoding="utf-8"))
    assert "BTCUSDT" in state_1["positions"]
    assert "ETHUSDT" not in state_1["positions"]
    assert state_1["positions"]["BTCUSDT"]["entry_ml_tilt"] == 1.0

    # Cycle 2 (+15m): intra-hour wick spikes above Chandelier ATR stop (but < +10% Hard Stop)
    # Must HOLD SHORT because V6.1 evaluates Chandelier strictly on closed 1h bars!
    cycle_time[0] = cycle_time[0] + timedelta(minutes=15)
    stop_level = float(state_1["positions"]["BTCUSDT"]["atr_stop_price"])
    wick_price = min(stop_level + 1.0, 89.5 * 1.08)
    market_wick = {
        "BTCUSDT": _make_klines(down_prices, start=start, unclosed_tail_price=wick_price),
        "ETHUSDT": _make_klines(bear_bounce, start=start, unclosed_tail_price=108.5),
        "SOLUSDT": _make_klines(flat_prices, start=start, unclosed_tail_price=100.0),
    }
    monkeypatch.setattr(engine, "_fetch_market_frames", lambda live=True: market_wick)
    signals_wick = engine.execute_cycle(live=False)
    assert {s.asset: s for s in signals_wick}["BTCUSDT"].signal == "HOLD_SHORT"

    # Cycle 3 (+30m): catastrophic live crash (+12% against SHORT) triggers live Hard Stop immediately!
    cycle_time[0] = cycle_time[0] + timedelta(minutes=15)
    market_crash = {
        "BTCUSDT": _make_klines(down_prices, start=start, unclosed_tail_price=89.5 * 1.12),
        "ETHUSDT": _make_klines(bear_bounce, start=start, unclosed_tail_price=108.5),
        "SOLUSDT": _make_klines(flat_prices, start=start, unclosed_tail_price=100.0),
    }
    monkeypatch.setattr(engine, "_fetch_market_frames", lambda live=True: market_crash)
    signals_crash = engine.execute_cycle(live=False)
    sig_crash = {s.asset: s for s in signals_crash}["BTCUSDT"]
    assert sig_crash.signal == "CLOSE"
    assert "Hard Stop" in sig_crash.reason
    assert sig_crash.filters["stop_locked"] is True

    state_crash = json.loads((tmp_path / "paper_state.json").read_text(encoding="utf-8"))
    assert "BTCUSDT" not in state_crash["positions"]
    assert state_crash["v6_closed_trades_count"] == 1
    assert state_crash["trade_history"][0]["engine_version"] == V6_ENGINE_VERSION
    assert state_crash["stopped_sides"]["BTCUSDT"]["side"] == "SHORT"

    # Cycle 4 (+48h, still bearish without FLAT reset): One-Shot lock MUST keep BTC in CASH
    cycle_time[0] = cycle_time[0] + timedelta(hours=48)
    monkeypatch.setattr(engine, "_fetch_market_frames", lambda live=True: market_1)
    signals_locked = engine.execute_cycle(live=False)
    sig_locked = {s.asset: s for s in signals_locked}["BTCUSDT"]
    assert sig_locked.signal == "CASH"
    assert sig_locked.filters["stop_locked"] is True

    # Dashboard & audit outputs stay isolated in tmp_path
    summary = engine.get_status_summary(signals_locked)
    assert "BOTTRADE V6.1" in summary
    assert "Motor V6 (desde 19/11)" in summary
    engine.notify_channels(signals_locked, summary)
    dash_text = (tmp_path / "LIVE_DASHBOARD.md").read_text(encoding="utf-8")
    assert "BOTTRADE V6.1" in dash_text
    assert "(passivo)" in dash_text
    assert (tmp_path / "decisions.jsonl").exists()
    assert (tmp_path / "DECISION_AUDIT.md").exists()

    # Cycle 5: trend neutralizes to FLAT -> clears One-Shot lock cleanly
    cycle_time[0] = cycle_time[0] + timedelta(hours=1)
    market_flat = {
        "BTCUSDT": _make_klines(flat_prices, start=start, unclosed_tail_price=100.0),
        "ETHUSDT": _make_klines(flat_prices, start=start, unclosed_tail_price=100.0),
        "SOLUSDT": _make_klines(flat_prices, start=start, unclosed_tail_price=100.0),
    }
    monkeypatch.setattr(engine, "_fetch_market_frames", lambda live=True: market_flat)
    signals_flat = engine.execute_cycle(live=False)
    assert {s.asset: s for s in signals_flat}["BTCUSDT"].filters["stop_locked"] is False
