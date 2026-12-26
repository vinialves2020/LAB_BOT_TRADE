# 📋 BOT_TRADE V6.1 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.1 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x` em candle 1h fechado + Hard Stop `-10%` ao vivo), filtro assimétrico contra `LONG` em `MACRO_BEAR` e Ensemble 5x XGBoost com circuit breaker OOS.

**Última Atualização**: `2026-12-26 06:01:05 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-26 06:01:05 UTC` | Patrimônio: **$979.47 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,039.16 | 🟡 **HOLD LONG** | **+3.07%** | `MACRO_BEAR` | `60%` | `+42.3 bps` | Posição LONG ativa há 54.0h (PnL: +4.12% · Stop ATR 1h: $48,127.89 · MACRO_BEAR) |
| **ETHUSDT** | $1,561.74 | 🟡 **HOLD LONG** | **+2.36%** | `MACRO_BEAR` | `62%` | `-0.9 bps` | Posição LONG ativa há 72.0h (PnL: +2.56% · Stop ATR 1h: $1,533.78 · MACRO_BEAR) |
| **SOLUSDT** | $59.93 | 🟡 **HOLD LONG** | **+1.99%** | `MACRO_BEAR` | `66%` | `+49.2 bps` | Posição LONG ativa há 45.0h (PnL: -0.47% · Stop ATR 1h: $59.38 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 05:45:59 UTC` | Patrimônio: **$979.32 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,007.96 | 🟡 **HOLD LONG** | **+3.11%** | `MACRO_BEAR` | `60%` | `+28.4 bps` | Posição LONG ativa há 53.7h (PnL: +4.06% · Stop ATR 1h: $48,122.48 · MACRO_BEAR) |
| **ETHUSDT** | $1,560.25 | 🟡 **HOLD LONG** | **+2.40%** | `MACRO_BEAR` | `62%` | `+10.3 bps` | Posição LONG ativa há 71.7h (PnL: +2.46% · Stop ATR 1h: $1,533.49 · MACRO_BEAR) |
| **SOLUSDT** | $59.89 | 🟡 **HOLD LONG** | **+2.06%** | `MACRO_BEAR` | `66%` | `+36.9 bps` | Posição LONG ativa há 44.7h (PnL: -0.53% · Stop ATR 1h: $59.36 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 05:31:05 UTC` | Patrimônio: **$979.17 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,963.25 | 🟡 **HOLD LONG** | **+3.11%** | `MACRO_BEAR` | `60%` | `+28.4 bps` | Posição LONG ativa há 53.5h (PnL: +3.96% · Stop ATR 1h: $48,122.48 · MACRO_BEAR) |
| **ETHUSDT** | $1,559.43 | 🟡 **HOLD LONG** | **+2.40%** | `MACRO_BEAR` | `62%` | `+10.3 bps` | Posição LONG ativa há 71.5h (PnL: +2.41% · Stop ATR 1h: $1,533.49 · MACRO_BEAR) |
| **SOLUSDT** | $59.83 | 🟡 **HOLD LONG** | **+2.06%** | `MACRO_BEAR` | `66%` | `+36.9 bps` | Posição LONG ativa há 44.5h (PnL: -0.63% · Stop ATR 1h: $59.36 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 05:15:58 UTC` | Patrimônio: **$979.15 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,981.34 | 🟡 **HOLD LONG** | **+3.11%** | `MACRO_BEAR` | `60%` | `+28.4 bps` | Posição LONG ativa há 53.2h (PnL: +4.00% · Stop ATR 1h: $48,122.48 · MACRO_BEAR) |
| **ETHUSDT** | $1,559.39 | 🟡 **HOLD LONG** | **+2.40%** | `MACRO_BEAR` | `62%` | `+10.3 bps` | Posição LONG ativa há 71.2h (PnL: +2.40% · Stop ATR 1h: $1,533.49 · MACRO_BEAR) |
| **SOLUSDT** | $59.79 | 🟡 **HOLD LONG** | **+2.06%** | `MACRO_BEAR` | `66%` | `+36.9 bps` | Posição LONG ativa há 44.2h (PnL: -0.70% · Stop ATR 1h: $59.36 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 05:00:53 UTC` | Patrimônio: **$979.47 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,084.14 | 🟡 **HOLD LONG** | **+3.11%** | `MACRO_BEAR` | `60%` | `+28.4 bps` | Posição LONG ativa há 53.0h (PnL: +4.22% · Stop ATR 1h: $48,122.48 · MACRO_BEAR) |
| **ETHUSDT** | $1,561.33 | 🟡 **HOLD LONG** | **+2.40%** | `MACRO_BEAR` | `62%` | `+10.3 bps` | Posição LONG ativa há 71.0h (PnL: +2.53% · Stop ATR 1h: $1,533.49 · MACRO_BEAR) |
| **SOLUSDT** | $59.88 | 🟡 **HOLD LONG** | **+2.06%** | `MACRO_BEAR` | `66%` | `+36.9 bps` | Posição LONG ativa há 44.0h (PnL: -0.55% · Stop ATR 1h: $59.36 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 04:45:53 UTC` | Patrimônio: **$978.97 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,948.57 | 🟡 **HOLD LONG** | **+3.15%** | `MACRO_BEAR` | `60%` | `+26.7 bps` | Posição LONG ativa há 52.7h (PnL: +3.93% · Stop ATR 1h: $48,115.26 · MACRO_BEAR) |
| **ETHUSDT** | $1,557.68 | 🟡 **HOLD LONG** | **+2.44%** | `MACRO_BEAR` | `62%` | `+12.7 bps` | Posição LONG ativa há 70.7h (PnL: +2.29% · Stop ATR 1h: $1,533.29 · MACRO_BEAR) |
| **SOLUSDT** | $59.73 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `66%` | `+38.5 bps` | Posição LONG ativa há 43.7h (PnL: -0.80% · Stop ATR 1h: $59.35 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 04:31:00 UTC` | Patrimônio: **$978.96 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,923.05 | 🟡 **HOLD LONG** | **+3.15%** | `MACRO_BEAR` | `60%` | `+26.7 bps` | Posição LONG ativa há 52.5h (PnL: +3.88% · Stop ATR 1h: $48,115.26 · MACRO_BEAR) |
| **ETHUSDT** | $1,557.59 | 🟡 **HOLD LONG** | **+2.44%** | `MACRO_BEAR` | `62%` | `+12.7 bps` | Posição LONG ativa há 70.5h (PnL: +2.28% · Stop ATR 1h: $1,533.29 · MACRO_BEAR) |
| **SOLUSDT** | $59.76 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `66%` | `+38.5 bps` | Posição LONG ativa há 43.5h (PnL: -0.75% · Stop ATR 1h: $59.35 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 04:15:51 UTC` | Patrimônio: **$978.89 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,874.38 | 🟡 **HOLD LONG** | **+3.15%** | `MACRO_BEAR` | `60%` | `+26.7 bps` | Posição LONG ativa há 52.2h (PnL: +3.77% · Stop ATR 1h: $48,115.26 · MACRO_BEAR) |
| **ETHUSDT** | $1,558.80 | 🟡 **HOLD LONG** | **+2.44%** | `MACRO_BEAR` | `62%` | `+12.7 bps` | Posição LONG ativa há 70.2h (PnL: +2.36% · Stop ATR 1h: $1,533.29 · MACRO_BEAR) |
| **SOLUSDT** | $59.71 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `66%` | `+38.5 bps` | Posição LONG ativa há 43.2h (PnL: -0.83% · Stop ATR 1h: $59.35 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 04:01:02 UTC` | Patrimônio: **$979.51 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,045.49 | 🟡 **HOLD LONG** | **+3.15%** | `MACRO_BEAR` | `60%` | `+26.7 bps` | Posição LONG ativa há 52.0h (PnL: +4.14% · Stop ATR 1h: $48,115.26 · MACRO_BEAR) |
| **ETHUSDT** | $1,562.97 | 🟡 **HOLD LONG** | **+2.44%** | `MACRO_BEAR` | `62%` | `+12.7 bps` | Posição LONG ativa há 70.0h (PnL: +2.64% · Stop ATR 1h: $1,533.29 · MACRO_BEAR) |
| **SOLUSDT** | $59.91 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `66%` | `+38.5 bps` | Posição LONG ativa há 43.0h (PnL: -0.50% · Stop ATR 1h: $59.35 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 03:45:39 UTC` | Patrimônio: **$981.41 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,516.60 | 🟡 **HOLD LONG** | **+3.20%** | `MACRO_BEAR` | `59%` | `+37.9 bps` | Posição LONG ativa há 51.7h (PnL: +5.14% · Stop ATR 1h: $48,128.70 · MACRO_BEAR) |
| **ETHUSDT** | $1,575.69 | 🟡 **HOLD LONG** | **+2.48%** | `MACRO_BEAR` | `62%` | `+20.5 bps` | Posição LONG ativa há 69.7h (PnL: +3.47% · Stop ATR 1h: $1,533.60 · MACRO_BEAR) |
| **SOLUSDT** | $60.62 | 🟡 **HOLD LONG** | **+2.20%** | `MACRO_BEAR` | `66%` | `+76.1 bps` | Posição LONG ativa há 42.7h (PnL: +0.68% · Stop ATR 1h: $59.36 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 03:30:58 UTC` | Patrimônio: **$981.12 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,453.47 | 🟡 **HOLD LONG** | **+3.20%** | `MACRO_BEAR` | `59%` | `+37.9 bps` | Posição LONG ativa há 51.5h (PnL: +5.00% · Stop ATR 1h: $48,128.70 · MACRO_BEAR) |
| **ETHUSDT** | $1,572.68 | 🟡 **HOLD LONG** | **+2.48%** | `MACRO_BEAR` | `62%` | `+20.5 bps` | Posição LONG ativa há 69.5h (PnL: +3.28% · Stop ATR 1h: $1,533.60 · MACRO_BEAR) |
| **SOLUSDT** | $60.54 | 🟡 **HOLD LONG** | **+2.20%** | `MACRO_BEAR` | `66%` | `+76.1 bps` | Posição LONG ativa há 42.5h (PnL: +0.55% · Stop ATR 1h: $59.36 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 03:16:02 UTC` | Patrimônio: **$980.68 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,367.52 | 🟡 **HOLD LONG** | **+3.20%** | `MACRO_BEAR` | `59%` | `+37.9 bps` | Posição LONG ativa há 51.3h (PnL: +4.82% · Stop ATR 1h: $48,128.70 · MACRO_BEAR) |
| **ETHUSDT** | $1,568.08 | 🟡 **HOLD LONG** | **+2.48%** | `MACRO_BEAR` | `62%` | `+20.5 bps` | Posição LONG ativa há 69.3h (PnL: +2.97% · Stop ATR 1h: $1,533.60 · MACRO_BEAR) |
| **SOLUSDT** | $60.42 | 🟡 **HOLD LONG** | **+2.20%** | `MACRO_BEAR` | `66%` | `+76.1 bps` | Posição LONG ativa há 42.3h (PnL: +0.35% · Stop ATR 1h: $59.36 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 03:01:06 UTC` | Patrimônio: **$981.21 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,540.88 | 🟡 **HOLD LONG** | **+3.20%** | `MACRO_BEAR` | `59%` | `+37.9 bps` | Posição LONG ativa há 51.0h (PnL: +5.19% · Stop ATR 1h: $48,128.70 · MACRO_BEAR) |
| **ETHUSDT** | $1,571.15 | 🟡 **HOLD LONG** | **+2.48%** | `MACRO_BEAR` | `62%` | `+20.5 bps` | Posição LONG ativa há 69.0h (PnL: +3.18% · Stop ATR 1h: $1,533.60 · MACRO_BEAR) |
| **SOLUSDT** | $60.57 | 🟡 **HOLD LONG** | **+2.20%** | `MACRO_BEAR` | `66%` | `+76.1 bps` | Posição LONG ativa há 42.0h (PnL: +0.60% · Stop ATR 1h: $59.36 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 02:46:05 UTC` | Patrimônio: **$982.37 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,756.01 | 🟡 **HOLD LONG** | **+3.21%** | `MACRO_BEAR` | `59%` | `+23.6 bps` | Posição LONG ativa há 50.8h (PnL: +5.65% · Stop ATR 1h: $48,118.28 · MACRO_BEAR) |
| **ETHUSDT** | $1,582.91 | 🟡 **HOLD LONG** | **+2.51%** | `MACRO_BEAR` | `62%` | `+7.7 bps` | Posição LONG ativa há 68.8h (PnL: +3.95% · Stop ATR 1h: $1,533.32 · MACRO_BEAR) |
| **SOLUSDT** | $60.94 | 🟡 **HOLD LONG** | **+2.24%** | `MACRO_BEAR` | `66%` | `+61.9 bps` | Posição LONG ativa há 41.8h (PnL: +1.21% · Stop ATR 1h: $59.35 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 02:30:46 UTC` | Patrimônio: **$983.37 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,068.18 | 🟡 **HOLD LONG** | **+3.21%** | `MACRO_BEAR` | `59%` | `+23.6 bps` | Posição LONG ativa há 50.5h (PnL: +6.31% · Stop ATR 1h: $48,118.28 · MACRO_BEAR) |
| **ETHUSDT** | $1,589.60 | 🟡 **HOLD LONG** | **+2.51%** | `MACRO_BEAR` | `62%` | `+7.7 bps` | Posição LONG ativa há 68.5h (PnL: +4.39% · Stop ATR 1h: $1,533.32 · MACRO_BEAR) |
| **SOLUSDT** | $61.22 | 🟡 **HOLD LONG** | **+2.24%** | `MACRO_BEAR` | `66%` | `+61.9 bps` | Posição LONG ativa há 41.5h (PnL: +1.68% · Stop ATR 1h: $59.35 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 02:15:53 UTC` | Patrimônio: **$983.12 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,972.64 | 🟡 **HOLD LONG** | **+3.21%** | `MACRO_BEAR` | `59%` | `+23.6 bps` | Posição LONG ativa há 50.2h (PnL: +6.11% · Stop ATR 1h: $48,118.28 · MACRO_BEAR) |
| **ETHUSDT** | $1,587.35 | 🟡 **HOLD LONG** | **+2.51%** | `MACRO_BEAR` | `62%` | `+7.7 bps` | Posição LONG ativa há 68.2h (PnL: +4.24% · Stop ATR 1h: $1,533.32 · MACRO_BEAR) |
| **SOLUSDT** | $61.20 | 🟡 **HOLD LONG** | **+2.24%** | `MACRO_BEAR` | `66%` | `+61.9 bps` | Posição LONG ativa há 41.2h (PnL: +1.64% · Stop ATR 1h: $59.35 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 02:01:03 UTC` | Patrimônio: **$983.49 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,037.93 | 🟡 **HOLD LONG** | **+3.21%** | `MACRO_BEAR` | `59%` | `+23.6 bps` | Posição LONG ativa há 50.0h (PnL: +6.24% · Stop ATR 1h: $48,118.28 · MACRO_BEAR) |
| **ETHUSDT** | $1,590.85 | 🟡 **HOLD LONG** | **+2.51%** | `MACRO_BEAR` | `62%` | `+7.7 bps` | Posição LONG ativa há 68.0h (PnL: +4.47% · Stop ATR 1h: $1,533.32 · MACRO_BEAR) |
| **SOLUSDT** | $61.33 | 🟡 **HOLD LONG** | **+2.24%** | `MACRO_BEAR` | `66%` | `+61.9 bps` | Posição LONG ativa há 41.0h (PnL: +1.86% · Stop ATR 1h: $59.35 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 01:45:56 UTC` | Patrimônio: **$983.60 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,003.21 | 🟡 **HOLD LONG** | **+3.19%** | `MACRO_BEAR` | `60%` | `+21.0 bps` | Posição LONG ativa há 49.7h (PnL: +6.17% · Stop ATR 1h: $48,101.26 · MACRO_BEAR) |
| **ETHUSDT** | $1,591.55 | 🟡 **HOLD LONG** | **+2.49%** | `MACRO_BEAR` | `62%` | `+11.7 bps` | Posição LONG ativa há 67.7h (PnL: +4.51% · Stop ATR 1h: $1,532.99 · MACRO_BEAR) |
| **SOLUSDT** | $61.46 | 🟡 **HOLD LONG** | **+2.24%** | `MACRO_BEAR` | `66%` | `+63.4 bps` | Posição LONG ativa há 40.7h (PnL: +2.08% · Stop ATR 1h: $59.33 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 01:30:58 UTC` | Patrimônio: **$983.79 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,054.68 | 🟡 **HOLD LONG** | **+3.19%** | `MACRO_BEAR` | `60%` | `+21.0 bps` | Posição LONG ativa há 49.5h (PnL: +6.28% · Stop ATR 1h: $48,101.26 · MACRO_BEAR) |
| **ETHUSDT** | $1,592.65 | 🟡 **HOLD LONG** | **+2.49%** | `MACRO_BEAR` | `62%` | `+11.7 bps` | Posição LONG ativa há 67.5h (PnL: +4.59% · Stop ATR 1h: $1,532.99 · MACRO_BEAR) |
| **SOLUSDT** | $61.54 | 🟡 **HOLD LONG** | **+2.24%** | `MACRO_BEAR` | `66%` | `+63.4 bps` | Posição LONG ativa há 40.5h (PnL: +2.21% · Stop ATR 1h: $59.33 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 01:15:58 UTC` | Patrimônio: **$983.26 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,939.68 | 🟡 **HOLD LONG** | **+3.19%** | `MACRO_BEAR` | `60%` | `+21.0 bps` | Posição LONG ativa há 49.2h (PnL: +6.04% · Stop ATR 1h: $48,101.26 · MACRO_BEAR) |
| **ETHUSDT** | $1,588.93 | 🟡 **HOLD LONG** | **+2.49%** | `MACRO_BEAR` | `62%` | `+11.7 bps` | Posição LONG ativa há 67.2h (PnL: +4.34% · Stop ATR 1h: $1,532.99 · MACRO_BEAR) |
| **SOLUSDT** | $61.32 | 🟡 **HOLD LONG** | **+2.24%** | `MACRO_BEAR` | `66%` | `+63.4 bps` | Posição LONG ativa há 40.2h (PnL: +1.84% · Stop ATR 1h: $59.33 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 01:01:02 UTC` | Patrimônio: **$982.97 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,877.53 | 🟡 **HOLD LONG** | **+3.19%** | `MACRO_BEAR` | `60%` | `+21.0 bps` | Posição LONG ativa há 49.0h (PnL: +5.90% · Stop ATR 1h: $48,101.26 · MACRO_BEAR) |
| **ETHUSDT** | $1,587.02 | 🟡 **HOLD LONG** | **+2.49%** | `MACRO_BEAR` | `62%` | `+11.7 bps` | Posição LONG ativa há 67.0h (PnL: +4.22% · Stop ATR 1h: $1,532.99 · MACRO_BEAR) |
| **SOLUSDT** | $61.20 | 🟡 **HOLD LONG** | **+2.24%** | `MACRO_BEAR` | `66%` | `+63.4 bps` | Posição LONG ativa há 40.0h (PnL: +1.64% · Stop ATR 1h: $59.33 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 00:45:58 UTC` | Patrimônio: **$983.15 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,910.60 | 🟡 **HOLD LONG** | **+3.18%** | `MACRO_BEAR` | `60%` | `+22.5 bps` | Posição LONG ativa há 48.7h (PnL: +5.97% · Stop ATR 1h: $48,067.28 · MACRO_BEAR) |
| **ETHUSDT** | $1,588.26 | 🟡 **HOLD LONG** | **+2.48%** | `MACRO_BEAR` | `64%` | `+9.1 bps` | Posição LONG ativa há 66.7h (PnL: +4.30% · Stop ATR 1h: $1,532.35 · MACRO_BEAR) |
| **SOLUSDT** | $61.28 | 🟡 **HOLD LONG** | **+2.25%** | `MACRO_BEAR` | `68%` | `+48.0 bps` | Posição LONG ativa há 39.7h (PnL: +1.78% · Stop ATR 1h: $59.26 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 00:31:06 UTC` | Patrimônio: **$982.92 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,853.29 | 🟡 **HOLD LONG** | **+3.18%** | `MACRO_BEAR` | `60%` | `+22.5 bps` | Posição LONG ativa há 48.5h (PnL: +5.85% · Stop ATR 1h: $48,067.28 · MACRO_BEAR) |
| **ETHUSDT** | $1,585.96 | 🟡 **HOLD LONG** | **+2.48%** | `MACRO_BEAR` | `64%` | `+9.1 bps` | Posição LONG ativa há 66.5h (PnL: +4.15% · Stop ATR 1h: $1,532.35 · MACRO_BEAR) |
| **SOLUSDT** | $61.23 | 🟡 **HOLD LONG** | **+2.25%** | `MACRO_BEAR` | `68%` | `+48.0 bps` | Posição LONG ativa há 39.5h (PnL: +1.69% · Stop ATR 1h: $59.26 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 00:16:06 UTC` | Patrimônio: **$982.66 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,771.01 | 🟡 **HOLD LONG** | **+3.18%** | `MACRO_BEAR` | `60%` | `+22.5 bps` | Posição LONG ativa há 48.3h (PnL: +5.68% · Stop ATR 1h: $48,067.28 · MACRO_BEAR) |
| **ETHUSDT** | $1,583.55 | 🟡 **HOLD LONG** | **+2.48%** | `MACRO_BEAR` | `64%` | `+9.1 bps` | Posição LONG ativa há 66.3h (PnL: +3.99% · Stop ATR 1h: $1,532.35 · MACRO_BEAR) |
| **SOLUSDT** | $61.19 | 🟡 **HOLD LONG** | **+2.25%** | `MACRO_BEAR` | `68%` | `+48.0 bps` | Posição LONG ativa há 39.3h (PnL: +1.63% · Stop ATR 1h: $59.26 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 00:01:05 UTC` | Patrimônio: **$983.24 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,907.33 | 🟡 **HOLD LONG** | **+3.18%** | `MACRO_BEAR` | `60%` | `+22.5 bps` | Posição LONG ativa há 48.0h (PnL: +5.97% · Stop ATR 1h: $48,067.28 · MACRO_BEAR) |
| **ETHUSDT** | $1,589.41 | 🟡 **HOLD LONG** | **+2.48%** | `MACRO_BEAR` | `64%` | `+9.1 bps` | Posição LONG ativa há 66.0h (PnL: +4.37% · Stop ATR 1h: $1,532.35 · MACRO_BEAR) |
| **SOLUSDT** | $61.33 | 🟡 **HOLD LONG** | **+2.25%** | `MACRO_BEAR` | `68%` | `+48.0 bps` | Posição LONG ativa há 39.0h (PnL: +1.86% · Stop ATR 1h: $59.26 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 23:45:51 UTC` | Patrimônio: **$983.59 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,973.33 | 🟡 **HOLD LONG** | **+3.16%** | `MACRO_BEAR` | `60%` | `+22.1 bps` | Posição LONG ativa há 47.7h (PnL: +6.11% · Stop ATR 1h: $48,021.34 · MACRO_BEAR) |
| **ETHUSDT** | $1,591.52 | 🟡 **HOLD LONG** | **+2.47%** | `MACRO_BEAR` | `64%` | `+30.9 bps` | Posição LONG ativa há 65.7h (PnL: +4.51% · Stop ATR 1h: $1,531.13 · MACRO_BEAR) |
| **SOLUSDT** | $61.50 | 🟡 **HOLD LONG** | **+2.25%** | `MACRO_BEAR` | `68%` | `+62.2 bps` | Posição LONG ativa há 38.7h (PnL: +2.14% · Stop ATR 1h: $59.17 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 23:30:43 UTC` | Patrimônio: **$983.23 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,880.10 | 🟡 **HOLD LONG** | **+3.16%** | `MACRO_BEAR` | `60%` | `+22.1 bps` | Posição LONG ativa há 47.5h (PnL: +5.91% · Stop ATR 1h: $48,021.34 · MACRO_BEAR) |
| **ETHUSDT** | $1,588.76 | 🟡 **HOLD LONG** | **+2.47%** | `MACRO_BEAR` | `64%` | `+30.9 bps` | Posição LONG ativa há 65.5h (PnL: +4.33% · Stop ATR 1h: $1,531.13 · MACRO_BEAR) |
| **SOLUSDT** | $61.38 | 🟡 **HOLD LONG** | **+2.25%** | `MACRO_BEAR` | `68%` | `+62.2 bps` | Posição LONG ativa há 38.5h (PnL: +1.94% · Stop ATR 1h: $59.17 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 23:16:00 UTC` | Patrimônio: **$983.74 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,014.84 | 🟡 **HOLD LONG** | **+3.16%** | `MACRO_BEAR` | `60%` | `+22.1 bps` | Posição LONG ativa há 47.2h (PnL: +6.20% · Stop ATR 1h: $48,021.34 · MACRO_BEAR) |
| **ETHUSDT** | $1,592.98 | 🟡 **HOLD LONG** | **+2.47%** | `MACRO_BEAR` | `64%` | `+30.9 bps` | Posição LONG ativa há 65.2h (PnL: +4.61% · Stop ATR 1h: $1,531.13 · MACRO_BEAR) |
| **SOLUSDT** | $61.53 | 🟡 **HOLD LONG** | **+2.25%** | `MACRO_BEAR` | `68%` | `+62.2 bps` | Posição LONG ativa há 38.2h (PnL: +2.19% · Stop ATR 1h: $59.17 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 23:00:56 UTC` | Patrimônio: **$983.44 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,956.60 | 🟡 **HOLD LONG** | **+3.16%** | `MACRO_BEAR` | `60%` | `+22.1 bps` | Posição LONG ativa há 47.0h (PnL: +6.07% · Stop ATR 1h: $48,021.34 · MACRO_BEAR) |
| **ETHUSDT** | $1,590.22 | 🟡 **HOLD LONG** | **+2.47%** | `MACRO_BEAR` | `64%` | `+30.9 bps` | Posição LONG ativa há 65.0h (PnL: +4.43% · Stop ATR 1h: $1,531.13 · MACRO_BEAR) |
| **SOLUSDT** | $61.42 | 🟡 **HOLD LONG** | **+2.25%** | `MACRO_BEAR` | `68%` | `+62.2 bps` | Posição LONG ativa há 38.0h (PnL: +2.01% · Stop ATR 1h: $59.17 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 22:45:41 UTC` | Patrimônio: **$983.13 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,829.88 | 🟡 **HOLD LONG** | **+3.14%** | `MACRO_BEAR` | `61%` | `+14.0 bps` | Posição LONG ativa há 46.7h (PnL: +5.80% · Stop ATR 1h: $47,943.55 · MACRO_BEAR) |
| **ETHUSDT** | $1,588.23 | 🟡 **HOLD LONG** | **+2.45%** | `MACRO_BEAR` | `64%` | `+13.2 bps` | Posição LONG ativa há 64.7h (PnL: +4.30% · Stop ATR 1h: $1,529.72 · MACRO_BEAR) |
| **SOLUSDT** | $61.38 | 🟡 **HOLD LONG** | **+2.25%** | `MACRO_BEAR` | `68%` | `+47.9 bps` | Posição LONG ativa há 37.7h (PnL: +1.94% · Stop ATR 1h: $59.10 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 22:30:56 UTC` | Patrimônio: **$983.19 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,864.69 | 🟡 **HOLD LONG** | **+3.14%** | `MACRO_BEAR` | `61%` | `+14.0 bps` | Posição LONG ativa há 46.5h (PnL: +5.88% · Stop ATR 1h: $47,943.55 · MACRO_BEAR) |
| **ETHUSDT** | $1,589.45 | 🟡 **HOLD LONG** | **+2.45%** | `MACRO_BEAR` | `64%` | `+13.2 bps` | Posição LONG ativa há 64.5h (PnL: +4.38% · Stop ATR 1h: $1,529.72 · MACRO_BEAR) |
| **SOLUSDT** | $61.34 | 🟡 **HOLD LONG** | **+2.25%** | `MACRO_BEAR` | `68%` | `+47.9 bps` | Posição LONG ativa há 37.5h (PnL: +1.88% · Stop ATR 1h: $59.10 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 22:15:45 UTC` | Patrimônio: **$984.28 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,098.52 | 🟡 **HOLD LONG** | **+3.14%** | `MACRO_BEAR` | `61%` | `+14.0 bps` | Posição LONG ativa há 46.2h (PnL: +6.37% · Stop ATR 1h: $47,943.55 · MACRO_BEAR) |
| **ETHUSDT** | $1,599.88 | 🟡 **HOLD LONG** | **+2.45%** | `MACRO_BEAR` | `64%` | `+13.2 bps` | Posição LONG ativa há 64.2h (PnL: +5.06% · Stop ATR 1h: $1,529.72 · MACRO_BEAR) |
| **SOLUSDT** | $61.66 | 🟡 **HOLD LONG** | **+2.25%** | `MACRO_BEAR` | `68%` | `+47.9 bps` | Posição LONG ativa há 37.2h (PnL: +2.41% · Stop ATR 1h: $59.10 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 22:01:02 UTC` | Patrimônio: **$982.84 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,799.45 | 🟡 **HOLD LONG** | **+3.14%** | `MACRO_BEAR` | `61%` | `+14.0 bps` | Posição LONG ativa há 46.0h (PnL: +5.74% · Stop ATR 1h: $47,943.55 · MACRO_BEAR) |
| **ETHUSDT** | $1,586.44 | 🟡 **HOLD LONG** | **+2.45%** | `MACRO_BEAR` | `64%` | `+13.2 bps` | Posição LONG ativa há 64.0h (PnL: +4.18% · Stop ATR 1h: $1,529.72 · MACRO_BEAR) |
| **SOLUSDT** | $61.20 | 🟡 **HOLD LONG** | **+2.25%** | `MACRO_BEAR` | `68%` | `+47.9 bps` | Posição LONG ativa há 37.0h (PnL: +1.64% · Stop ATR 1h: $59.10 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 21:45:49 UTC` | Patrimônio: **$982.76 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,718.44 | 🟡 **HOLD LONG** | **+3.12%** | `MACRO_BEAR` | `61%` | `+34.8 bps` | Posição LONG ativa há 45.7h (PnL: +5.57% · Stop ATR 1h: $47,889.51 · MACRO_BEAR) |
| **ETHUSDT** | $1,586.13 | 🟡 **HOLD LONG** | **+2.44%** | `MACRO_BEAR` | `65%` | `+1.3 bps` | Posição LONG ativa há 63.7h (PnL: +4.16% · Stop ATR 1h: $1,528.60 · MACRO_BEAR) |
| **SOLUSDT** | $61.25 | 🟡 **HOLD LONG** | **+2.26%** | `MACRO_BEAR` | `69%` | `+42.9 bps` | Posição LONG ativa há 36.7h (PnL: +1.73% · Stop ATR 1h: $59.01 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 21:30:44 UTC` | Patrimônio: **$982.46 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,683.28 | 🟡 **HOLD LONG** | **+3.12%** | `MACRO_BEAR` | `61%` | `+34.8 bps` | Posição LONG ativa há 45.5h (PnL: +5.49% · Stop ATR 1h: $47,889.51 · MACRO_BEAR) |
| **ETHUSDT** | $1,583.12 | 🟡 **HOLD LONG** | **+2.44%** | `MACRO_BEAR` | `65%` | `+1.3 bps` | Posição LONG ativa há 63.5h (PnL: +3.96% · Stop ATR 1h: $1,528.60 · MACRO_BEAR) |
| **SOLUSDT** | $61.13 | 🟡 **HOLD LONG** | **+2.26%** | `MACRO_BEAR` | `69%` | `+42.9 bps` | Posição LONG ativa há 36.5h (PnL: +1.53% · Stop ATR 1h: $59.01 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 21:15:58 UTC` | Patrimônio: **$981.59 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,468.97 | 🟡 **HOLD LONG** | **+3.12%** | `MACRO_BEAR` | `61%` | `+34.8 bps` | Posição LONG ativa há 45.2h (PnL: +5.04% · Stop ATR 1h: $47,889.51 · MACRO_BEAR) |
| **ETHUSDT** | $1,574.75 | 🟡 **HOLD LONG** | **+2.44%** | `MACRO_BEAR` | `65%` | `+1.3 bps` | Posição LONG ativa há 63.2h (PnL: +3.41% · Stop ATR 1h: $1,528.60 · MACRO_BEAR) |
| **SOLUSDT** | $60.91 | 🟡 **HOLD LONG** | **+2.26%** | `MACRO_BEAR` | `69%` | `+42.9 bps` | Posição LONG ativa há 36.2h (PnL: +1.16% · Stop ATR 1h: $59.01 · MACRO_BEAR) |
