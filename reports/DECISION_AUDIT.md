# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-20 16:30:54 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-20 16:30:54 UTC` | Patrimônio: **$988.13 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,485.44 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `64%` | `+50.4 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,537.62 | 🟡 **HOLD LONG** | **+3.42%** | `MACRO_BEAR` | `76%` | `+2.1 bps` | Posição LONG ativa há 42.5h (PnL: +0.43% · Stop ATR: $1,490.40 · MACRO_BEAR) |
| **SOLUSDT** | $59.88 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `68%` | `+47.5 bps` | Posição LONG ativa há 29.5h (PnL: -0.27% · Stop ATR: $57.86 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 16:15:47 UTC` | Patrimônio: **$988.17 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,514.91 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `64%` | `+50.4 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,537.86 | 🟡 **HOLD LONG** | **+3.42%** | `MACRO_BEAR` | `76%` | `+2.1 bps` | Posição LONG ativa há 42.2h (PnL: +0.44% · Stop ATR: $1,490.61 · MACRO_BEAR) |
| **SOLUSDT** | $59.90 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `68%` | `+47.5 bps` | Posição LONG ativa há 29.2h (PnL: -0.23% · Stop ATR: $57.86 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 16:01:01 UTC` | Patrimônio: **$987.97 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,353.14 | ⚪ **CASH** | **+0.44%** | `MACRO_BEAR` | `64%` | `+50.4 bps` | Tendência neutra (+0.44% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,532.28 | 🟡 **HOLD LONG** | **+3.41%** | `MACRO_BEAR` | `76%` | `+2.1 bps` | Posição LONG ativa há 42.0h (PnL: +0.08% · Stop ATR: $1,491.04 · MACRO_BEAR) |
| **SOLUSDT** | $59.95 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `68%` | `+47.5 bps` | Posição LONG ativa há 29.0h (PnL: -0.15% · Stop ATR: $57.87 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 15:45:48 UTC` | Patrimônio: **$987.75 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,360.04 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `64%` | `+44.4 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,531.23 | 🟡 **HOLD LONG** | **+3.45%** | `MACRO_BEAR` | `76%` | `+3.5 bps` | Posição LONG ativa há 41.7h (PnL: +0.01% · Stop ATR: $1,489.70 · MACRO_BEAR) |
| **SOLUSDT** | $59.82 | 🟡 **HOLD LONG** | **+2.11%** | `MACRO_BEAR` | `68%` | `+34.2 bps` | Posição LONG ativa há 28.7h (PnL: -0.37% · Stop ATR: $57.82 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 15:30:58 UTC` | Patrimônio: **$988.04 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,373.53 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `64%` | `+44.4 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,532.03 | 🟡 **HOLD LONG** | **+3.45%** | `MACRO_BEAR` | `76%` | `+3.5 bps` | Posição LONG ativa há 41.5h (PnL: +0.06% · Stop ATR: $1,489.82 · MACRO_BEAR) |
| **SOLUSDT** | $60.01 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `68%` | `+34.2 bps` | Posição LONG ativa há 28.5h (PnL: -0.05% · Stop ATR: $57.83 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 15:15:42 UTC` | Patrimônio: **$988.01 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,282.14 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `64%` | `+44.4 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,528.26 | 🟡 **HOLD LONG** | **+3.45%** | `MACRO_BEAR` | `76%` | `+3.5 bps` | Posição LONG ativa há 41.2h (PnL: -0.18% · Stop ATR: $1,490.10 · MACRO_BEAR) |
| **SOLUSDT** | $60.12 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `68%` | `+34.2 bps` | Posição LONG ativa há 28.2h (PnL: +0.13% · Stop ATR: $57.83 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 15:00:49 UTC` | Patrimônio: **$987.70 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,183.06 | ⚪ **CASH** | **+0.44%** | `MACRO_BEAR` | `64%` | `+44.4 bps` | Tendência neutra (+0.44% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,525.16 | 🟡 **HOLD LONG** | **+3.44%** | `MACRO_BEAR` | `76%` | `+3.5 bps` | Posição LONG ativa há 41.0h (PnL: -0.39% · Stop ATR: $1,490.55 · MACRO_BEAR) |
| **SOLUSDT** | $59.99 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `68%` | `+34.2 bps` | Posição LONG ativa há 28.0h (PnL: -0.08% · Stop ATR: $57.85 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 14:45:45 UTC` | Patrimônio: **$988.18 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,319.05 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `63%` | `+15.7 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,531.67 | 🟡 **HOLD LONG** | **+3.51%** | `MACRO_BEAR` | `75%` | `+9.2 bps` | Posição LONG ativa há 40.7h (PnL: +0.04% · Stop ATR: $1,487.61 · MACRO_BEAR) |
| **SOLUSDT** | $60.13 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `68%` | `+43.4 bps` | Posição LONG ativa há 27.7h (PnL: +0.15% · Stop ATR: $57.77 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 14:30:56 UTC` | Patrimônio: **$987.99 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,320.95 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `63%` | `+15.7 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,529.46 | 🟡 **HOLD LONG** | **+3.51%** | `MACRO_BEAR` | `76%` | `+9.2 bps` | Posição LONG ativa há 40.5h (PnL: -0.11% · Stop ATR: $1,487.61 · MACRO_BEAR) |
| **SOLUSDT** | $60.06 | 🟡 **HOLD LONG** | **+2.11%** | `MACRO_BEAR` | `68%` | `+43.4 bps` | Posição LONG ativa há 27.5h (PnL: +0.03% · Stop ATR: $57.77 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 14:15:51 UTC` | Patrimônio: **$989.17 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,582.20 | ⚪ **CASH** | **+0.49%** | `MACRO_BEAR` | `63%` | `+15.7 bps` | Tendência neutra (+0.49% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,542.29 | 🟡 **HOLD LONG** | **+3.53%** | `MACRO_BEAR` | `75%` | `+9.2 bps` | Posição LONG ativa há 40.2h (PnL: +0.73% · Stop ATR: $1,487.61 · MACRO_BEAR) |
| **SOLUSDT** | $60.50 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `67%` | `+43.4 bps` | Posição LONG ativa há 27.2h (PnL: +0.77% · Stop ATR: $57.77 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 14:00:47 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,334.64 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `63%` | `+15.7 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,531.17 | 🟡 **HOLD LONG** | **+3.51%** | `MACRO_BEAR` | `75%` | `+9.2 bps` | Posição LONG ativa há 40.0h (PnL: +0.01% · Stop ATR: $1,487.61 · MACRO_BEAR) |
| **SOLUSDT** | $60.13 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `68%` | `+43.4 bps` | Posição LONG ativa há 27.0h (PnL: +0.15% · Stop ATR: $57.77 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 13:45:48 UTC` | Patrimônio: **$991.13 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,181.74 | ⚪ **CASH** | **+0.50%** | `MACRO_BEAR` | `62%` | `+25.7 bps` | Tendência neutra (+0.50% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,566.95 | 🟡 **HOLD LONG** | **+3.57%** | `MACRO_BEAR` | `74%` | `+1.8 bps` | Posição LONG ativa há 39.7h (PnL: +2.34% · Stop ATR: $1,487.01 · MACRO_BEAR) |
| **SOLUSDT** | $61.12 | 🟡 **HOLD LONG** | **+2.09%** | `MACRO_BEAR` | `66%` | `+40.8 bps` | Posição LONG ativa há 26.7h (PnL: +1.80% · Stop ATR: $57.80 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 13:30:49 UTC` | Patrimônio: **$991.69 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,327.07 | ⚪ **CASH** | **+0.51%** | `MACRO_BEAR` | `63%` | `+25.7 bps` | Tendência neutra (+0.51% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,573.39 | 🟡 **HOLD LONG** | **+3.58%** | `MACRO_BEAR` | `74%` | `+1.8 bps` | Posição LONG ativa há 39.5h (PnL: +2.76% · Stop ATR: $1,487.01 · MACRO_BEAR) |
| **SOLUSDT** | $61.31 | 🟡 **HOLD LONG** | **+2.10%** | `MACRO_BEAR` | `67%` | `+40.8 bps` | Posição LONG ativa há 26.5h (PnL: +2.12% · Stop ATR: $57.81 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 13:17:36 UTC` | Patrimônio: **$990.91 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,115.84 | ⚪ **CASH** | **+0.49%** | `MACRO_BEAR` | `62%` | `+25.7 bps` | Tendência neutra (+0.49% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,565.76 | 🟡 **HOLD LONG** | **+3.57%** | `MACRO_BEAR` | `74%` | `+1.8 bps` | Posição LONG ativa há 39.3h (PnL: +2.27% · Stop ATR: $1,487.01 · MACRO_BEAR) |
| **SOLUSDT** | $60.99 | 🟡 **HOLD LONG** | **+2.08%** | `MACRO_BEAR` | `66%` | `+40.8 bps` | Posição LONG ativa há 26.3h (PnL: +1.58% · Stop ATR: $57.49 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 13:00:54 UTC` | Patrimônio: **$989.23 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,524.74 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `61%` | `+25.7 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,555.28 | 🟡 **HOLD LONG** | **+3.55%** | `MACRO_BEAR` | `74%` | `+1.8 bps` | Posição LONG ativa há 39.0h (PnL: +1.58% · Stop ATR: $1,489.24 · MACRO_BEAR) |
| **SOLUSDT** | $60.09 | 🟡 **HOLD LONG** | **+2.04%** | `MACRO_BEAR` | `65%` | `+40.8 bps` | Posição LONG ativa há 26.0h (PnL: +0.08% · Stop ATR: $57.12 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 12:45:47 UTC` | Patrimônio: **$989.08 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,507.49 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `61%` | `+25.1 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,554.56 | 🟡 **HOLD LONG** | **+3.55%** | `MACRO_BEAR` | `74%` | `-3.9 bps` | Posição LONG ativa há 38.7h (PnL: +1.53% · Stop ATR: $1,488.28 · MACRO_BEAR) |
| **SOLUSDT** | $60.00 | 🟡 **HOLD LONG** | **+2.01%** | `MACRO_BEAR` | `65%` | `+35.2 bps` | Posição LONG ativa há 25.7h (PnL: -0.07% · Stop ATR: $57.10 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 12:30:45 UTC` | Patrimônio: **$989.04 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,560.82 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `61%` | `+25.1 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,554.36 | 🟡 **HOLD LONG** | **+3.55%** | `MACRO_BEAR` | `74%` | `-3.9 bps` | Posição LONG ativa há 38.5h (PnL: +1.52% · Stop ATR: $1,488.34 · MACRO_BEAR) |
| **SOLUSDT** | $59.98 | 🟡 **HOLD LONG** | **+2.01%** | `MACRO_BEAR` | `65%` | `+35.2 bps` | Posição LONG ativa há 25.5h (PnL: -0.10% · Stop ATR: $57.10 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 12:16:01 UTC` | Patrimônio: **$988.69 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,450.83 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `61%` | `+25.1 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,551.00 | 🟡 **HOLD LONG** | **+3.54%** | `MACRO_BEAR` | `74%` | `-3.9 bps` | Posição LONG ativa há 38.3h (PnL: +1.30% · Stop ATR: $1,488.48 · MACRO_BEAR) |
| **SOLUSDT** | $59.83 | 🟡 **HOLD LONG** | **+2.00%** | `MACRO_BEAR` | `65%` | `+35.2 bps` | Posição LONG ativa há 25.3h (PnL: -0.35% · Stop ATR: $57.10 · MACRO_BEAR) |

---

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
