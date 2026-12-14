# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-14 02:45:51 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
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

---

### 🕒 Ciclo `2026-12-13 23:00:56 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,794.52 | ⚪ **CASH** | **-0.90%** | `MACRO_BEAR` | `66%` | `+19.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,473.74 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `65%` | `+28.8 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.62 | ⚪ **CASH** | **-2.61%** | `MACRO_BEAR` | `64%` | `+31.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 22:45:50 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,812.87 | ⚪ **CASH** | **-0.92%** | `MACRO_BEAR` | `67%` | `+22.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,471.93 | ⚪ **CASH** | **-0.11%** | `MACRO_BEAR` | `65%` | `+38.6 bps` | Tendência neutra (-0.11% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.57 | ⚪ **CASH** | **-2.64%** | `MACRO_BEAR` | `65%` | `+31.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 22:30:41 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,759.02 | ⚪ **CASH** | **-0.92%** | `MACRO_BEAR` | `67%` | `+22.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,470.31 | ⚪ **CASH** | **-0.11%** | `MACRO_BEAR` | `65%` | `+38.6 bps` | Tendência neutra (-0.11% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.46 | ⚪ **CASH** | **-2.65%** | `MACRO_BEAR` | `65%` | `+31.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 22:15:48 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,700.26 | ⚪ **CASH** | **-0.92%** | `MACRO_BEAR` | `67%` | `+22.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,469.26 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `65%` | `+38.6 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.40 | ⚪ **CASH** | **-2.65%** | `MACRO_BEAR` | `65%` | `+31.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 22:00:53 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,947.48 | ⚪ **CASH** | **-0.91%** | `MACRO_BEAR` | `67%` | `+22.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,477.63 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `65%` | `+38.6 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.78 | ⚪ **CASH** | **-2.63%** | `MACRO_BEAR` | `65%` | `+31.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 21:45:43 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,852.01 | ⚪ **CASH** | **-0.93%** | `MACRO_BEAR` | `68%` | `+20.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,476.03 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `65%` | `+43.8 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.73 | ⚪ **CASH** | **-2.66%** | `MACRO_BEAR` | `65%` | `+27.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 21:30:55 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,943.26 | ⚪ **CASH** | **-0.92%** | `MACRO_BEAR` | `68%` | `+20.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,477.87 | ⚪ **CASH** | **-0.11%** | `MACRO_BEAR` | `65%` | `+43.8 bps` | Tendência neutra (-0.11% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.81 | ⚪ **CASH** | **-2.66%** | `MACRO_BEAR` | `65%` | `+27.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 21:15:51 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,974.18 | ⚪ **CASH** | **-0.92%** | `MACRO_BEAR` | `68%` | `+20.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,479.24 | ⚪ **CASH** | **-0.11%** | `MACRO_BEAR` | `65%` | `+43.8 bps` | Tendência neutra (-0.11% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.99 | ⚪ **CASH** | **-2.65%** | `MACRO_BEAR` | `65%` | `+27.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 21:00:51 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,946.61 | ⚪ **CASH** | **-0.92%** | `MACRO_BEAR` | `68%` | `+20.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,478.28 | ⚪ **CASH** | **-0.11%** | `MACRO_BEAR` | `65%` | `+43.8 bps` | Tendência neutra (-0.11% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.94 | ⚪ **CASH** | **-2.65%** | `MACRO_BEAR` | `65%` | `+27.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 20:45:50 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,972.01 | ⚪ **CASH** | **-0.94%** | `MACRO_BEAR` | `68%` | `+33.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,477.93 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `65%` | `+43.9 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.97 | ⚪ **CASH** | **-2.69%** | `MACRO_BEAR` | `66%` | `+28.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 20:30:58 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,988.19 | ⚪ **CASH** | **-0.94%** | `MACRO_BEAR` | `68%` | `+33.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,477.24 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `65%` | `+43.9 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.99 | ⚪ **CASH** | **-2.69%** | `MACRO_BEAR` | `66%` | `+28.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 20:15:53 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,938.00 | ⚪ **CASH** | **-0.94%** | `MACRO_BEAR` | `68%` | `+33.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,475.49 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `65%` | `+43.9 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.78 | ⚪ **CASH** | **-2.70%** | `MACRO_BEAR` | `66%` | `+28.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 20:00:52 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,965.36 | ⚪ **CASH** | **-0.94%** | `MACRO_BEAR` | `68%` | `+33.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,476.79 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `65%` | `+43.9 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.82 | ⚪ **CASH** | **-2.70%** | `MACRO_BEAR` | `66%` | `+28.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 19:45:51 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,976.77 | ⚪ **CASH** | **-0.96%** | `MACRO_BEAR` | `68%` | `+29.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,478.57 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `65%` | `+41.4 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.93 | ⚪ **CASH** | **-2.73%** | `MACRO_BEAR` | `66%` | `+27.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 19:30:43 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,971.57 | ⚪ **CASH** | **-0.96%** | `MACRO_BEAR` | `68%` | `+29.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,476.39 | ⚪ **CASH** | **-0.15%** | `MACRO_BEAR` | `65%` | `+41.4 bps` | Tendência neutra (-0.15% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.85 | ⚪ **CASH** | **-2.73%** | `MACRO_BEAR` | `66%` | `+27.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 19:15:48 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,958.91 | ⚪ **CASH** | **-0.97%** | `MACRO_BEAR` | `68%` | `+29.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,475.55 | ⚪ **CASH** | **-0.15%** | `MACRO_BEAR` | `65%` | `+41.4 bps` | Tendência neutra (-0.15% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.85 | ⚪ **CASH** | **-2.73%** | `MACRO_BEAR` | `66%` | `+27.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 19:00:59 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,995.55 | ⚪ **CASH** | **-0.96%** | `MACRO_BEAR` | `68%` | `+29.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,477.78 | ⚪ **CASH** | **-0.15%** | `MACRO_BEAR` | `65%` | `+41.4 bps` | Tendência neutra (-0.15% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.77 | ⚪ **CASH** | **-2.74%** | `MACRO_BEAR` | `66%` | `+27.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 18:45:45 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,085.36 | ⚪ **CASH** | **-0.98%** | `MACRO_BEAR` | `68%` | `+35.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,480.03 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `66%` | `+41.1 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.82 | ⚪ **CASH** | **-2.77%** | `MACRO_BEAR` | `66%` | `+32.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 18:30:44 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,109.63 | ⚪ **CASH** | **-0.98%** | `MACRO_BEAR` | `68%` | `+35.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,478.47 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `66%` | `+41.1 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.86 | ⚪ **CASH** | **-2.76%** | `MACRO_BEAR` | `66%` | `+32.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 18:15:37 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,976.37 | ⚪ **CASH** | **-0.99%** | `MACRO_BEAR` | `68%` | `+35.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,478.25 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `66%` | `+41.1 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.87 | ⚪ **CASH** | **-2.76%** | `MACRO_BEAR` | `66%` | `+32.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 18:00:48 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,940.46 | ⚪ **CASH** | **-0.99%** | `MACRO_BEAR` | `68%` | `+35.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,477.14 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `66%` | `+41.1 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.82 | ⚪ **CASH** | **-2.77%** | `MACRO_BEAR` | `66%` | `+32.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
