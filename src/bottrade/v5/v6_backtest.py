from __future__ import annotations

import math
from dataclasses import asdict, dataclass, replace
from typing import Any

import numpy as np
import pandas as pd

from bottrade.domain import Asset
from bottrade.v5.paper import (
    V6_ATR_STOP_MULT,
    V6_ATR_WINDOW,
    V6_COUNTER_TREND_BEAR_LONG_SCALE,
    V6_COUNTER_TREND_SCALE,
    V6_EMA_FAST,
    V6_EMA_MACRO,
    V6_EMA_SLOW,
    V6_FLAT_BUFFER,
    V6_HARD_STOP_PCT,
    V6_MAX_ASSET_WEIGHT,
    V6_PERP_FEE_RT_BPS,
    V6_TARGET_ANN_VOL,
    V6_TREND_BUFFER,
)

ASSETS_V6: tuple[str, ...] = (
    Asset.BTCUSDT.value,
    Asset.ETHUSDT.value,
    Asset.SOLUSDT.value,
)


@dataclass(frozen=True, slots=True)
class V6StrategyConfig:
    """Configuração versionada e reproduzível da estratégia V6.1 Institutional CTA (Long/Short 1x)."""

    name: str = "V6.1_Production"
    ema_fast: int = V6_EMA_FAST
    ema_slow: int = V6_EMA_SLOW
    ema_macro: int = V6_EMA_MACRO
    trend_buffer: float = V6_TREND_BUFFER
    flat_buffer: float = V6_FLAT_BUFFER
    atr_window: int = V6_ATR_WINDOW
    atr_stop_mult: float = V6_ATR_STOP_MULT
    hard_stop_pct: float = V6_HARD_STOP_PCT
    target_ann_vol: float = V6_TARGET_ANN_VOL
    counter_trend_scale: float = V6_COUNTER_TREND_SCALE
    counter_trend_bear_long_scale: float | None = V6_COUNTER_TREND_BEAR_LONG_SCALE
    max_asset_weight: float = V6_MAX_ASSET_WEIGHT
    perp_fee_rt_bps: float = V6_PERP_FEE_RT_BPS
    initial_cash: float = 1000.0
    min_trade_notional: float = 50.0
    stop_lock_cooldown_hours: float | None = None
    stop_lock_ema_reset_grace_hours: float | None = None
    breakeven_mfe_pct: float | None = None
    breakeven_buffer_bps: float = 20.0
    monotonic_chandelier: bool = False
    max_entry_ema168_ext: float | None = None
    min_kaufman_er: float | None = None
    kaufman_er_window: int = 168
    intrabar_stop_check: bool = False
    intrabar_hard_stop: bool = True


@dataclass
class V6Trade:
    asset: str
    side: str
    macro_regime: str
    is_aligned: bool
    opened_at: pd.Timestamp
    closed_at: pd.Timestamp
    held_hours: float
    entry_price: float
    exit_price: float
    notional_usdt: float
    gross_pnl_pct: float
    net_pnl_pct: float
    net_pnl_usdt: float
    mfe_pct: float
    mae_pct: float
    giveback_pct: float
    entry_ext_ema168_pct: float
    exit_reason: str
    is_stop_exit: bool


@dataclass
class V6BacktestResult:
    config: V6StrategyConfig
    start_ts: pd.Timestamp
    end_ts: pd.Timestamp
    equity_curve: pd.DataFrame
    trades: list[V6Trade]
    metrics: dict[str, Any]
    yearly_metrics: list[dict[str, Any]]
    alignment_metrics: dict[str, dict[str, Any]]
    asset_metrics: dict[str, dict[str, Any]]
    stop_locked_bar_ratio: float


def _prepare_closed_asset_frame(frame: pd.DataFrame) -> pd.DataFrame:
    df = frame.copy()
    if "open_time" not in df.columns:
        raise ValueError("market dataframe requires 'open_time'")
    df["open_time"] = pd.to_datetime(df["open_time"], utc=True, errors="coerce")
    df = df.dropna(subset=["open_time", "open", "high", "low", "close"])
    if "is_closed" in df.columns:
        df = df[df["is_closed"].astype(bool)]
    df = df.sort_values("open_time").drop_duplicates("open_time", keep="last").reset_index(drop=True)
    if "as_of" in df.columns:
        df["as_of"] = pd.to_datetime(df["as_of"], utc=True, errors="coerce")
    else:
        df["as_of"] = df["open_time"] + pd.Timedelta(hours=1)
    for col in ("open", "high", "low", "close"):
        df[col] = pd.to_numeric(df[col], errors="coerce").astype(float)
    return df.dropna(subset=["open", "high", "low", "close"]).reset_index(drop=True)


def _compute_indicator_arrays(
    df: pd.DataFrame, config: V6StrategyConfig
) -> pd.DataFrame:
    close = df["close"]
    high = df["high"]
    low = df["low"]

    tr = pd.concat(
        [(high - low), (high - close.shift(1)).abs(), (low - close.shift(1)).abs()],
        axis=1,
    ).max(axis=1)
    atr = tr.rolling(config.atr_window, min_periods=config.atr_window).mean()
    atr = atr.where(np.isfinite(atr) & (atr > 0.0), close * 0.015)

    vol_168 = close.pct_change().rolling(168, min_periods=168).std()
    vol_168 = vol_168.where(np.isfinite(vol_168) & (vol_168 > 0.0), 0.008)
    ann_vol = vol_168 * math.sqrt(8760.0)

    ema_fast = close.ewm(span=config.ema_fast, adjust=False).mean()
    ema_slow = close.ewm(span=config.ema_slow, adjust=False).mean()
    ema_macro = close.ewm(span=config.ema_macro, adjust=False).mean()
    trend_spread = (ema_fast / ema_slow) - 1.0
    ext_ema168 = (close / ema_slow - 1.0).abs()

    ker_w = max(2, int(config.kaufman_er_window))
    net_move = (close - close.shift(ker_w)).abs()
    path_len = close.diff().abs().rolling(ker_w, min_periods=ker_w).sum()
    kaufman_er = (net_move / path_len.replace(0.0, np.nan)).fillna(0.0)

    out = pd.DataFrame(
        {
            "open_time": df["open_time"],
            "as_of": df["as_of"],
            "open": df["open"],
            "high": high,
            "low": low,
            "close": close,
            "atr_72": atr,
            "ann_vol": ann_vol,
            "ema_48": ema_fast,
            "ema_168": ema_slow,
            "ema_720": ema_macro,
            "trend_spread": trend_spread,
            "ext_ema168": ext_ema168,
            "kaufman_er": kaufman_er,
        }
    )
    return out


def _pos_equity(pos: dict[str, Any], price: float) -> float:
    entry_p = float(pos["entry_price"])
    if entry_p <= 0.0:
        return 0.0
    gross = (price / entry_p - 1.0) if pos["side"] == "LONG" else (1.0 - price / entry_p)
    return max(0.0, float(pos["notional_usdt"]) * (1.0 + gross))


def _summarize_equity_window(
    eq_df: pd.DataFrame, trades: list[V6Trade]
) -> dict[str, Any]:
    if eq_df.empty:
        return {
            "total_return_pct": 0.0,
            "cagr_pct": 0.0,
            "max_drawdown_pct": 0.0,
            "sharpe_daily": 0.0,
            "sortino_daily": 0.0,
            "calmar": 0.0,
            "ann_vol_pct": 0.0,
            "closed_trades": 0,
            "win_rate_pct": 0.0,
            "profit_factor": 0.0,
            "avg_trade_net_pct": 0.0,
            "avg_win_usdt": 0.0,
            "avg_loss_usdt": 0.0,
            "payoff_ratio": 0.0,
            "avg_giveback_pct": 0.0,
            "avg_deployed_pct": 0.0,
        }

    eq = eq_df["equity"].to_numpy(dtype=float)
    start_eq = float(eq[0])
    end_eq = float(eq[-1])
    total_ret = (end_eq / start_eq - 1.0) if start_eq > 0.0 else 0.0

    peaks = np.maximum.accumulate(eq)
    dds = eq / peaks - 1.0
    max_dd = float(np.min(dds)) if len(dds) > 0 else 0.0

    days_span = max(
        1.0,
        (eq_df["as_of"].iloc[-1] - eq_df["as_of"].iloc[0]).total_seconds() / 86400.0,
    )
    years_span = days_span / 365.25
    cagr = ((end_eq / start_eq) ** (1.0 / years_span) - 1.0) if start_eq > 0 and end_eq > 0 and years_span > 0 else 0.0

    daily = eq_df.set_index("as_of")["equity"].resample("1D").last().dropna()
    d_ret = daily.pct_change().dropna()
    if len(d_ret) > 1 and float(d_ret.std(ddof=1)) > 0.0:
        d_std = float(d_ret.std(ddof=1))
        sharpe = float(d_ret.mean()) / d_std * math.sqrt(365.0)
        ann_vol = d_std * math.sqrt(365.0)
    else:
        sharpe = 0.0
        ann_vol = 0.0

    downside = d_ret[d_ret < 0.0]
    if len(downside) > 1 and float(downside.std(ddof=1)) > 0.0:
        sortino = float(d_ret.mean()) / float(downside.std(ddof=1)) * math.sqrt(365.0)
    else:
        sortino = 0.0

    calmar = (cagr / abs(max_dd)) if max_dd < -1e-9 else 0.0

    n_trades = len(trades)
    wins = [t.net_pnl_usdt for t in trades if t.net_pnl_usdt > 0.0]
    losses = [t.net_pnl_usdt for t in trades if t.net_pnl_usdt <= 0.0]
    gross_win = sum(wins)
    gross_loss = abs(sum(losses))
    pf = (gross_win / gross_loss) if gross_loss > 0.0 else (float("inf") if gross_win > 0.0 else 0.0)
    avg_win = (gross_win / len(wins)) if wins else 0.0
    avg_loss = (sum(losses) / len(losses)) if losses else 0.0
    payoff = (avg_win / abs(avg_loss)) if avg_loss < 0.0 else 0.0

    return {
        "total_return_pct": round(total_ret * 100.0, 2),
        "cagr_pct": round(cagr * 100.0, 2),
        "max_drawdown_pct": round(max_dd * 100.0, 2),
        "sharpe_daily": round(sharpe, 2),
        "sortino_daily": round(sortino, 2),
        "calmar": round(calmar, 2),
        "ann_vol_pct": round(ann_vol * 100.0, 2),
        "closed_trades": n_trades,
        "win_rate_pct": round((len(wins) / n_trades * 100.0) if n_trades > 0 else 0.0, 1),
        "profit_factor": round(pf, 2) if math.isfinite(pf) else 99.99,
        "avg_trade_net_pct": round(float(np.mean([t.net_pnl_pct for t in trades])) if n_trades else 0.0, 2),
        "avg_win_usdt": round(avg_win, 2),
        "avg_loss_usdt": round(avg_loss, 2),
        "payoff_ratio": round(payoff, 2),
        "avg_giveback_pct": round(float(np.mean([t.giveback_pct for t in trades])) if n_trades else 0.0, 2),
        "avg_deployed_pct": round(float(eq_df["deployed_pct"].mean()) * 100.0, 2),
    }


def run_v6_backtest(
    market: dict[str, pd.DataFrame],
    config: V6StrategyConfig | None = None,
    *,
    start_date: str | pd.Timestamp | None = None,
    end_date: str | pd.Timestamp | None = None,
    assets: tuple[str, ...] = ASSETS_V6,
) -> V6BacktestResult:
    """Executa o backtest multi-ativo causal (zero lookahead) do motor V6.0 Institutional CTA."""
    cfg = config or V6StrategyConfig()
    prepared: dict[str, pd.DataFrame] = {}
    for asset in assets:
        if asset not in market:
            raise KeyError(f"missing market dataframe for {asset}")
        clean = _prepare_closed_asset_frame(market[asset])
        prepared[asset] = _compute_indicator_arrays(clean, cfg)

    common_times = sorted(
        set.intersection(*(set(prepared[a]["open_time"].tolist()) for a in assets))
    )
    if not common_times:
        raise ValueError("no overlapping timestamps across assets")

    start_ts = pd.Timestamp(start_date, tz="UTC") if start_date is not None else common_times[0]
    if start_ts.tzinfo is None:
        start_ts = start_ts.tz_localize("UTC")
    end_ts = pd.Timestamp(end_date, tz="UTC") if end_date is not None else common_times[-1]
    if end_ts.tzinfo is None:
        end_ts = end_ts.tz_localize("UTC")

    eval_times = [t for t in common_times if start_ts <= t <= end_ts]
    if len(eval_times) < 2:
        raise ValueError("evaluation window has fewer than 2 bars")

    # Align indicator arrays onto eval_times (after warm-up EMAs already computed on full history!)
    eval_index = pd.Index(eval_times, name="open_time")
    data: dict[str, dict[str, np.ndarray]] = {}
    as_of_arr = prepared[assets[0]].set_index("open_time").reindex(eval_index)["as_of"].to_numpy()
    for a in assets:
        sub = prepared[a].set_index("open_time").reindex(eval_index)
        data[a] = {
            "open": sub["open"].to_numpy(dtype=float),
            "high": sub["high"].to_numpy(dtype=float),
            "low": sub["low"].to_numpy(dtype=float),
            "close": sub["close"].to_numpy(dtype=float),
            "atr_72": sub["atr_72"].to_numpy(dtype=float),
            "ann_vol": sub["ann_vol"].to_numpy(dtype=float),
            "ema_168": sub["ema_168"].to_numpy(dtype=float),
            "ema_720": sub["ema_720"].to_numpy(dtype=float),
            "trend_spread": sub["trend_spread"].to_numpy(dtype=float),
            "ext_ema168": sub["ext_ema168"].to_numpy(dtype=float),
            "kaufman_er": sub["kaufman_er"].to_numpy(dtype=float),
        }

    n_bars = len(eval_times)
    fee_side = cfg.perp_fee_rt_bps / 20_000.0
    be_mult_long = 1.0 + (cfg.breakeven_buffer_bps / 10_000.0)
    be_mult_short = 1.0 - (cfg.breakeven_buffer_bps / 10_000.0)

    cash = float(cfg.initial_cash)
    positions: dict[str, dict[str, Any]] = {}
    stopped_sides: dict[str, tuple[str, pd.Timestamp]] = {}
    trades: list[V6Trade] = []

    equity_arr = np.empty(n_bars, dtype=float)
    cash_arr = np.empty(n_bars, dtype=float)
    deployed_arr = np.empty(n_bars, dtype=float)
    locked_bar_count = 0
    total_asset_bars = n_bars * len(assets)

    for i in range(n_bars):
        ts_i = pd.Timestamp(as_of_arr[i])
        if ts_i.tzinfo is None:
            ts_i = ts_i.tz_localize("UTC")

        for a in assets:
            d = data[a]
            open_p = d["open"][i]
            high_p = d["high"][i]
            low_p = d["low"][i]
            close_p = d["close"][i]
            atr_i = d["atr_72"][i]
            atr_prev = d["atr_72"][i - 1] if i > 0 else atr_i
            ann_vol_i = d["ann_vol"][i]
            ema_168_i = d["ema_168"][i]
            ema_720_i = d["ema_720"][i]
            spread_i = d["trend_spread"][i]
            ext_i = d["ext_ema168"][i]
            ker_i = d["kaufman_er"][i]

            macro_bull = ema_168_i >= ema_720_i
            macro_regime = "MACRO_BULL" if macro_bull else "MACRO_BEAR"

            raw_dir: str | None = None
            if spread_i > cfg.trend_buffer and close_p > ema_168_i:
                raw_dir = "LONG"
            elif spread_i < -cfg.trend_buffer and close_p < ema_168_i:
                raw_dir = "SHORT"
            elif abs(spread_i) <= cfg.flat_buffer:
                raw_dir = "FLAT"

            # 1. Resolve stop lock state
            lock_info = stopped_sides.get(a)
            locked_side: str | None = None
            if lock_info is not None:
                l_side, l_ts = lock_info
                elapsed_h = max(0.0, (ts_i - l_ts).total_seconds() / 3600.0)
                trend_reset = raw_dir is not None and raw_dir != l_side
                cooldown_exp = (
                    cfg.stop_lock_cooldown_hours is not None
                    and elapsed_h >= cfg.stop_lock_cooldown_hours
                )
                struct_reset = (
                    cfg.stop_lock_ema_reset_grace_hours is not None
                    and elapsed_h >= cfg.stop_lock_ema_reset_grace_hours
                    and (
                        (l_side == "SHORT" and close_p > ema_168_i)
                        or (l_side == "LONG" and close_p < ema_168_i)
                    )
                )
                if trend_reset or cooldown_exp or struct_reset:
                    stopped_sides.pop(a, None)
                else:
                    locked_side = l_side
                    locked_bar_count += 1

            # 2. Manage open position (conservative intrabar stop before favorable peak update)
            pos = positions.get(a)
            if pos is not None:
                pos_side = str(pos["side"])
                entry_p = float(pos["entry_price"])
                exit_price: float | None = None
                exit_reason: str | None = None
                is_stop_exit = False

                if pos_side == "LONG":
                    hard_stop_p = entry_p * (1.0 - cfg.hard_stop_pct)
                    raw_stop_prev = float(pos["peak_price"]) - cfg.atr_stop_mult * atr_prev
                    stop_p = (
                        max(float(pos["stop_price"]), raw_stop_prev)
                        if cfg.monotonic_chandelier
                        else raw_stop_prev
                    )
                    if cfg.breakeven_mfe_pct is not None and float(pos["mfe"]) >= cfg.breakeven_mfe_pct:
                        stop_p = max(stop_p, entry_p * be_mult_long)

                    # Conservative intrabar stop check before updating peak on same bar
                    if cfg.intrabar_hard_stop and low_p <= hard_stop_p:
                        exit_price = min(open_p, hard_stop_p)
                        exit_reason = "Hard Stop LONG"
                        is_stop_exit = True
                    elif cfg.intrabar_stop_check and low_p <= stop_p:
                        exit_price = min(open_p, stop_p)
                        exit_reason = "Chandelier ATR LONG"
                        is_stop_exit = True

                    if exit_price is None:
                        bar_fav = high_p if cfg.intrabar_stop_check else close_p
                        bar_adv = low_p if (cfg.intrabar_stop_check or cfg.intrabar_hard_stop) else close_p
                        peak_p = max(float(pos["peak_price"]), bar_fav)
                        pos["peak_price"] = peak_p
                        pos["mfe"] = max(float(pos["mfe"]), peak_p / entry_p - 1.0)
                        pos["mae"] = min(float(pos["mae"]), bar_adv / entry_p - 1.0)

                        raw_stop_close = peak_p - cfg.atr_stop_mult * atr_i
                        stop_close = (
                            max(float(pos["stop_price"]), raw_stop_close)
                            if cfg.monotonic_chandelier
                            else raw_stop_close
                        )
                        if cfg.breakeven_mfe_pct is not None and float(pos["mfe"]) >= cfg.breakeven_mfe_pct:
                            stop_close = max(stop_close, entry_p * be_mult_long)
                        pos["stop_price"] = stop_close

                        gross_close = close_p / entry_p - 1.0
                        if gross_close <= -cfg.hard_stop_pct:
                            exit_price = close_p
                            exit_reason = "Hard Stop LONG"
                            is_stop_exit = True
                        elif raw_dir is not None and raw_dir != "LONG":
                            exit_price = close_p
                            exit_reason = f"TSMOM Flip LONG->{raw_dir}"
                        elif close_p <= stop_close:
                            exit_price = close_p
                            exit_reason = "Chandelier ATR LONG"
                            is_stop_exit = True
                else:
                    hard_stop_p = entry_p * (1.0 + cfg.hard_stop_pct)
                    raw_stop_prev = float(pos["trough_price"]) + cfg.atr_stop_mult * atr_prev
                    stop_p = (
                        min(float(pos["stop_price"]), raw_stop_prev)
                        if cfg.monotonic_chandelier
                        else raw_stop_prev
                    )
                    if cfg.breakeven_mfe_pct is not None and float(pos["mfe"]) >= cfg.breakeven_mfe_pct:
                        stop_p = min(stop_p, entry_p * be_mult_short)

                    if cfg.intrabar_hard_stop and high_p >= hard_stop_p:
                        exit_price = max(open_p, hard_stop_p)
                        exit_reason = "Hard Stop SHORT"
                        is_stop_exit = True
                    elif cfg.intrabar_stop_check and high_p >= stop_p:
                        exit_price = max(open_p, stop_p)
                        exit_reason = "Chandelier ATR SHORT"
                        is_stop_exit = True

                    if exit_price is None:
                        bar_fav = low_p if cfg.intrabar_stop_check else close_p
                        bar_adv = high_p if (cfg.intrabar_stop_check or cfg.intrabar_hard_stop) else close_p
                        trough_p = min(float(pos["trough_price"]), bar_fav)
                        pos["trough_price"] = trough_p
                        pos["mfe"] = max(float(pos["mfe"]), 1.0 - trough_p / entry_p)
                        pos["mae"] = min(float(pos["mae"]), 1.0 - bar_adv / entry_p)

                        raw_stop_close = trough_p + cfg.atr_stop_mult * atr_i
                        stop_close = (
                            min(float(pos["stop_price"]), raw_stop_close)
                            if cfg.monotonic_chandelier
                            else raw_stop_close
                        )
                        if cfg.breakeven_mfe_pct is not None and float(pos["mfe"]) >= cfg.breakeven_mfe_pct:
                            stop_close = min(stop_close, entry_p * be_mult_short)
                        pos["stop_price"] = stop_close

                        gross_close = 1.0 - close_p / entry_p
                        if gross_close <= -cfg.hard_stop_pct:
                            exit_price = close_p
                            exit_reason = "Hard Stop SHORT"
                            is_stop_exit = True
                        elif raw_dir is not None and raw_dir != "SHORT":
                            exit_price = close_p
                            exit_reason = f"TSMOM Flip SHORT->{raw_dir}"
                        elif close_p >= stop_close:
                            exit_price = close_p
                            exit_reason = "Chandelier ATR SHORT"
                            is_stop_exit = True

                if exit_price is not None and exit_reason is not None:
                    gross = (
                        (exit_price / entry_p - 1.0)
                        if pos_side == "LONG"
                        else (1.0 - exit_price / entry_p)
                    )
                    entry_notional = float(pos["notional_usdt"])
                    entry_fee = float(pos["entry_fee_usdt"])
                    exit_notional = max(0.0, entry_notional * (1.0 + gross))
                    exit_fee = exit_notional * fee_side
                    net_pnl_usdt = entry_notional * gross - entry_fee - exit_fee
                    net_pct = (net_pnl_usdt / entry_notional) * 100.0 if entry_notional > 0 else 0.0
                    cash += exit_notional - exit_fee

                    mfe_pct = float(pos["mfe"]) * 100.0
                    mae_pct = min(float(pos["mae"]), gross) * 100.0
                    opened_ts = pos["opened_at"]
                    held_h = max(0.0, (ts_i - opened_ts).total_seconds() / 3600.0)
                    trades.append(
                        V6Trade(
                            asset=a,
                            side=pos_side,
                            macro_regime=str(pos["macro_regime"]),
                            is_aligned=bool(pos["is_aligned"]),
                            opened_at=opened_ts,
                            closed_at=ts_i,
                            held_hours=held_h,
                            entry_price=entry_p,
                            exit_price=exit_price,
                            notional_usdt=entry_notional,
                            gross_pnl_pct=gross * 100.0,
                            net_pnl_pct=net_pct,
                            net_pnl_usdt=net_pnl_usdt,
                            mfe_pct=mfe_pct,
                            mae_pct=mae_pct,
                            giveback_pct=mfe_pct - (gross * 100.0),
                            entry_ext_ema168_pct=float(pos["entry_ext_ema168_pct"]),
                            exit_reason=exit_reason,
                            is_stop_exit=is_stop_exit,
                        )
                    )
                    positions.pop(a, None)
                    if is_stop_exit:
                        stopped_sides[a] = (pos_side, ts_i)
                        locked_side = pos_side

            # 3. Fresh entry (allows immediate reversal on TSMOM flip)
            entry_blocked = locked_side is not None and raw_dir == locked_side
            if a not in positions and raw_dir in ("LONG", "SHORT") and not entry_blocked:
                if cfg.max_entry_ema168_ext is not None and ext_i > cfg.max_entry_ema168_ext:
                    continue
                if cfg.min_kaufman_er is not None and ker_i < cfg.min_kaufman_er:
                    continue

                is_aligned = (raw_dir == "LONG" and macro_bull) or (
                    raw_dir == "SHORT" and not macro_bull
                )
                if is_aligned:
                    regime_scale = 1.0
                elif raw_dir == "LONG" and not macro_bull and cfg.counter_trend_bear_long_scale is not None:
                    regime_scale = cfg.counter_trend_bear_long_scale
                else:
                    regime_scale = cfg.counter_trend_scale

                if regime_scale <= 0.0:
                    continue

                vol_weight = ((cfg.target_ann_vol / 3.0) / max(0.25, ann_vol_i)) * regime_scale
                weight = min(
                    cfg.max_asset_weight * regime_scale,
                    max(0.10 * regime_scale, vol_weight),
                )
                open_eq_now = sum(_pos_equity(p, data[k]["close"][i]) for k, p in positions.items())
                total_eq_now = cash + open_eq_now
                trade_notional = min(cash * 0.95, total_eq_now * weight)

                if trade_notional >= cfg.min_trade_notional:
                    entry_fee = trade_notional * fee_side
                    init_stop = (
                        close_p - cfg.atr_stop_mult * atr_i
                        if raw_dir == "LONG"
                        else close_p + cfg.atr_stop_mult * atr_i
                    )
                    cash -= trade_notional + entry_fee
                    positions[a] = {
                        "asset": a,
                        "side": raw_dir,
                        "entry_price": close_p,
                        "peak_price": close_p,
                        "trough_price": close_p,
                        "stop_price": init_stop,
                        "notional_usdt": trade_notional,
                        "entry_fee_usdt": entry_fee,
                        "opened_at": ts_i,
                        "macro_regime": macro_regime,
                        "is_aligned": is_aligned,
                        "mfe": 0.0,
                        "mae": 0.0,
                        "entry_ext_ema168_pct": ext_i * 100.0,
                    }

        open_eq = sum(_pos_equity(p, data[k]["close"][i]) for k, p in positions.items())
        tot_eq = cash + open_eq
        equity_arr[i] = tot_eq
        cash_arr[i] = cash
        deployed_arr[i] = (open_eq / tot_eq) if tot_eq > 0.0 else 0.0

    eq_df = pd.DataFrame(
        {
            "as_of": pd.to_datetime(as_of_arr, utc=True),
            "equity": equity_arr,
            "cash": cash_arr,
            "deployed_pct": deployed_arr,
        }
    )

    overall = _summarize_equity_window(eq_df, trades)
    yearly_metrics: list[dict[str, Any]] = []
    for year, y_df in eq_df.groupby(eq_df["as_of"].dt.year):
        y_trades = [t for t in trades if t.closed_at.year == int(year)]
        row = _summarize_equity_window(y_df.reset_index(drop=True), y_trades)
        row["year"] = int(year)
        yearly_metrics.append(row)

    alignment_buckets: dict[str, list[V6Trade]] = {
        "MACRO_BULL_LONG": [],
        "MACRO_BULL_SHORT": [],
        "MACRO_BEAR_SHORT": [],
        "MACRO_BEAR_LONG": [],
    }
    for t in trades:
        key = f"{t.macro_regime}_{t.side}"
        alignment_buckets.setdefault(key, []).append(t)

    alignment_metrics: dict[str, dict[str, Any]] = {}
    for bucket, tlist in alignment_buckets.items():
        wins = [t.net_pnl_usdt for t in tlist if t.net_pnl_usdt > 0.0]
        losses = [t.net_pnl_usdt for t in tlist if t.net_pnl_usdt <= 0.0]
        pf = (sum(wins) / abs(sum(losses))) if losses and sum(losses) != 0 else (99.99 if wins else 0.0)
        alignment_metrics[bucket] = {
            "trades": len(tlist),
            "win_rate_pct": round((len(wins) / len(tlist) * 100.0) if tlist else 0.0, 1),
            "net_pnl_usdt": round(sum(t.net_pnl_usdt for t in tlist), 2),
            "avg_net_pct": round(float(np.mean([t.net_pnl_pct for t in tlist])) if tlist else 0.0, 2),
            "profit_factor": round(pf, 2),
        }

    asset_metrics: dict[str, dict[str, Any]] = {}
    for a in assets:
        tlist = [t for t in trades if t.asset == a]
        wins = [t.net_pnl_usdt for t in tlist if t.net_pnl_usdt > 0.0]
        losses = [t.net_pnl_usdt for t in tlist if t.net_pnl_usdt <= 0.0]
        pf = (sum(wins) / abs(sum(losses))) if losses and sum(losses) != 0 else (99.99 if wins else 0.0)
        asset_metrics[a] = {
            "trades": len(tlist),
            "win_rate_pct": round((len(wins) / len(tlist) * 100.0) if tlist else 0.0, 1),
            "net_pnl_usdt": round(sum(t.net_pnl_usdt for t in tlist), 2),
            "avg_net_pct": round(float(np.mean([t.net_pnl_pct for t in tlist])) if tlist else 0.0, 2),
            "profit_factor": round(pf, 2),
        }

    return V6BacktestResult(
        config=cfg,
        start_ts=pd.Timestamp(as_of_arr[0], tz="UTC") if pd.Timestamp(as_of_arr[0]).tzinfo is None else pd.Timestamp(as_of_arr[0]),
        end_ts=pd.Timestamp(as_of_arr[-1], tz="UTC") if pd.Timestamp(as_of_arr[-1]).tzinfo is None else pd.Timestamp(as_of_arr[-1]),
        equity_curve=eq_df,
        trades=trades,
        metrics=overall,
        yearly_metrics=yearly_metrics,
        alignment_metrics=alignment_metrics,
        asset_metrics=asset_metrics,
        stop_locked_bar_ratio=round(locked_bar_count / max(1, total_asset_bars) * 100.0, 2),
    )


def default_v6_ablation_configs() -> list[V6StrategyConfig]:
    """Conjunto padrão de ablações P1 (V6.0 -> V6.1) para validação multi-ano."""
    hybrid_base = V6StrategyConfig(
        name="V6.1_Hybrid_OneShot",
        counter_trend_bear_long_scale=V6_COUNTER_TREND_SCALE,
        stop_lock_cooldown_hours=None,
        stop_lock_ema_reset_grace_hours=None,
        intrabar_stop_check=False,
        intrabar_hard_stop=True,
    )
    return [
        replace(
            hybrid_base,
            name="V6.0_Intrabar_36hLock",
            stop_lock_cooldown_hours=36.0,
            stop_lock_ema_reset_grace_hours=6.0,
            intrabar_stop_check=True,
        ),
        replace(hybrid_base, name="V6.0_OneShot_Intrabar", intrabar_stop_check=True),
        hybrid_base,
        replace(hybrid_base, name="H1a_Breakeven_MFE_3.0pct", breakeven_mfe_pct=0.030),
        replace(hybrid_base, name="H1b_Monotonic_Chandelier", monotonic_chandelier=True),
        replace(hybrid_base, name="H2a_CounterMacro_25pct", counter_trend_scale=0.25, counter_trend_bear_long_scale=0.25),
        V6StrategyConfig(name="V6.1_Production"),
        replace(hybrid_base, name="H3a_AntiChase_EMA168_8pct", max_entry_ema168_ext=0.08),
        replace(hybrid_base, name="H3b_ChopFilter_KER_0.10", min_kaufman_er=0.10),
    ]


def run_v6_ablation_suite(
    market: dict[str, pd.DataFrame],
    configs: list[V6StrategyConfig] | None = None,
    *,
    is_start: str = "2021-01-01",
    is_end: str = "2024-12-31",
    oos_start: str = "2025-01-01",
    oos_end: str = "2026-12-23",
    stress_fee_bps: float = 32.0,
) -> list[dict[str, Any]]:
    """Avalia cada configuração em período completo, In-Sample (2021-2024), OOS (2025-2026) e Stress 2x custos."""
    suite = configs or default_v6_ablation_configs()
    rows: list[dict[str, Any]] = []
    for cfg in suite:
        full = run_v6_backtest(market, cfg, start_date=is_start, end_date=oos_end)
        in_sample = run_v6_backtest(market, cfg, start_date=is_start, end_date=is_end)
        oos = run_v6_backtest(market, cfg, start_date=oos_start, end_date=oos_end)
        stress = run_v6_backtest(
            market,
            replace(cfg, perp_fee_rt_bps=stress_fee_bps),
            start_date=is_start,
            end_date=oos_end,
        )
        pos_years = sum(1 for y in full.yearly_metrics if float(y["total_return_pct"]) > 0.0)
        rows.append(
            {
                "name": cfg.name,
                "config": asdict(cfg),
                "full": full.metrics,
                "in_sample": in_sample.metrics,
                "oos": oos.metrics,
                "stress_2x": stress.metrics,
                "positive_years": pos_years,
                "total_years": len(full.yearly_metrics),
                "yearly": full.yearly_metrics,
                "alignment": full.alignment_metrics,
                "assets": full.asset_metrics,
                "stop_locked_pct": full.stop_locked_bar_ratio,
            }
        )
    return rows


def format_ablation_markdown(rows: list[dict[str, Any]]) -> str:
    """Formata a tabela comparativa da ablação multi-ano em Markdown."""
    lines = [
        "| Variante | Full Ret | MaxDD | Sharpe | Calmar | Anos > 0 | Trades | WR | PF | IS (21-24) Ret/Sh | OOS (25-26) Ret/Sh/DD | Stress 32bps Ret/Sh |",
        "|:---|---:|---:|---:|---:|:---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in rows:
        f = r["full"]
        ins = r["in_sample"]
        oos = r["oos"]
        st = r["stress_2x"]
        lines.append(
            f"| **{r['name']}** | `{f['total_return_pct']:+.1f}%` | `{f['max_drawdown_pct']:.1f}%` | "
            f"`{f['sharpe_daily']:+.2f}` | `{f['calmar']:.2f}` | `{r['positive_years']}/{r['total_years']}` | "
            f"`{f['closed_trades']}` | `{f['win_rate_pct']:.1f}%` | `{f['profit_factor']:.2f}` | "
            f"`{ins['total_return_pct']:+.1f}% / {ins['sharpe_daily']:+.2f}` | "
            f"`{oos['total_return_pct']:+.1f}% / {oos['sharpe_daily']:+.2f} / {oos['max_drawdown_pct']:.1f}%` | "
            f"`{st['total_return_pct']:+.1f}% / {st['sharpe_daily']:+.2f}` |"
        )
    return "\n".join(lines)
