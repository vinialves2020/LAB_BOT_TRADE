# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-20 12:00:59 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-20 12:00:59 UTC` | Patrimônio: **$988.70 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,477.08 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `61%` | `+25.1 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,551.09 | 🟡 **HOLD LONG** | **+3.54%** | `MACRO_BEAR` | `74%` | `-3.9 bps` | Posição LONG ativa há 38.0h (PnL: +1.31% · Stop ATR: $1,488.73 · MACRO_BEAR) |
| **SOLUSDT** | $59.84 | 🟡 **HOLD LONG** | **+2.00%** | `MACRO_BEAR` | `65%` | `+35.2 bps` | Posição LONG ativa há 25.0h (PnL: -0.33% · Stop ATR: $57.12 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 11:45:52 UTC` | Patrimônio: **$988.88 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,537.00 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `61%` | `+30.8 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,552.59 | 🟡 **HOLD LONG** | **+3.55%** | `MACRO_BEAR` | `74%` | `-3.8 bps` | Posição LONG ativa há 37.7h (PnL: +1.41% · Stop ATR: $1,487.84 · MACRO_BEAR) |
| **SOLUSDT** | $59.92 | 🟡 **HOLD LONG** | **+1.99%** | `MACRO_BEAR` | `65%` | `+36.3 bps` | Posição LONG ativa há 24.7h (PnL: -0.20% · Stop ATR: $57.09 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 11:30:48 UTC` | Patrimônio: **$988.63 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,502.56 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `61%` | `+30.8 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,550.16 | 🟡 **HOLD LONG** | **+3.54%** | `MACRO_BEAR` | `74%` | `-3.8 bps` | Posição LONG ativa há 37.5h (PnL: +1.25% · Stop ATR: $1,487.91 · MACRO_BEAR) |
| **SOLUSDT** | $59.82 | 🟡 **HOLD LONG** | **+1.99%** | `MACRO_BEAR` | `65%` | `+36.3 bps` | Posição LONG ativa há 24.5h (PnL: -0.37% · Stop ATR: $57.09 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 11:15:41 UTC` | Patrimônio: **$988.47 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,426.43 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `61%` | `+30.8 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,547.42 | 🟡 **HOLD LONG** | **+3.54%** | `MACRO_BEAR` | `74%` | `-3.8 bps` | Posição LONG ativa há 37.2h (PnL: +1.07% · Stop ATR: $1,488.16 · MACRO_BEAR) |
| **SOLUSDT** | $59.79 | 🟡 **HOLD LONG** | **+1.98%** | `MACRO_BEAR` | `65%` | `+36.3 bps` | Posição LONG ativa há 24.2h (PnL: -0.42% · Stop ATR: $57.11 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 11:01:11 UTC` | Patrimônio: **$988.13 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,363.32 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `61%` | `+30.8 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,546.15 | 🟡 **HOLD LONG** | **+3.53%** | `MACRO_BEAR` | `74%` | `-3.8 bps` | Posição LONG ativa há 37.0h (PnL: +0.98% · Stop ATR: $1,488.39 · MACRO_BEAR) |
| **SOLUSDT** | $59.58 | 🟡 **HOLD LONG** | **+1.97%** | `MACRO_BEAR` | `65%` | `+36.3 bps` | Posição LONG ativa há 24.0h (PnL: -0.77% · Stop ATR: $57.12 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 10:45:54 UTC` | Patrimônio: **$988.66 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,394.37 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `61%` | `+31.2 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,551.37 | 🟡 **HOLD LONG** | **+3.56%** | `MACRO_BEAR` | `74%` | `-11.9 bps` | Posição LONG ativa há 36.7h (PnL: +1.33% · Stop ATR: $1,487.01 · MACRO_BEAR) |
| **SOLUSDT** | $59.80 | 🟡 **HOLD LONG** | **+1.98%** | `MACRO_BEAR` | `65%` | `+40.4 bps` | Posição LONG ativa há 23.7h (PnL: -0.40% · Stop ATR: $57.10 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 10:31:06 UTC` | Patrimônio: **$988.71 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,397.72 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `61%` | `+31.2 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,552.26 | 🟡 **HOLD LONG** | **+3.56%** | `MACRO_BEAR` | `74%` | `-11.9 bps` | Posição LONG ativa há 36.5h (PnL: +1.38% · Stop ATR: $1,487.01 · MACRO_BEAR) |
| **SOLUSDT** | $59.80 | 🟡 **HOLD LONG** | **+1.98%** | `MACRO_BEAR` | `65%` | `+40.4 bps` | Posição LONG ativa há 23.5h (PnL: -0.40% · Stop ATR: $57.10 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 10:16:05 UTC` | Patrimônio: **$988.43 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,390.81 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `61%` | `+31.2 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,549.28 | 🟡 **HOLD LONG** | **+3.55%** | `MACRO_BEAR` | `74%` | `-11.9 bps` | Posição LONG ativa há 36.3h (PnL: +1.19% · Stop ATR: $1,487.27 · MACRO_BEAR) |
| **SOLUSDT** | $59.70 | 🟡 **HOLD LONG** | **+1.98%** | `MACRO_BEAR` | `65%` | `+40.4 bps` | Posição LONG ativa há 23.3h (PnL: -0.57% · Stop ATR: $57.11 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 10:00:47 UTC` | Patrimônio: **$988.37 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,483.77 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `61%` | `+31.2 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,549.96 | 🟡 **HOLD LONG** | **+3.56%** | `MACRO_BEAR` | `74%` | `-11.9 bps` | Posição LONG ativa há 36.0h (PnL: +1.23% · Stop ATR: $1,487.41 · MACRO_BEAR) |
| **SOLUSDT** | $59.63 | 🟡 **HOLD LONG** | **+1.97%** | `MACRO_BEAR` | `65%` | `+40.4 bps` | Posição LONG ativa há 23.0h (PnL: -0.68% · Stop ATR: $57.12 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 09:45:42 UTC` | Patrimônio: **$988.66 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,548.22 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `62%` | `+31.8 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,552.21 | 🟡 **HOLD LONG** | **+3.57%** | `MACRO_BEAR` | `74%` | `-12.7 bps` | Posição LONG ativa há 35.7h (PnL: +1.38% · Stop ATR: $1,485.85 · MACRO_BEAR) |
| **SOLUSDT** | $59.77 | 🟡 **HOLD LONG** | **+1.97%** | `MACRO_BEAR` | `65%` | `+42.2 bps` | Posição LONG ativa há 22.7h (PnL: -0.45% · Stop ATR: $57.04 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 09:30:52 UTC` | Patrimônio: **$988.62 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,521.49 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `62%` | `+31.8 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,552.35 | 🟡 **HOLD LONG** | **+3.57%** | `MACRO_BEAR` | `74%` | `-12.7 bps` | Posição LONG ativa há 35.5h (PnL: +1.39% · Stop ATR: $1,486.04 · MACRO_BEAR) |
| **SOLUSDT** | $59.73 | 🟡 **HOLD LONG** | **+1.97%** | `MACRO_BEAR` | `65%` | `+42.2 bps` | Posição LONG ativa há 22.5h (PnL: -0.52% · Stop ATR: $57.05 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 09:15:57 UTC` | Patrimônio: **$988.07 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,390.64 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `62%` | `+31.8 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,545.74 | 🟡 **HOLD LONG** | **+3.55%** | `MACRO_BEAR` | `74%` | `-12.7 bps` | Posição LONG ativa há 35.2h (PnL: +0.96% · Stop ATR: $1,486.04 · MACRO_BEAR) |
| **SOLUSDT** | $59.55 | 🟡 **HOLD LONG** | **+1.96%** | `MACRO_BEAR` | `65%` | `+42.2 bps` | Posição LONG ativa há 22.3h (PnL: -0.82% · Stop ATR: $57.05 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 09:00:54 UTC` | Patrimônio: **$988.84 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,630.78 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `62%` | `+31.8 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,554.35 | 🟡 **HOLD LONG** | **+3.57%** | `MACRO_BEAR` | `74%` | `-12.7 bps` | Posição LONG ativa há 35.0h (PnL: +1.52% · Stop ATR: $1,486.62 · MACRO_BEAR) |
| **SOLUSDT** | $59.83 | 🟡 **HOLD LONG** | **+1.98%** | `MACRO_BEAR` | `65%` | `+42.2 bps` | Posição LONG ativa há 22.0h (PnL: -0.35% · Stop ATR: $57.07 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 08:45:53 UTC` | Patrimônio: **$988.65 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,571.89 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `62%` | `+38.2 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,552.16 | 🟡 **HOLD LONG** | **+3.57%** | `MACRO_BEAR` | `74%` | `-23.8 bps` | Posição LONG ativa há 34.7h (PnL: +1.38% · Stop ATR: $1,485.64 · MACRO_BEAR) |
| **SOLUSDT** | $59.76 | 🟡 **HOLD LONG** | **+1.96%** | `MACRO_BEAR` | `65%` | `+46.0 bps` | Posição LONG ativa há 21.7h (PnL: -0.47% · Stop ATR: $57.05 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 08:30:59 UTC` | Patrimônio: **$988.62 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,619.29 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `62%` | `+38.2 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,551.21 | 🟡 **HOLD LONG** | **+3.57%** | `MACRO_BEAR` | `74%` | `-23.8 bps` | Posição LONG ativa há 34.5h (PnL: +1.32% · Stop ATR: $1,485.64 · MACRO_BEAR) |
| **SOLUSDT** | $59.77 | 🟡 **HOLD LONG** | **+1.96%** | `MACRO_BEAR` | `65%` | `+46.0 bps` | Posição LONG ativa há 21.5h (PnL: -0.45% · Stop ATR: $57.05 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 08:15:41 UTC` | Patrimônio: **$988.67 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,629.10 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `62%` | `+38.2 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,552.34 | 🟡 **HOLD LONG** | **+3.57%** | `MACRO_BEAR` | `74%` | `-23.8 bps` | Posição LONG ativa há 34.2h (PnL: +1.39% · Stop ATR: $1,485.86 · MACRO_BEAR) |
| **SOLUSDT** | $59.77 | 🟡 **HOLD LONG** | **+1.96%** | `MACRO_BEAR` | `65%` | `+46.0 bps` | Posição LONG ativa há 21.2h (PnL: -0.45% · Stop ATR: $57.06 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 08:00:56 UTC` | Patrimônio: **$988.48 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,535.26 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `62%` | `+38.2 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,550.61 | 🟡 **HOLD LONG** | **+3.56%** | `MACRO_BEAR` | `74%` | `-23.8 bps` | Posição LONG ativa há 34.0h (PnL: +1.28% · Stop ATR: $1,486.06 · MACRO_BEAR) |
| **SOLUSDT** | $59.69 | 🟡 **HOLD LONG** | **+1.96%** | `MACRO_BEAR` | `65%` | `+46.0 bps` | Posição LONG ativa há 21.0h (PnL: -0.58% · Stop ATR: $57.07 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 07:45:52 UTC` | Patrimônio: **$988.54 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,566.73 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `62%` | `+33.9 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,550.35 | 🟡 **HOLD LONG** | **+3.57%** | `MACRO_BEAR` | `74%` | `-8.6 bps` | Posição LONG ativa há 33.7h (PnL: +1.26% · Stop ATR: $1,485.51 · MACRO_BEAR) |
| **SOLUSDT** | $59.74 | 🟡 **HOLD LONG** | **+1.95%** | `MACRO_BEAR` | `65%` | `+51.2 bps` | Posição LONG ativa há 20.7h (PnL: -0.50% · Stop ATR: $57.04 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 07:30:54 UTC` | Patrimônio: **$987.93 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,446.94 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `62%` | `+33.9 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,543.33 | 🟡 **HOLD LONG** | **+3.55%** | `MACRO_BEAR` | `74%` | `-8.6 bps` | Posição LONG ativa há 33.5h (PnL: +0.80% · Stop ATR: $1,485.76 · MACRO_BEAR) |
| **SOLUSDT** | $59.53 | 🟡 **HOLD LONG** | **+1.94%** | `MACRO_BEAR` | `65%` | `+51.2 bps` | Posição LONG ativa há 20.5h (PnL: -0.85% · Stop ATR: $57.05 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 07:15:52 UTC` | Patrimônio: **$987.99 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,473.09 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `62%` | `+33.9 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,544.75 | 🟡 **HOLD LONG** | **+3.55%** | `MACRO_BEAR` | `74%` | `-8.6 bps` | Posição LONG ativa há 33.2h (PnL: +0.89% · Stop ATR: $1,485.76 · MACRO_BEAR) |
| **SOLUSDT** | $59.52 | 🟡 **HOLD LONG** | **+1.93%** | `MACRO_BEAR` | `65%` | `+51.2 bps` | Posição LONG ativa há 20.2h (PnL: -0.87% · Stop ATR: $57.06 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 07:01:04 UTC` | Patrimônio: **$987.79 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,429.54 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `62%` | `+33.9 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,543.91 | 🟡 **HOLD LONG** | **+3.55%** | `MACRO_BEAR` | `74%` | `-8.6 bps` | Posição LONG ativa há 33.0h (PnL: +0.84% · Stop ATR: $1,485.76 · MACRO_BEAR) |
| **SOLUSDT** | $59.40 | 🟡 **HOLD LONG** | **+1.93%** | `MACRO_BEAR` | `65%` | `+51.2 bps` | Posição LONG ativa há 20.0h (PnL: -1.07% · Stop ATR: $57.06 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 06:46:00 UTC` | Patrimônio: **$988.39 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,632.02 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `62%` | `+36.1 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,551.48 | 🟡 **HOLD LONG** | **+3.57%** | `MACRO_BEAR` | `74%` | `+2.2 bps` | Posição LONG ativa há 32.8h (PnL: +1.33% · Stop ATR: $1,485.72 · MACRO_BEAR) |
| **SOLUSDT** | $59.59 | 🟡 **HOLD LONG** | **+1.93%** | `MACRO_BEAR` | `65%` | `+52.7 bps` | Posição LONG ativa há 19.8h (PnL: -0.75% · Stop ATR: $57.03 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 06:31:10 UTC` | Patrimônio: **$988.48 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,684.11 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `62%` | `+36.1 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,554.44 | 🟡 **HOLD LONG** | **+3.58%** | `MACRO_BEAR` | `74%` | `+2.2 bps` | Posição LONG ativa há 32.5h (PnL: +1.53% · Stop ATR: $1,485.72 · MACRO_BEAR) |
| **SOLUSDT** | $59.55 | 🟡 **HOLD LONG** | **+1.93%** | `MACRO_BEAR` | `65%` | `+52.7 bps` | Posição LONG ativa há 19.5h (PnL: -0.82% · Stop ATR: $57.04 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 06:15:50 UTC` | Patrimônio: **$988.22 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,623.25 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `62%` | `+36.1 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,550.57 | 🟡 **HOLD LONG** | **+3.57%** | `MACRO_BEAR` | `74%` | `+2.2 bps` | Posição LONG ativa há 32.2h (PnL: +1.27% · Stop ATR: $1,485.79 · MACRO_BEAR) |
| **SOLUSDT** | $59.49 | 🟡 **HOLD LONG** | **+1.93%** | `MACRO_BEAR` | `65%` | `+52.7 bps` | Posição LONG ativa há 19.2h (PnL: -0.92% · Stop ATR: $57.04 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 06:01:04 UTC` | Patrimônio: **$987.98 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,514.76 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `62%` | `+36.1 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,547.98 | 🟡 **HOLD LONG** | **+3.57%** | `MACRO_BEAR` | `74%` | `+2.2 bps` | Posição LONG ativa há 32.0h (PnL: +1.10% · Stop ATR: $1,486.27 · MACRO_BEAR) |
| **SOLUSDT** | $59.40 | 🟡 **HOLD LONG** | **+1.92%** | `MACRO_BEAR` | `65%` | `+52.7 bps` | Posição LONG ativa há 19.0h (PnL: -1.07% · Stop ATR: $57.05 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 05:45:51 UTC` | Patrimônio: **$987.60 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,413.90 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `62%` | `+33.2 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,543.86 | 🟡 **HOLD LONG** | **+3.57%** | `MACRO_BEAR` | `74%` | `+4.7 bps` | Posição LONG ativa há 31.7h (PnL: +0.84% · Stop ATR: $1,485.82 · MACRO_BEAR) |
| **SOLUSDT** | $59.26 | 🟡 **HOLD LONG** | **+1.92%** | `MACRO_BEAR` | `65%` | `+38.6 bps` | Posição LONG ativa há 18.7h (PnL: -1.30% · Stop ATR: $57.03 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 05:31:06 UTC` | Patrimônio: **$987.17 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,292.90 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `62%` | `+33.2 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,538.85 | 🟡 **HOLD LONG** | **+3.56%** | `MACRO_BEAR` | `74%` | `+4.7 bps` | Posição LONG ativa há 31.5h (PnL: +0.51% · Stop ATR: $1,485.82 · MACRO_BEAR) |
| **SOLUSDT** | $59.11 | 🟡 **HOLD LONG** | **+1.91%** | `MACRO_BEAR` | `65%` | `+38.6 bps` | Posição LONG ativa há 18.5h (PnL: -1.55% · Stop ATR: $57.03 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 05:15:40 UTC` | Patrimônio: **$987.73 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,415.69 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `62%` | `+33.2 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,544.88 | 🟡 **HOLD LONG** | **+3.57%** | `MACRO_BEAR` | `74%` | `+4.7 bps` | Posição LONG ativa há 31.2h (PnL: +0.90% · Stop ATR: $1,486.07 · MACRO_BEAR) |
| **SOLUSDT** | $59.32 | 🟡 **HOLD LONG** | **+1.92%** | `MACRO_BEAR` | `65%` | `+38.6 bps` | Posição LONG ativa há 18.2h (PnL: -1.20% · Stop ATR: $57.05 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 05:01:02 UTC` | Patrimônio: **$987.66 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,403.03 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `62%` | `+33.2 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,544.56 | 🟡 **HOLD LONG** | **+3.57%** | `MACRO_BEAR` | `74%` | `+4.7 bps` | Posição LONG ativa há 31.0h (PnL: +0.88% · Stop ATR: $1,486.24 · MACRO_BEAR) |
| **SOLUSDT** | $59.28 | 🟡 **HOLD LONG** | **+1.92%** | `MACRO_BEAR` | `65%` | `+38.6 bps` | Posição LONG ativa há 18.0h (PnL: -1.27% · Stop ATR: $57.06 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 04:45:46 UTC` | Patrimônio: **$987.94 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,418.60 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `63%` | `+30.8 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,547.81 | 🟡 **HOLD LONG** | **+3.58%** | `MACRO_BEAR` | `75%` | `+7.3 bps` | Posição LONG ativa há 30.7h (PnL: +1.09% · Stop ATR: $1,485.67 · MACRO_BEAR) |
| **SOLUSDT** | $59.38 | 🟡 **HOLD LONG** | **+1.93%** | `MACRO_BEAR` | `65%` | `+42.7 bps` | Posição LONG ativa há 17.7h (PnL: -1.10% · Stop ATR: $57.04 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 04:30:56 UTC` | Patrimônio: **$987.80 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,430.43 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `63%` | `+30.8 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,546.35 | 🟡 **HOLD LONG** | **+3.58%** | `MACRO_BEAR` | `75%` | `+7.3 bps` | Posição LONG ativa há 30.5h (PnL: +1.00% · Stop ATR: $1,485.67 · MACRO_BEAR) |
| **SOLUSDT** | $59.32 | 🟡 **HOLD LONG** | **+1.93%** | `MACRO_BEAR` | `65%` | `+42.7 bps` | Posição LONG ativa há 17.5h (PnL: -1.20% · Stop ATR: $57.04 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 04:15:51 UTC` | Patrimônio: **$987.81 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,432.34 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `63%` | `+30.8 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,546.14 | 🟡 **HOLD LONG** | **+3.58%** | `MACRO_BEAR` | `75%` | `+7.3 bps` | Posição LONG ativa há 30.2h (PnL: +0.98% · Stop ATR: $1,485.94 · MACRO_BEAR) |
| **SOLUSDT** | $59.34 | 🟡 **HOLD LONG** | **+1.93%** | `MACRO_BEAR` | `65%` | `+42.7 bps` | Posição LONG ativa há 17.2h (PnL: -1.17% · Stop ATR: $57.05 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 04:00:58 UTC` | Patrimônio: **$987.98 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,476.04 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `63%` | `+30.8 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,547.20 | 🟡 **HOLD LONG** | **+3.58%** | `MACRO_BEAR` | `75%` | `+7.3 bps` | Posição LONG ativa há 30.0h (PnL: +1.05% · Stop ATR: $1,486.15 · MACRO_BEAR) |
| **SOLUSDT** | $59.43 | 🟡 **HOLD LONG** | **+1.93%** | `MACRO_BEAR` | `65%` | `+42.7 bps` | Posição LONG ativa há 17.0h (PnL: -1.02% · Stop ATR: $57.05 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 03:45:52 UTC` | Patrimônio: **$987.72 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,380.95 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `63%` | `+32.8 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,544.72 | 🟡 **HOLD LONG** | **+3.58%** | `MACRO_BEAR` | `75%` | `+6.9 bps` | Posição LONG ativa há 29.7h (PnL: +0.89% · Stop ATR: $1,485.52 · MACRO_BEAR) |
| **SOLUSDT** | $59.32 | 🟡 **HOLD LONG** | **+1.92%** | `MACRO_BEAR` | `65%` | `+49.8 bps` | Posição LONG ativa há 16.7h (PnL: -1.20% · Stop ATR: $57.03 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 03:30:55 UTC` | Patrimônio: **$987.71 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,481.33 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `63%` | `+32.8 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,545.92 | 🟡 **HOLD LONG** | **+3.58%** | `MACRO_BEAR` | `75%` | `+6.9 bps` | Posição LONG ativa há 29.5h (PnL: +0.97% · Stop ATR: $1,485.52 · MACRO_BEAR) |
| **SOLUSDT** | $59.27 | 🟡 **HOLD LONG** | **+1.92%** | `MACRO_BEAR` | `65%` | `+49.8 bps` | Posição LONG ativa há 16.5h (PnL: -1.28% · Stop ATR: $57.03 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 03:15:45 UTC` | Patrimônio: **$987.23 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,345.35 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `63%` | `+32.8 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,540.84 | 🟡 **HOLD LONG** | **+3.57%** | `MACRO_BEAR` | `75%` | `+6.9 bps` | Posição LONG ativa há 29.2h (PnL: +0.64% · Stop ATR: $1,485.52 · MACRO_BEAR) |
| **SOLUSDT** | $59.09 | 🟡 **HOLD LONG** | **+1.91%** | `MACRO_BEAR` | `66%` | `+49.8 bps` | Posição LONG ativa há 16.2h (PnL: -1.58% · Stop ATR: $57.03 · MACRO_BEAR) |
