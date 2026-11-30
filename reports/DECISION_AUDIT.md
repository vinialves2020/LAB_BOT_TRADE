# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-11-30 01:00:51 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-11-30 01:00:51 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,113.66 | ⚪ **CASH** | **-0.97%** | `MACRO_BEAR` | `61%` | `+42.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,659.99 | ⚪ **CASH** | **-1.59%** | `MACRO_BEAR` | `68%` | `+3.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.39 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `75%` | `+11.5 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 00:45:44 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,084.20 | ⚪ **CASH** | **-1.01%** | `MACRO_BEAR` | `61%` | `+41.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,660.26 | ⚪ **CASH** | **-1.62%** | `MACRO_BEAR` | `68%` | `+11.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.47 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `75%` | `+21.7 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 00:30:44 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,998.57 | ⚪ **CASH** | **-1.01%** | `MACRO_BEAR` | `61%` | `+41.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,655.93 | ⚪ **CASH** | **-1.63%** | `MACRO_BEAR` | `68%` | `+11.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.27 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `75%` | `+21.7 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 00:15:50 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,064.57 | ⚪ **CASH** | **-1.01%** | `MACRO_BEAR` | `61%` | `+41.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,659.12 | ⚪ **CASH** | **-1.62%** | `MACRO_BEAR` | `68%` | `+11.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.51 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `75%` | `+21.7 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 00:00:58 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,987.00 | ⚪ **CASH** | **-1.01%** | `MACRO_BEAR` | `61%` | `+41.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,655.11 | ⚪ **CASH** | **-1.63%** | `MACRO_BEAR` | `68%` | `+11.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.36 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `75%` | `+21.7 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 23:45:51 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,929.16 | ⚪ **CASH** | **-1.04%** | `MACRO_BEAR` | `61%` | `+27.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,654.20 | ⚪ **CASH** | **-1.65%** | `MACRO_BEAR` | `68%` | `+11.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.31 | ⚪ **CASH** | **-0.15%** | `MACRO_BEAR` | `75%` | `+16.3 bps` | Tendência neutra (-0.15% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 23:30:54 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,533.64 | ⚪ **CASH** | **-1.06%** | `MACRO_BEAR` | `61%` | `+27.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,641.83 | ⚪ **CASH** | **-1.67%** | `MACRO_BEAR` | `68%` | `+11.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.66 | ⚪ **CASH** | **-0.18%** | `MACRO_BEAR` | `75%` | `+16.3 bps` | Tendência neutra (-0.18% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 23:15:44 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,037.22 | ⚪ **CASH** | **-1.08%** | `MACRO_BEAR` | `61%` | `+27.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,629.41 | ⚪ **CASH** | **-1.69%** | `MACRO_BEAR` | `68%` | `+11.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.04 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `75%` | `+16.3 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 23:00:49 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,379.29 | ⚪ **CASH** | **-1.07%** | `MACRO_BEAR` | `61%` | `+27.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,638.27 | ⚪ **CASH** | **-1.68%** | `MACRO_BEAR` | `68%` | `+11.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.50 | ⚪ **CASH** | **-0.18%** | `MACRO_BEAR` | `75%` | `+16.3 bps` | Tendência neutra (-0.18% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 22:45:52 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,381.11 | ⚪ **CASH** | **-1.07%** | `MACRO_BEAR` | `61%` | `+29.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,637.25 | ⚪ **CASH** | **-1.67%** | `MACRO_BEAR` | `68%` | `+8.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.36 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `75%` | `+41.9 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 22:30:46 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,470.72 | ⚪ **CASH** | **-1.06%** | `MACRO_BEAR` | `61%` | `+29.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,639.80 | ⚪ **CASH** | **-1.67%** | `MACRO_BEAR` | `68%` | `+8.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.45 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `75%` | `+41.9 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 22:15:45 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,357.36 | ⚪ **CASH** | **-1.07%** | `MACRO_BEAR` | `61%` | `+29.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,636.62 | ⚪ **CASH** | **-1.67%** | `MACRO_BEAR` | `68%` | `+8.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.41 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `75%` | `+41.9 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 22:00:56 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,547.44 | ⚪ **CASH** | **-1.06%** | `MACRO_BEAR` | `61%` | `+29.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,643.89 | ⚪ **CASH** | **-1.66%** | `MACRO_BEAR` | `68%` | `+8.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.81 | ⚪ **CASH** | **-0.15%** | `MACRO_BEAR` | `75%` | `+41.9 bps` | Tendência neutra (-0.15% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 21:45:47 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,395.29 | ⚪ **CASH** | **-1.07%** | `MACRO_BEAR` | `61%` | `+22.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,640.26 | ⚪ **CASH** | **-1.66%** | `MACRO_BEAR` | `68%` | `+3.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.61 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `75%` | `+38.7 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 21:30:52 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,705.79 | ⚪ **CASH** | **-1.05%** | `MACRO_BEAR` | `61%` | `+22.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,649.02 | ⚪ **CASH** | **-1.65%** | `MACRO_BEAR` | `67%` | `+3.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.05 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `74%` | `+38.7 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 21:15:54 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,858.34 | ⚪ **CASH** | **-1.04%** | `MACRO_BEAR` | `60%` | `+22.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,651.97 | ⚪ **CASH** | **-1.64%** | `MACRO_BEAR` | `67%` | `+3.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.26 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `74%` | `+38.7 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 21:00:59 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,015.79 | ⚪ **CASH** | **-1.04%** | `MACRO_BEAR` | `60%` | `+22.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,657.61 | ⚪ **CASH** | **-1.63%** | `MACRO_BEAR` | `67%` | `+3.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.55 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `74%` | `+38.7 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 20:45:54 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,248.19 | ⚪ **CASH** | **-1.06%** | `MACRO_BEAR` | `60%` | `+18.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,664.57 | ⚪ **CASH** | **-1.65%** | `MACRO_BEAR` | `67%` | `+2.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.92 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `74%` | `+36.3 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 20:30:49 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,325.43 | ⚪ **CASH** | **-1.06%** | `MACRO_BEAR` | `60%` | `+18.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,665.45 | ⚪ **CASH** | **-1.65%** | `MACRO_BEAR` | `67%` | `+2.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.07 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `74%` | `+36.3 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 20:15:46 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,360.61 | ⚪ **CASH** | **-1.06%** | `MACRO_BEAR` | `60%` | `+18.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,666.28 | ⚪ **CASH** | **-1.65%** | `MACRO_BEAR` | `67%` | `+2.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.12 | ⚪ **CASH** | **-0.11%** | `MACRO_BEAR` | `74%` | `+36.3 bps` | Tendência neutra (-0.11% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 20:00:51 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,494.44 | ⚪ **CASH** | **-1.05%** | `MACRO_BEAR` | `60%` | `+18.2 bps` | Tendência neutra (-1.05% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,669.14 | ⚪ **CASH** | **-1.65%** | `MACRO_BEAR` | `67%` | `+2.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.27 | ⚪ **CASH** | **-0.11%** | `MACRO_BEAR` | `74%` | `+36.3 bps` | Tendência neutra (-0.11% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 19:45:45 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,405.53 | ⚪ **CASH** | **-1.10%** | `MACRO_BEAR` | `60%` | `+8.8 bps` | Tendência neutra (-1.10% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,667.05 | ⚪ **CASH** | **-1.69%** | `MACRO_BEAR` | `67%` | `+4.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.18 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `74%` | `+50.8 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 19:30:59 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,369.01 | ⚪ **CASH** | **-1.11%** | `MACRO_BEAR` | `60%` | `+8.8 bps` | Tendência neutra (-1.11% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,668.64 | ⚪ **CASH** | **-1.69%** | `MACRO_BEAR` | `67%` | `+4.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.24 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `74%` | `+50.8 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 19:15:37 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,600.45 | ⚪ **CASH** | **-1.10%** | `MACRO_BEAR` | `60%` | `+8.8 bps` | Tendência neutra (-1.10% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,671.44 | ⚪ **CASH** | **-1.68%** | `MACRO_BEAR` | `67%` | `+4.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.55 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `74%` | `+50.8 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 19:00:56 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,609.42 | ⚪ **CASH** | **-1.10%** | `MACRO_BEAR` | `60%` | `+8.8 bps` | Tendência neutra (-1.10% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,671.94 | ⚪ **CASH** | **-1.68%** | `MACRO_BEAR` | `67%` | `+4.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.56 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `74%` | `+50.8 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 18:45:44 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,649.83 | ⚪ **CASH** | **-1.15%** | `MACRO_BEAR` | `60%` | `+17.1 bps` | Tendência neutra (-1.15% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,671.17 | ⚪ **CASH** | **-1.73%** | `MACRO_BEAR` | `67%` | `+3.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.43 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `74%` | `+32.8 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 18:30:47 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,750.49 | ⚪ **CASH** | **-1.15%** | `MACRO_BEAR` | `60%` | `+17.1 bps` | Tendência neutra (-1.15% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,672.93 | ⚪ **CASH** | **-1.73%** | `MACRO_BEAR` | `67%` | `+3.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.57 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `74%` | `+32.8 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 18:15:51 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,328.71 | ⚪ **CASH** | **-1.17%** | `MACRO_BEAR` | `60%` | `+17.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,663.63 | ⚪ **CASH** | **-1.74%** | `MACRO_BEAR` | `67%` | `+3.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.17 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `74%` | `+32.8 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 18:00:57 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,025.02 | ⚪ **CASH** | **-1.18%** | `MACRO_BEAR` | `60%` | `+17.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,656.22 | ⚪ **CASH** | **-1.76%** | `MACRO_BEAR` | `67%` | `+3.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.97 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `74%` | `+32.8 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 17:45:46 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,913.40 | ⚪ **CASH** | **-1.22%** | `MACRO_BEAR` | `60%` | `+17.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,654.22 | ⚪ **CASH** | **-1.79%** | `MACRO_BEAR` | `67%` | `+1.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.84 | ⚪ **CASH** | **-0.28%** | `MACRO_BEAR` | `74%` | `+40.8 bps` | Tendência neutra (-0.28% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 17:30:49 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,907.10 | ⚪ **CASH** | **-1.22%** | `MACRO_BEAR` | `60%` | `+17.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,654.54 | ⚪ **CASH** | **-1.79%** | `MACRO_BEAR` | `67%` | `+1.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.78 | ⚪ **CASH** | **-0.28%** | `MACRO_BEAR` | `74%` | `+40.8 bps` | Tendência neutra (-0.28% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 17:15:48 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,074.28 | ⚪ **CASH** | **-1.22%** | `MACRO_BEAR` | `60%` | `+17.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,660.48 | ⚪ **CASH** | **-1.78%** | `MACRO_BEAR` | `67%` | `+1.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.07 | ⚪ **CASH** | **-0.27%** | `MACRO_BEAR` | `74%` | `+40.8 bps` | Tendência neutra (-0.27% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 17:00:50 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,153.49 | ⚪ **CASH** | **-1.21%** | `MACRO_BEAR` | `60%` | `+17.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,665.65 | ⚪ **CASH** | **-1.77%** | `MACRO_BEAR` | `67%` | `+1.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.26 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `74%` | `+40.8 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 16:45:46 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,014.26 | ⚪ **CASH** | **-1.26%** | `MACRO_BEAR` | `60%` | `+10.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,662.49 | ⚪ **CASH** | **-1.81%** | `MACRO_BEAR` | `67%` | `+6.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.14 | ⚪ **CASH** | **-0.32%** | `MACRO_BEAR` | `74%` | `+37.9 bps` | Tendência neutra (-0.32% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 16:30:48 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,022.65 | ⚪ **CASH** | **-1.26%** | `MACRO_BEAR` | `60%` | `+10.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,662.34 | ⚪ **CASH** | **-1.81%** | `MACRO_BEAR` | `67%` | `+6.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.16 | ⚪ **CASH** | **-0.32%** | `MACRO_BEAR` | `74%` | `+37.9 bps` | Tendência neutra (-0.32% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 16:15:43 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,919.28 | ⚪ **CASH** | **-1.26%** | `MACRO_BEAR` | `60%` | `+10.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,657.40 | ⚪ **CASH** | **-1.82%** | `MACRO_BEAR` | `67%` | `+6.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.00 | ⚪ **CASH** | **-0.33%** | `MACRO_BEAR` | `74%` | `+37.9 bps` | Tendência neutra (-0.33% dentro do buffer ±0.80%) |
