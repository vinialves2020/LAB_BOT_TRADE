# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-21 11:15:43 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-21 11:15:43 UTC` | Patrimônio: **$983.12 USDT** (Caixa: `$906.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,113.41 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `65%` | `+28.7 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,488.82 | 🚪 **CLOSE** | **+2.26%** | `MACRO_BEAR` | `78%` | `-28.2 bps` | Chandelier ATR(5.5x) LONG acionado (stop $1,490.61 · melhor +3.48% · realizou -2.76%) |
| **SOLUSDT** | $57.85 | 🟡 **HOLD LONG** | **+1.44%** | `MACRO_BEAR` | `71%` | `-8.7 bps` | Posição LONG ativa há 48.2h (PnL: -3.65% · Stop ATR: $57.80 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 11:00:55 UTC` | Patrimônio: **$983.37 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,142.87 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `65%` | `+28.7 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,493.04 | 🟡 **HOLD LONG** | **+2.26%** | `MACRO_BEAR` | `78%` | `-28.2 bps` | Posição LONG ativa há 61.0h (PnL: -2.48% · Stop ATR: $1,491.24 · MACRO_BEAR) |
| **SOLUSDT** | $57.85 | 🟡 **HOLD LONG** | **+1.44%** | `MACRO_BEAR` | `71%` | `-8.7 bps` | Posição LONG ativa há 48.0h (PnL: -3.65% · Stop ATR: $57.81 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 10:45:41 UTC` | Patrimônio: **$983.50 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,214.43 | ⚪ **CASH** | **-0.05%** | `MACRO_BEAR` | `65%` | `+36.9 bps` | Tendência neutra (-0.05% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,493.29 | 🟡 **HOLD LONG** | **+2.36%** | `MACRO_BEAR` | `78%` | `-22.8 bps` | Posição LONG ativa há 60.7h (PnL: -2.47% · Stop ATR: $1,490.64 · MACRO_BEAR) |
| **SOLUSDT** | $57.94 | 🟡 **HOLD LONG** | **+1.53%** | `MACRO_BEAR` | `71%` | `-5.4 bps` | Posição LONG ativa há 47.7h (PnL: -3.50% · Stop ATR: $57.79 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 10:30:53 UTC` | Patrimônio: **$983.35 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,177.96 | ⚪ **CASH** | **-0.06%** | `MACRO_BEAR` | `65%` | `+36.9 bps` | Tendência neutra (-0.06% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,491.70 | 🟡 **HOLD LONG** | **+2.36%** | `MACRO_BEAR` | `78%` | `-22.8 bps` | Posição LONG ativa há 60.5h (PnL: -2.57% · Stop ATR: $1,490.64 · MACRO_BEAR) |
| **SOLUSDT** | $57.88 | 🟡 **HOLD LONG** | **+1.53%** | `MACRO_BEAR` | `71%` | `-5.4 bps` | Posição LONG ativa há 47.5h (PnL: -3.60% · Stop ATR: $57.79 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 10:15:56 UTC` | Patrimônio: **$983.61 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,218.93 | ⚪ **CASH** | **-0.05%** | `MACRO_BEAR` | `65%` | `+36.9 bps` | Tendência neutra (-0.05% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,493.61 | 🟡 **HOLD LONG** | **+2.36%** | `MACRO_BEAR` | `78%` | `-22.8 bps` | Posição LONG ativa há 60.2h (PnL: -2.45% · Stop ATR: $1,490.64 · MACRO_BEAR) |
| **SOLUSDT** | $58.01 | 🟡 **HOLD LONG** | **+1.53%** | `MACRO_BEAR` | `71%` | `-5.4 bps` | Posição LONG ativa há 47.2h (PnL: -3.38% · Stop ATR: $57.79 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 10:01:05 UTC` | Patrimônio: **$983.92 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,350.69 | ⚪ **CASH** | **-0.04%** | `MACRO_BEAR` | `65%` | `+36.9 bps` | Tendência neutra (-0.04% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,497.66 | 🟡 **HOLD LONG** | **+2.37%** | `MACRO_BEAR` | `78%` | `-22.8 bps` | Posição LONG ativa há 60.0h (PnL: -2.18% · Stop ATR: $1,491.28 · MACRO_BEAR) |
| **SOLUSDT** | $58.10 | 🟡 **HOLD LONG** | **+1.54%** | `MACRO_BEAR` | `71%` | `-5.4 bps` | Posição LONG ativa há 47.0h (PnL: -3.23% · Stop ATR: $57.82 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 09:45:52 UTC` | Patrimônio: **$984.03 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,403.81 | ⚪ **CASH** | **+0.01%** | `MACRO_BEAR` | `65%` | `+33.7 bps` | Tendência neutra (+0.01% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,498.99 | 🟡 **HOLD LONG** | **+2.46%** | `MACRO_BEAR` | `78%` | `-25.7 bps` | Posição LONG ativa há 59.7h (PnL: -2.10% · Stop ATR: $1,489.50 · MACRO_BEAR) |
| **SOLUSDT** | $58.14 | 🟡 **HOLD LONG** | **+1.61%** | `MACRO_BEAR` | `71%` | `+20.5 bps` | Posição LONG ativa há 46.7h (PnL: -3.16% · Stop ATR: $57.78 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 09:31:03 UTC` | Patrimônio: **$983.80 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,373.95 | ⚪ **CASH** | **+0.01%** | `MACRO_BEAR` | `65%` | `+33.7 bps` | Tendência neutra (+0.01% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,498.10 | 🟡 **HOLD LONG** | **+2.46%** | `MACRO_BEAR` | `78%` | `-25.7 bps` | Posição LONG ativa há 59.5h (PnL: -2.15% · Stop ATR: $1,489.50 · MACRO_BEAR) |
| **SOLUSDT** | $58.00 | 🟡 **HOLD LONG** | **+1.61%** | `MACRO_BEAR` | `71%` | `+20.5 bps` | Posição LONG ativa há 46.5h (PnL: -3.40% · Stop ATR: $57.78 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 09:15:42 UTC` | Patrimônio: **$983.78 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,410.69 | ⚪ **CASH** | **+0.01%** | `MACRO_BEAR` | `65%` | `+33.7 bps` | Tendência neutra (+0.01% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,497.90 | 🟡 **HOLD LONG** | **+2.46%** | `MACRO_BEAR` | `78%` | `-25.7 bps` | Posição LONG ativa há 59.2h (PnL: -2.17% · Stop ATR: $1,489.50 · MACRO_BEAR) |
| **SOLUSDT** | $57.99 | 🟡 **HOLD LONG** | **+1.61%** | `MACRO_BEAR` | `71%` | `+20.5 bps` | Posição LONG ativa há 46.2h (PnL: -3.41% · Stop ATR: $57.78 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 09:01:11 UTC` | Patrimônio: **$983.67 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,374.39 | ⚪ **CASH** | **+0.01%** | `MACRO_BEAR` | `65%` | `+33.7 bps` | Tendência neutra (+0.01% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,494.56 | 🟡 **HOLD LONG** | **+2.45%** | `MACRO_BEAR` | `78%` | `-25.7 bps` | Posição LONG ativa há 59.0h (PnL: -2.38% · Stop ATR: $1,489.88 · MACRO_BEAR) |
| **SOLUSDT** | $58.02 | 🟡 **HOLD LONG** | **+1.61%** | `MACRO_BEAR` | `71%` | `+20.5 bps` | Posição LONG ativa há 46.0h (PnL: -3.36% · Stop ATR: $57.79 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 08:45:41 UTC` | Patrimônio: **$984.51 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,627.59 | ⚪ **CASH** | **+0.09%** | `MACRO_BEAR` | `64%` | `+35.4 bps` | Tendência neutra (+0.09% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,502.96 | 🟡 **HOLD LONG** | **+2.57%** | `MACRO_BEAR` | `77%` | `-4.1 bps` | Posição LONG ativa há 58.7h (PnL: -1.84% · Stop ATR: $1,490.19 · MACRO_BEAR) |
| **SOLUSDT** | $58.36 | 🟡 **HOLD LONG** | **+1.71%** | `MACRO_BEAR` | `70%` | `+23.8 bps` | Posição LONG ativa há 45.7h (PnL: -2.80% · Stop ATR: $57.79 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 08:30:50 UTC` | Patrimônio: **$984.70 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,558.70 | ⚪ **CASH** | **+0.09%** | `MACRO_BEAR` | `64%` | `+35.4 bps` | Tendência neutra (+0.09% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,506.19 | 🟡 **HOLD LONG** | **+2.58%** | `MACRO_BEAR` | `77%` | `-4.1 bps` | Posição LONG ativa há 58.5h (PnL: -1.63% · Stop ATR: $1,490.19 · MACRO_BEAR) |
| **SOLUSDT** | $58.39 | 🟡 **HOLD LONG** | **+1.71%** | `MACRO_BEAR` | `70%` | `+23.8 bps` | Posição LONG ativa há 45.5h (PnL: -2.75% · Stop ATR: $57.79 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 08:16:01 UTC` | Patrimônio: **$985.55 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,727.86 | ⚪ **CASH** | **+0.10%** | `MACRO_BEAR` | `64%` | `+35.4 bps` | Tendência neutra (+0.10% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,510.66 | 🟡 **HOLD LONG** | **+2.59%** | `MACRO_BEAR` | `77%` | `-4.1 bps` | Posição LONG ativa há 58.3h (PnL: -1.33% · Stop ATR: $1,490.95 · MACRO_BEAR) |
| **SOLUSDT** | $58.88 | 🟡 **HOLD LONG** | **+1.74%** | `MACRO_BEAR` | `69%` | `+23.8 bps` | Posição LONG ativa há 45.3h (PnL: -1.93% · Stop ATR: $57.83 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 08:01:01 UTC` | Patrimônio: **$986.34 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,923.58 | ⚪ **CASH** | **+0.11%** | `MACRO_BEAR` | `64%` | `+35.4 bps` | Tendência neutra (+0.11% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,520.94 | 🟡 **HOLD LONG** | **+2.60%** | `MACRO_BEAR` | `76%` | `-4.1 bps` | Posição LONG ativa há 58.0h (PnL: -0.66% · Stop ATR: $1,491.81 · MACRO_BEAR) |
| **SOLUSDT** | $59.11 | 🟡 **HOLD LONG** | **+1.75%** | `MACRO_BEAR` | `69%` | `+23.8 bps` | Posição LONG ativa há 45.0h (PnL: -1.55% · Stop ATR: $57.85 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 07:45:52 UTC` | Patrimônio: **$986.25 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,972.90 | ⚪ **CASH** | **+0.13%** | `MACRO_BEAR` | `64%` | `+35.0 bps` | Tendência neutra (+0.13% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,521.94 | 🟡 **HOLD LONG** | **+2.65%** | `MACRO_BEAR` | `77%` | `+1.3 bps` | Posição LONG ativa há 57.7h (PnL: -0.60% · Stop ATR: $1,491.55 · MACRO_BEAR) |
| **SOLUSDT** | $59.01 | 🟡 **HOLD LONG** | **+1.77%** | `MACRO_BEAR` | `69%` | `+24.1 bps` | Posição LONG ativa há 44.7h (PnL: -1.72% · Stop ATR: $57.83 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 07:30:49 UTC` | Patrimônio: **$986.31 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,989.69 | ⚪ **CASH** | **+0.13%** | `MACRO_BEAR` | `64%` | `+35.0 bps` | Tendência neutra (+0.13% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,519.82 | 🟡 **HOLD LONG** | **+2.65%** | `MACRO_BEAR` | `77%` | `+1.3 bps` | Posição LONG ativa há 57.5h (PnL: -0.73% · Stop ATR: $1,491.78 · MACRO_BEAR) |
| **SOLUSDT** | $59.13 | 🟡 **HOLD LONG** | **+1.78%** | `MACRO_BEAR` | `69%` | `+24.1 bps` | Posição LONG ativa há 44.5h (PnL: -1.52% · Stop ATR: $57.84 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 07:15:45 UTC` | Patrimônio: **$986.41 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,856.13 | ⚪ **CASH** | **+0.13%** | `MACRO_BEAR` | `64%` | `+35.0 bps` | Tendência neutra (+0.13% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,519.11 | 🟡 **HOLD LONG** | **+2.65%** | `MACRO_BEAR` | `77%` | `+1.3 bps` | Posição LONG ativa há 57.2h (PnL: -0.78% · Stop ATR: $1,491.91 · MACRO_BEAR) |
| **SOLUSDT** | $59.23 | 🟡 **HOLD LONG** | **+1.78%** | `MACRO_BEAR` | `69%` | `+24.1 bps` | Posição LONG ativa há 44.2h (PnL: -1.35% · Stop ATR: $57.85 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 07:01:07 UTC` | Patrimônio: **$986.43 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,888.79 | ⚪ **CASH** | **+0.13%** | `MACRO_BEAR` | `64%` | `+35.0 bps` | Tendência neutra (+0.13% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,519.52 | 🟡 **HOLD LONG** | **+2.65%** | `MACRO_BEAR` | `77%` | `+1.3 bps` | Posição LONG ativa há 57.0h (PnL: -0.75% · Stop ATR: $1,491.97 · MACRO_BEAR) |
| **SOLUSDT** | $59.23 | 🟡 **HOLD LONG** | **+1.78%** | `MACRO_BEAR` | `69%` | `+24.1 bps` | Posição LONG ativa há 44.0h (PnL: -1.35% · Stop ATR: $57.85 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 06:45:46 UTC` | Patrimônio: **$986.54 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,912.66 | ⚪ **CASH** | **+0.16%** | `MACRO_BEAR` | `64%` | `+39.0 bps` | Tendência neutra (+0.16% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,520.44 | 🟡 **HOLD LONG** | **+2.70%** | `MACRO_BEAR` | `77%` | `-4.4 bps` | Posição LONG ativa há 56.7h (PnL: -0.69% · Stop ATR: $1,491.69 · MACRO_BEAR) |
| **SOLUSDT** | $59.28 | 🟡 **HOLD LONG** | **+1.81%** | `MACRO_BEAR` | `69%` | `+25.5 bps` | Posição LONG ativa há 43.7h (PnL: -1.27% · Stop ATR: $57.83 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 06:30:46 UTC` | Patrimônio: **$986.83 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,990.24 | ⚪ **CASH** | **+0.16%** | `MACRO_BEAR` | `64%` | `+39.0 bps` | Tendência neutra (+0.16% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,521.98 | 🟡 **HOLD LONG** | **+2.71%** | `MACRO_BEAR` | `77%` | `-4.4 bps` | Posição LONG ativa há 56.5h (PnL: -0.59% · Stop ATR: $1,491.92 · MACRO_BEAR) |
| **SOLUSDT** | $59.45 | 🟡 **HOLD LONG** | **+1.82%** | `MACRO_BEAR` | `69%` | `+25.5 bps` | Posição LONG ativa há 43.5h (PnL: -0.98% · Stop ATR: $57.84 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 06:15:53 UTC` | Patrimônio: **$986.25 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,791.12 | ⚪ **CASH** | **+0.15%** | `MACRO_BEAR` | `64%` | `+39.0 bps` | Tendência neutra (+0.15% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,514.75 | 🟡 **HOLD LONG** | **+2.69%** | `MACRO_BEAR` | `77%` | `-4.4 bps` | Posição LONG ativa há 56.2h (PnL: -1.07% · Stop ATR: $1,492.54 · MACRO_BEAR) |
| **SOLUSDT** | $59.26 | 🟡 **HOLD LONG** | **+1.81%** | `MACRO_BEAR` | `69%` | `+25.5 bps` | Posição LONG ativa há 43.2h (PnL: -1.30% · Stop ATR: $57.85 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 06:00:58 UTC` | Patrimônio: **$986.18 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,762.19 | ⚪ **CASH** | **+0.15%** | `MACRO_BEAR` | `64%` | `+39.0 bps` | Tendência neutra (+0.15% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,513.69 | 🟡 **HOLD LONG** | **+2.69%** | `MACRO_BEAR` | `77%` | `-4.4 bps` | Posição LONG ativa há 56.0h (PnL: -1.14% · Stop ATR: $1,492.78 · MACRO_BEAR) |
| **SOLUSDT** | $59.25 | 🟡 **HOLD LONG** | **+1.81%** | `MACRO_BEAR` | `69%` | `+25.5 bps` | Posição LONG ativa há 43.0h (PnL: -1.32% · Stop ATR: $57.86 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 05:45:53 UTC` | Patrimônio: **$985.73 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,592.34 | ⚪ **CASH** | **+0.18%** | `MACRO_BEAR` | `64%` | `+40.4 bps` | Tendência neutra (+0.18% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,508.74 | 🟡 **HOLD LONG** | **+2.75%** | `MACRO_BEAR` | `77%` | `-1.2 bps` | Posição LONG ativa há 55.7h (PnL: -1.46% · Stop ATR: $1,492.34 · MACRO_BEAR) |
| **SOLUSDT** | $59.08 | 🟡 **HOLD LONG** | **+1.83%** | `MACRO_BEAR` | `69%` | `+25.4 bps` | Posição LONG ativa há 42.7h (PnL: -1.60% · Stop ATR: $57.84 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 05:30:59 UTC` | Patrimônio: **$985.63 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,600.07 | ⚪ **CASH** | **+0.18%** | `MACRO_BEAR` | `64%` | `+40.4 bps` | Tendência neutra (+0.18% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,507.81 | 🟡 **HOLD LONG** | **+2.75%** | `MACRO_BEAR` | `77%` | `-1.2 bps` | Posição LONG ativa há 55.5h (PnL: -1.52% · Stop ATR: $1,492.34 · MACRO_BEAR) |
| **SOLUSDT** | $59.04 | 🟡 **HOLD LONG** | **+1.83%** | `MACRO_BEAR` | `69%` | `+25.4 bps` | Posição LONG ativa há 42.5h (PnL: -1.67% · Stop ATR: $57.84 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 05:16:00 UTC` | Patrimônio: **$985.68 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,619.66 | ⚪ **CASH** | **+0.18%** | `MACRO_BEAR` | `64%` | `+40.4 bps` | Tendência neutra (+0.18% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,506.50 | 🟡 **HOLD LONG** | **+2.74%** | `MACRO_BEAR` | `77%` | `-1.2 bps` | Posição LONG ativa há 55.3h (PnL: -1.60% · Stop ATR: $1,492.41 · MACRO_BEAR) |
| **SOLUSDT** | $59.12 | 🟡 **HOLD LONG** | **+1.83%** | `MACRO_BEAR` | `69%` | `+25.4 bps` | Posição LONG ativa há 42.3h (PnL: -1.53% · Stop ATR: $57.85 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 05:00:49 UTC` | Patrimônio: **$986.02 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,695.55 | ⚪ **CASH** | **+0.18%** | `MACRO_BEAR` | `64%` | `+40.4 bps` | Tendência neutra (+0.18% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,509.85 | 🟡 **HOLD LONG** | **+2.75%** | `MACRO_BEAR` | `77%` | `-1.2 bps` | Posição LONG ativa há 55.0h (PnL: -1.39% · Stop ATR: $1,492.75 · MACRO_BEAR) |
| **SOLUSDT** | $59.26 | 🟡 **HOLD LONG** | **+1.84%** | `MACRO_BEAR` | `69%` | `+25.4 bps` | Posição LONG ativa há 42.0h (PnL: -1.30% · Stop ATR: $57.86 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 04:45:52 UTC` | Patrimônio: **$985.80 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,655.23 | ⚪ **CASH** | **+0.23%** | `MACRO_BEAR` | `64%` | `+43.2 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,508.07 | 🟡 **HOLD LONG** | **+2.82%** | `MACRO_BEAR` | `77%` | `+1.0 bps` | Posição LONG ativa há 54.7h (PnL: -1.50% · Stop ATR: $1,491.69 · MACRO_BEAR) |
| **SOLUSDT** | $59.16 | 🟡 **HOLD LONG** | **+1.86%** | `MACRO_BEAR` | `69%` | `+12.8 bps` | Posição LONG ativa há 41.7h (PnL: -1.47% · Stop ATR: $57.84 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 04:30:47 UTC` | Patrimônio: **$985.80 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,600.01 | ⚪ **CASH** | **+0.22%** | `MACRO_BEAR` | `64%` | `+43.2 bps` | Tendência neutra (+0.22% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,508.25 | 🟡 **HOLD LONG** | **+2.82%** | `MACRO_BEAR` | `77%` | `+1.0 bps` | Posição LONG ativa há 54.5h (PnL: -1.49% · Stop ATR: $1,491.69 · MACRO_BEAR) |
| **SOLUSDT** | $59.15 | 🟡 **HOLD LONG** | **+1.86%** | `MACRO_BEAR` | `69%` | `+12.8 bps` | Posição LONG ativa há 41.5h (PnL: -1.48% · Stop ATR: $57.84 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 04:16:06 UTC` | Patrimônio: **$985.48 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,497.40 | ⚪ **CASH** | **+0.22%** | `MACRO_BEAR` | `64%` | `+43.2 bps` | Tendência neutra (+0.22% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,505.10 | 🟡 **HOLD LONG** | **+2.82%** | `MACRO_BEAR` | `77%` | `+1.0 bps` | Posição LONG ativa há 54.3h (PnL: -1.70% · Stop ATR: $1,491.88 · MACRO_BEAR) |
| **SOLUSDT** | $59.02 | 🟡 **HOLD LONG** | **+1.86%** | `MACRO_BEAR` | `69%` | `+12.8 bps` | Posição LONG ativa há 41.3h (PnL: -1.70% · Stop ATR: $57.85 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 04:00:56 UTC` | Patrimônio: **$985.62 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,659.38 | ⚪ **CASH** | **+0.23%** | `MACRO_BEAR` | `64%` | `+43.2 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,506.64 | 🟡 **HOLD LONG** | **+2.82%** | `MACRO_BEAR` | `77%` | `+1.0 bps` | Posição LONG ativa há 54.0h (PnL: -1.60% · Stop ATR: $1,492.05 · MACRO_BEAR) |
| **SOLUSDT** | $59.07 | 🟡 **HOLD LONG** | **+1.86%** | `MACRO_BEAR` | `69%` | `+12.8 bps` | Posição LONG ativa há 41.0h (PnL: -1.62% · Stop ATR: $57.85 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 03:45:58 UTC` | Patrimônio: **$985.33 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,566.76 | ⚪ **CASH** | **+0.27%** | `MACRO_BEAR` | `64%` | `+44.3 bps` | Tendência neutra (+0.27% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,504.10 | 🟡 **HOLD LONG** | **+2.90%** | `MACRO_BEAR` | `77%` | `+5.0 bps` | Posição LONG ativa há 53.8h (PnL: -1.76% · Stop ATR: $1,491.62 · MACRO_BEAR) |
| **SOLUSDT** | $58.94 | 🟡 **HOLD LONG** | **+1.89%** | `MACRO_BEAR` | `69%` | `+3.1 bps` | Posição LONG ativa há 40.8h (PnL: -1.83% · Stop ATR: $57.83 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 03:30:59 UTC` | Patrimônio: **$985.62 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,680.39 | ⚪ **CASH** | **+0.28%** | `MACRO_BEAR` | `64%` | `+44.3 bps` | Tendência neutra (+0.28% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,505.92 | 🟡 **HOLD LONG** | **+2.91%** | `MACRO_BEAR` | `77%` | `+5.0 bps` | Posição LONG ativa há 53.5h (PnL: -1.64% · Stop ATR: $1,491.62 · MACRO_BEAR) |
| **SOLUSDT** | $59.10 | 🟡 **HOLD LONG** | **+1.90%** | `MACRO_BEAR` | `69%` | `+3.1 bps` | Posição LONG ativa há 40.5h (PnL: -1.57% · Stop ATR: $57.83 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 03:15:48 UTC` | Patrimônio: **$985.76 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,768.30 | ⚪ **CASH** | **+0.29%** | `MACRO_BEAR` | `64%` | `+44.3 bps` | Tendência neutra (+0.29% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,507.63 | 🟡 **HOLD LONG** | **+2.91%** | `MACRO_BEAR` | `77%` | `+5.0 bps` | Posição LONG ativa há 53.2h (PnL: -1.53% · Stop ATR: $1,491.85 · MACRO_BEAR) |
| **SOLUSDT** | $59.14 | 🟡 **HOLD LONG** | **+1.90%** | `MACRO_BEAR` | `69%` | `+3.1 bps` | Posição LONG ativa há 40.2h (PnL: -1.50% · Stop ATR: $57.84 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 03:00:48 UTC` | Patrimônio: **$984.78 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,609.62 | ⚪ **CASH** | **+0.28%** | `MACRO_BEAR` | `64%` | `+44.3 bps` | Tendência neutra (+0.28% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,497.11 | 🟡 **HOLD LONG** | **+2.89%** | `MACRO_BEAR` | `76%` | `+5.0 bps` | Posição LONG ativa há 53.0h (PnL: -2.22% · Stop ATR: $1,492.66 · MACRO_BEAR) |
| **SOLUSDT** | $58.77 | 🟡 **HOLD LONG** | **+1.88%** | `MACRO_BEAR` | `69%` | `+3.1 bps` | Posição LONG ativa há 40.0h (PnL: -2.12% · Stop ATR: $57.87 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 02:45:57 UTC` | Patrimônio: **$985.38 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,849.35 | ⚪ **CASH** | **+0.34%** | `MACRO_BEAR` | `64%` | `+48.9 bps` | Tendência neutra (+0.34% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,506.35 | 🟡 **HOLD LONG** | **+3.01%** | `MACRO_BEAR` | `76%` | `+9.3 bps` | Posição LONG ativa há 52.7h (PnL: -1.61% · Stop ATR: $1,492.51 · MACRO_BEAR) |
| **SOLUSDT** | $58.90 | 🟡 **HOLD LONG** | **+1.94%** | `MACRO_BEAR` | `69%` | `+17.5 bps` | Posição LONG ativa há 39.8h (PnL: -1.90% · Stop ATR: $57.85 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 02:30:48 UTC` | Patrimônio: **$985.97 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,992.33 | ⚪ **CASH** | **+0.35%** | `MACRO_BEAR` | `64%` | `+48.9 bps` | Tendência neutra (+0.35% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,512.86 | 🟡 **HOLD LONG** | **+3.03%** | `MACRO_BEAR` | `76%` | `+9.3 bps` | Posição LONG ativa há 52.5h (PnL: -1.19% · Stop ATR: $1,492.91 · MACRO_BEAR) |
| **SOLUSDT** | $59.12 | 🟡 **HOLD LONG** | **+1.95%** | `MACRO_BEAR` | `69%` | `+17.5 bps` | Posição LONG ativa há 39.5h (PnL: -1.53% · Stop ATR: $57.86 · MACRO_BEAR) |
