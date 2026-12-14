# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-14 08:00:56 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-14 08:00:56 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,337.98 | ⚪ **CASH** | **-0.99%** | `MACRO_BEAR` | `65%` | `+50.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,486.06 | ⚪ **CASH** | **+0.01%** | `MACRO_BEAR` | `64%` | `+27.7 bps` | Tendência neutra (+0.01% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.84 | ⚪ **CASH** | **-2.38%** | `MACRO_BEAR` | `63%` | `+61.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 07:45:39 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,353.30 | ⚪ **CASH** | **-0.98%** | `MACRO_BEAR` | `66%` | `+55.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,482.77 | ⚪ **CASH** | **-0.02%** | `MACRO_BEAR` | `65%` | `+26.7 bps` | Tendência neutra (-0.02% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.78 | ⚪ **CASH** | **-2.41%** | `MACRO_BEAR` | `64%` | `+33.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 07:30:54 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,294.17 | ⚪ **CASH** | **-0.99%** | `MACRO_BEAR` | `66%` | `+55.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,479.15 | ⚪ **CASH** | **-0.03%** | `MACRO_BEAR` | `65%` | `+26.7 bps` | Tendência neutra (-0.03% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.73 | ⚪ **CASH** | **-2.41%** | `MACRO_BEAR` | `64%` | `+33.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 07:15:48 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,528.83 | ⚪ **CASH** | **-0.97%** | `MACRO_BEAR` | `66%` | `+55.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,486.69 | ⚪ **CASH** | **-0.01%** | `MACRO_BEAR` | `65%` | `+26.7 bps` | Tendência neutra (-0.01% dentro do buffer ±0.80%) |
| **SOLUSDT** | $58.09 | ⚪ **CASH** | **-2.40%** | `MACRO_BEAR` | `64%` | `+33.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 07:00:59 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,413.15 | ⚪ **CASH** | **-0.98%** | `MACRO_BEAR` | `66%` | `+55.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,481.98 | ⚪ **CASH** | **-0.02%** | `MACRO_BEAR` | `65%` | `+26.7 bps` | Tendência neutra (-0.02% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.81 | ⚪ **CASH** | **-2.41%** | `MACRO_BEAR` | `64%` | `+33.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 06:45:41 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,531.27 | ⚪ **CASH** | **-0.97%** | `MACRO_BEAR` | `66%` | `+56.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,485.12 | ⚪ **CASH** | **-0.04%** | `MACRO_BEAR` | `65%` | `+31.0 bps` | Tendência neutra (-0.04% dentro do buffer ±0.80%) |
| **SOLUSDT** | $58.10 | ⚪ **CASH** | **-2.43%** | `MACRO_BEAR` | `64%` | `+32.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 06:30:50 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,511.11 | ⚪ **CASH** | **-0.97%** | `MACRO_BEAR` | `66%` | `+56.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,484.69 | ⚪ **CASH** | **-0.04%** | `MACRO_BEAR` | `65%` | `+31.0 bps` | Tendência neutra (-0.04% dentro do buffer ±0.80%) |
| **SOLUSDT** | $58.10 | ⚪ **CASH** | **-2.43%** | `MACRO_BEAR` | `64%` | `+32.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 06:15:36 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,619.43 | ⚪ **CASH** | **-0.96%** | `MACRO_BEAR` | `66%` | `+56.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,487.11 | ⚪ **CASH** | **-0.04%** | `MACRO_BEAR` | `65%` | `+31.0 bps` | Tendência neutra (-0.04% dentro do buffer ±0.80%) |
| **SOLUSDT** | $58.24 | ⚪ **CASH** | **-2.42%** | `MACRO_BEAR` | `64%` | `+32.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 06:00:54 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,534.16 | ⚪ **CASH** | **-0.97%** | `MACRO_BEAR` | `66%` | `+56.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,481.05 | ⚪ **CASH** | **-0.05%** | `MACRO_BEAR` | `65%` | `+31.0 bps` | Tendência neutra (-0.05% dentro do buffer ±0.80%) |
| **SOLUSDT** | $58.09 | ⚪ **CASH** | **-2.43%** | `MACRO_BEAR` | `64%` | `+32.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 05:45:48 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,362.01 | ⚪ **CASH** | **-0.97%** | `MACRO_BEAR` | `66%` | `+50.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,475.02 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `65%` | `+32.5 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.77 | ⚪ **CASH** | **-2.48%** | `MACRO_BEAR` | `64%` | `+21.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 05:30:53 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,321.36 | ⚪ **CASH** | **-0.98%** | `MACRO_BEAR` | `66%` | `+50.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,474.79 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `65%` | `+32.5 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.88 | ⚪ **CASH** | **-2.48%** | `MACRO_BEAR` | `64%` | `+21.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 05:15:53 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,371.22 | ⚪ **CASH** | **-0.97%** | `MACRO_BEAR` | `66%` | `+50.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,476.05 | ⚪ **CASH** | **-0.07%** | `MACRO_BEAR` | `65%` | `+32.5 bps` | Tendência neutra (-0.07% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.97 | ⚪ **CASH** | **-2.48%** | `MACRO_BEAR` | `64%` | `+21.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 05:01:05 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,318.76 | ⚪ **CASH** | **-0.98%** | `MACRO_BEAR` | `66%` | `+50.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,473.74 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `65%` | `+32.5 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.91 | ⚪ **CASH** | **-2.48%** | `MACRO_BEAR` | `64%` | `+21.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 04:45:45 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,214.04 | ⚪ **CASH** | **-0.97%** | `MACRO_BEAR` | `66%` | `+46.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,469.75 | ⚪ **CASH** | **-0.09%** | `MACRO_BEAR` | `65%` | `+29.1 bps` | Tendência neutra (-0.09% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.86 | ⚪ **CASH** | **-2.52%** | `MACRO_BEAR` | `64%` | `+14.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 04:30:53 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,261.75 | ⚪ **CASH** | **-0.97%** | `MACRO_BEAR` | `66%` | `+46.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,471.15 | ⚪ **CASH** | **-0.09%** | `MACRO_BEAR` | `65%` | `+29.1 bps` | Tendência neutra (-0.09% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.91 | ⚪ **CASH** | **-2.52%** | `MACRO_BEAR` | `64%` | `+14.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 04:15:41 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,267.81 | ⚪ **CASH** | **-0.96%** | `MACRO_BEAR` | `66%` | `+46.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,470.46 | ⚪ **CASH** | **-0.09%** | `MACRO_BEAR` | `65%` | `+29.1 bps` | Tendência neutra (-0.09% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.70 | ⚪ **CASH** | **-2.53%** | `MACRO_BEAR` | `64%` | `+14.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 04:00:58 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,383.73 | ⚪ **CASH** | **-0.96%** | `MACRO_BEAR` | `66%` | `+46.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,472.88 | ⚪ **CASH** | **-0.09%** | `MACRO_BEAR` | `65%` | `+29.1 bps` | Tendência neutra (-0.09% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.74 | ⚪ **CASH** | **-2.52%** | `MACRO_BEAR` | `64%` | `+14.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 03:45:54 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,469.86 | ⚪ **CASH** | **-0.94%** | `MACRO_BEAR` | `66%` | `+38.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,472.81 | ⚪ **CASH** | **-0.09%** | `MACRO_BEAR` | `65%` | `+22.4 bps` | Tendência neutra (-0.09% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.65 | ⚪ **CASH** | **-2.56%** | `MACRO_BEAR` | `65%` | `+9.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 03:31:04 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,366.81 | ⚪ **CASH** | **-0.95%** | `MACRO_BEAR` | `66%` | `+38.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,471.23 | ⚪ **CASH** | **-0.09%** | `MACRO_BEAR` | `65%` | `+22.4 bps` | Tendência neutra (-0.09% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.50 | ⚪ **CASH** | **-2.56%** | `MACRO_BEAR` | `65%` | `+9.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 03:15:39 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,558.88 | ⚪ **CASH** | **-0.93%** | `MACRO_BEAR` | `66%` | `+38.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,476.93 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `65%` | `+22.4 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.70 | ⚪ **CASH** | **-2.55%** | `MACRO_BEAR` | `65%` | `+9.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 03:00:53 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,676.86 | ⚪ **CASH** | **-0.93%** | `MACRO_BEAR` | `66%` | `+38.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,481.18 | ⚪ **CASH** | **-0.07%** | `MACRO_BEAR` | `65%` | `+22.4 bps` | Tendência neutra (-0.07% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.73 | ⚪ **CASH** | **-2.55%** | `MACRO_BEAR` | `65%` | `+9.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 02:45:51 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,803.79 | ⚪ **CASH** | **-0.93%** | `MACRO_BEAR` | `66%` | `+46.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,483.56 | ⚪ **CASH** | **-0.09%** | `MACRO_BEAR` | `65%` | `+45.2 bps` | Tendência neutra (-0.09% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.82 | ⚪ **CASH** | **-2.58%** | `MACRO_BEAR` | `65%` | `+32.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 02:30:52 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,708.64 | ⚪ **CASH** | **-0.93%** | `MACRO_BEAR` | `66%` | `+46.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,477.20 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `65%` | `+45.2 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.72 | ⚪ **CASH** | **-2.58%** | `MACRO_BEAR` | `65%` | `+32.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 02:15:51 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,422.00 | ⚪ **CASH** | **-0.95%** | `MACRO_BEAR` | `66%` | `+46.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,467.96 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `64%` | `+45.2 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.27 | ⚪ **CASH** | **-2.61%** | `MACRO_BEAR` | `64%` | `+32.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 02:00:58 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,197.86 | ⚪ **CASH** | **-0.96%** | `MACRO_BEAR` | `65%` | `+46.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,459.88 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `64%` | `+45.2 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.02 | ⚪ **CASH** | **-2.62%** | `MACRO_BEAR` | `64%` | `+32.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 01:45:39 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,542.19 | ⚪ **CASH** | **-0.92%** | `MACRO_BEAR` | `66%` | `+27.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,470.12 | ⚪ **CASH** | **-0.09%** | `MACRO_BEAR` | `65%` | `+43.3 bps` | Tendência neutra (-0.09% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.44 | ⚪ **CASH** | **-2.59%** | `MACRO_BEAR` | `64%` | `+22.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 01:30:51 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,614.71 | ⚪ **CASH** | **-0.91%** | `MACRO_BEAR` | `66%` | `+27.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,472.87 | ⚪ **CASH** | **-0.09%** | `MACRO_BEAR` | `65%` | `+43.3 bps` | Tendência neutra (-0.09% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.52 | ⚪ **CASH** | **-2.59%** | `MACRO_BEAR` | `64%` | `+22.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 01:15:38 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,488.45 | ⚪ **CASH** | **-0.92%** | `MACRO_BEAR` | `66%` | `+27.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,468.19 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `65%` | `+43.3 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.32 | ⚪ **CASH** | **-2.60%** | `MACRO_BEAR` | `64%` | `+22.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 01:01:03 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,751.11 | ⚪ **CASH** | **-0.90%** | `MACRO_BEAR` | `66%` | `+27.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,476.51 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `65%` | `+43.3 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.61 | ⚪ **CASH** | **-2.58%** | `MACRO_BEAR` | `64%` | `+22.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 00:45:49 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,752.01 | ⚪ **CASH** | **-0.91%** | `MACRO_BEAR` | `66%` | `+22.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,477.20 | ⚪ **CASH** | **-0.09%** | `MACRO_BEAR` | `65%` | `+29.7 bps` | Tendência neutra (-0.09% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.62 | ⚪ **CASH** | **-2.60%** | `MACRO_BEAR` | `64%` | `+35.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 00:30:51 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,897.06 | ⚪ **CASH** | **-0.90%** | `MACRO_BEAR` | `66%` | `+22.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,480.50 | ⚪ **CASH** | **-0.09%** | `MACRO_BEAR` | `65%` | `+29.7 bps` | Tendência neutra (-0.09% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.87 | ⚪ **CASH** | **-2.59%** | `MACRO_BEAR` | `64%` | `+35.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 00:15:42 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,770.73 | ⚪ **CASH** | **-0.91%** | `MACRO_BEAR` | `66%` | `+22.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,474.34 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `65%` | `+29.7 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.58 | ⚪ **CASH** | **-2.60%** | `MACRO_BEAR` | `64%` | `+35.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 00:01:00 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,591.62 | ⚪ **CASH** | **-0.92%** | `MACRO_BEAR` | `66%` | `+22.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,469.46 | ⚪ **CASH** | **-0.11%** | `MACRO_BEAR` | `65%` | `+29.7 bps` | Tendência neutra (-0.11% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.42 | ⚪ **CASH** | **-2.61%** | `MACRO_BEAR` | `64%` | `+35.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 23:45:50 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,694.08 | ⚪ **CASH** | **-0.91%** | `MACRO_BEAR` | `66%` | `+19.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,471.10 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `65%` | `+28.8 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.43 | ⚪ **CASH** | **-2.62%** | `MACRO_BEAR` | `64%` | `+31.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 23:30:51 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,731.29 | ⚪ **CASH** | **-0.91%** | `MACRO_BEAR` | `66%` | `+19.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,471.93 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `65%` | `+28.8 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.51 | ⚪ **CASH** | **-2.62%** | `MACRO_BEAR` | `64%` | `+31.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 23:15:43 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,768.48 | ⚪ **CASH** | **-0.91%** | `MACRO_BEAR` | `66%` | `+19.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,474.94 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `65%` | `+28.8 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.60 | ⚪ **CASH** | **-2.62%** | `MACRO_BEAR` | `64%` | `+31.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
