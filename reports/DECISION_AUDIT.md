# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-01 02:01:00 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-01 02:01:00 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,412.76 | ⚪ **CASH** | **-1.06%** | `MACRO_BEAR` | `52%` | `+22.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,659.54 | ⚪ **CASH** | **-1.29%** | `MACRO_BEAR` | `56%` | `+16.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.15 | ⚪ **CASH** | **+0.09%** | `MACRO_BEAR` | `60%` | `+12.9 bps` | Tendência neutra (+0.09% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-01 01:45:40 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,423.59 | ⚪ **CASH** | **-1.06%** | `MACRO_BEAR` | `53%` | `+30.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,660.08 | ⚪ **CASH** | **-1.31%** | `MACRO_BEAR` | `57%` | `+21.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.18 | ⚪ **CASH** | **+0.06%** | `MACRO_BEAR` | `60%` | `+11.3 bps` | Tendência neutra (+0.06% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-01 01:30:53 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,324.53 | ⚪ **CASH** | **-1.07%** | `MACRO_BEAR` | `53%` | `+30.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,656.85 | ⚪ **CASH** | **-1.32%** | `MACRO_BEAR` | `57%` | `+21.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.05 | ⚪ **CASH** | **+0.05%** | `MACRO_BEAR` | `60%` | `+11.3 bps` | Tendência neutra (+0.05% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-01 01:15:52 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,458.35 | ⚪ **CASH** | **-1.06%** | `MACRO_BEAR` | `53%` | `+30.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,660.92 | ⚪ **CASH** | **-1.31%** | `MACRO_BEAR` | `57%` | `+21.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.20 | ⚪ **CASH** | **+0.06%** | `MACRO_BEAR` | `60%` | `+11.3 bps` | Tendência neutra (+0.06% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-01 01:00:55 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,418.24 | ⚪ **CASH** | **-1.07%** | `MACRO_BEAR` | `53%` | `+30.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,660.00 | ⚪ **CASH** | **-1.31%** | `MACRO_BEAR` | `57%` | `+21.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.14 | ⚪ **CASH** | **+0.06%** | `MACRO_BEAR` | `60%` | `+11.3 bps` | Tendência neutra (+0.06% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-01 00:45:52 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,436.54 | ⚪ **CASH** | **-1.08%** | `MACRO_BEAR` | `53%` | `+8.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,658.64 | ⚪ **CASH** | **-1.35%** | `MACRO_BEAR` | `57%` | `+32.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.15 | ⚪ **CASH** | **+0.02%** | `MACRO_BEAR` | `60%` | `+40.4 bps` | Tendência neutra (+0.02% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-01 00:30:43 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,337.90 | ⚪ **CASH** | **-1.09%** | `MACRO_BEAR` | `53%` | `+8.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,656.60 | ⚪ **CASH** | **-1.35%** | `MACRO_BEAR` | `57%` | `+32.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.08 | ⚪ **CASH** | **+0.01%** | `MACRO_BEAR` | `61%` | `+40.4 bps` | Tendência neutra (+0.01% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-01 00:15:44 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,549.99 | ⚪ **CASH** | **-1.08%** | `MACRO_BEAR` | `53%` | `+8.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,662.37 | ⚪ **CASH** | **-1.34%** | `MACRO_BEAR` | `57%` | `+32.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.42 | ⚪ **CASH** | **+0.03%** | `MACRO_BEAR` | `60%` | `+40.4 bps` | Tendência neutra (+0.03% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-01 00:00:58 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,501.28 | ⚪ **CASH** | **-1.08%** | `MACRO_BEAR` | `53%` | `+8.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,663.40 | ⚪ **CASH** | **-1.34%** | `MACRO_BEAR` | `57%` | `+32.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.50 | ⚪ **CASH** | **+0.03%** | `MACRO_BEAR` | `60%` | `+40.4 bps` | Tendência neutra (+0.03% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 23:45:45 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,665.31 | ⚪ **CASH** | **-1.09%** | `MACRO_BEAR` | `53%` | `+39.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,666.05 | ⚪ **CASH** | **-1.37%** | `MACRO_BEAR` | `57%` | `+22.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.66 | ⚪ **CASH** | **-0.02%** | `MACRO_BEAR` | `60%` | `+24.9 bps` | Tendência neutra (-0.02% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 23:30:52 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,560.80 | ⚪ **CASH** | **-1.10%** | `MACRO_BEAR` | `53%` | `+39.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,664.99 | ⚪ **CASH** | **-1.37%** | `MACRO_BEAR` | `57%` | `+22.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.46 | ⚪ **CASH** | **-0.02%** | `MACRO_BEAR` | `60%` | `+24.9 bps` | Tendência neutra (-0.02% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 23:15:52 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,695.16 | ⚪ **CASH** | **-1.09%** | `MACRO_BEAR` | `53%` | `+39.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,671.49 | ⚪ **CASH** | **-1.36%** | `MACRO_BEAR` | `57%` | `+22.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.53 | ⚪ **CASH** | **-0.02%** | `MACRO_BEAR` | `60%` | `+24.9 bps` | Tendência neutra (-0.02% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 23:00:58 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,287.39 | ⚪ **CASH** | **-1.11%** | `MACRO_BEAR` | `53%` | `+39.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,659.04 | ⚪ **CASH** | **-1.38%** | `MACRO_BEAR` | `57%` | `+22.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.94 | ⚪ **CASH** | **-0.05%** | `MACRO_BEAR` | `60%` | `+24.9 bps` | Tendência neutra (-0.05% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 22:45:39 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,977.10 | ⚪ **CASH** | **-1.13%** | `MACRO_BEAR` | `53%` | `+53.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,653.37 | ⚪ **CASH** | **-1.42%** | `MACRO_BEAR` | `57%` | `+26.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.67 | ⚪ **CASH** | **-0.09%** | `MACRO_BEAR` | `60%` | `+12.5 bps` | Tendência neutra (-0.09% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 22:30:53 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,816.93 | ⚪ **CASH** | **-1.14%** | `MACRO_BEAR` | `53%` | `+53.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,651.10 | ⚪ **CASH** | **-1.43%** | `MACRO_BEAR` | `56%` | `+26.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.63 | ⚪ **CASH** | **-0.09%** | `MACRO_BEAR` | `60%` | `+12.5 bps` | Tendência neutra (-0.09% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 22:15:44 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,213.49 | ⚪ **CASH** | **-1.12%** | `MACRO_BEAR` | `53%` | `+53.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,657.25 | ⚪ **CASH** | **-1.42%** | `MACRO_BEAR` | `57%` | `+26.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.90 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `60%` | `+12.5 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 22:00:58 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,994.55 | ⚪ **CASH** | **-1.13%** | `MACRO_BEAR` | `53%` | `+53.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,647.28 | ⚪ **CASH** | **-1.43%** | `MACRO_BEAR` | `56%` | `+26.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.46 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `60%` | `+12.5 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 21:45:50 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,907.28 | ⚪ **CASH** | **-1.13%** | `MACRO_BEAR` | `53%` | `+64.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,643.61 | ⚪ **CASH** | **-1.45%** | `MACRO_BEAR` | `56%` | `+36.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.20 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `60%` | `-1.4 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 21:30:43 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,728.44 | ⚪ **CASH** | **-1.14%** | `MACRO_BEAR` | `53%` | `+64.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,637.72 | ⚪ **CASH** | **-1.46%** | `MACRO_BEAR` | `56%` | `+36.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.04 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `60%` | `-1.4 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 21:15:43 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,753.70 | ⚪ **CASH** | **-1.13%** | `MACRO_BEAR` | `53%` | `+64.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,639.94 | ⚪ **CASH** | **-1.46%** | `MACRO_BEAR` | `56%` | `+36.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.07 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `60%` | `-1.4 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 21:01:00 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,334.87 | ⚪ **CASH** | **-1.15%** | `MACRO_BEAR` | `52%` | `+64.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,632.26 | ⚪ **CASH** | **-1.47%** | `MACRO_BEAR` | `56%` | `+36.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.75 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `60%` | `-1.4 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 20:45:39 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,310.99 | ⚪ **CASH** | **-1.11%** | `MACRO_BEAR` | `52%` | `+64.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,631.32 | ⚪ **CASH** | **-1.45%** | `MACRO_BEAR` | `56%` | `+39.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.82 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `60%` | `-4.2 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 20:30:54 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $57,993.33 | ⚪ **CASH** | **-1.13%** | `MACRO_BEAR` | `52%` | `+64.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,623.09 | ⚪ **CASH** | **-1.46%** | `MACRO_BEAR` | `56%` | `+39.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.41 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `60%` | `-4.2 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 20:15:51 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,022.01 | ⚪ **CASH** | **-1.13%** | `MACRO_BEAR` | `52%` | `+64.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,622.18 | ⚪ **CASH** | **-1.47%** | `MACRO_BEAR` | `56%` | `+39.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.38 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `60%` | `-4.2 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 20:01:00 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,163.42 | ⚪ **CASH** | **-1.12%** | `MACRO_BEAR` | `52%` | `+64.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,624.10 | ⚪ **CASH** | **-1.46%** | `MACRO_BEAR` | `56%` | `+39.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.40 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `60%` | `-4.2 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 19:45:55 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,152.51 | ⚪ **CASH** | **-1.06%** | `MACRO_BEAR` | `52%` | `+73.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,624.39 | ⚪ **CASH** | **-1.43%** | `MACRO_BEAR` | `56%` | `+38.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.32 | ⚪ **CASH** | **-0.11%** | `MACRO_BEAR` | `60%` | `+5.0 bps` | Tendência neutra (-0.11% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 19:30:53 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,246.58 | ⚪ **CASH** | **-1.06%** | `MACRO_BEAR` | `52%` | `+73.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,629.20 | ⚪ **CASH** | **-1.42%** | `MACRO_BEAR` | `56%` | `+38.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.66 | ⚪ **CASH** | **-0.09%** | `MACRO_BEAR` | `60%` | `+5.0 bps` | Tendência neutra (-0.09% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 19:15:47 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,298.01 | ⚪ **CASH** | **-1.06%** | `MACRO_BEAR` | `52%` | `+73.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,628.26 | ⚪ **CASH** | **-1.42%** | `MACRO_BEAR` | `56%` | `+38.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.41 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `60%` | `+5.0 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 19:01:02 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,333.42 | ⚪ **CASH** | **-1.06%** | `MACRO_BEAR` | `52%` | `+73.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,629.71 | ⚪ **CASH** | **-1.42%** | `MACRO_BEAR` | `56%` | `+38.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.46 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `60%` | `+5.0 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 18:45:37 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,437.91 | ⚪ **CASH** | **-1.00%** | `MACRO_BEAR` | `52%` | `+64.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,633.86 | ⚪ **CASH** | **-1.38%** | `MACRO_BEAR` | `56%` | `+27.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.56 | ⚪ **CASH** | **-0.07%** | `MACRO_BEAR` | `60%` | `+4.3 bps` | Tendência neutra (-0.07% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 18:30:49 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,463.21 | ⚪ **CASH** | **-1.00%** | `MACRO_BEAR` | `52%` | `+64.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,637.02 | ⚪ **CASH** | **-1.38%** | `MACRO_BEAR` | `56%` | `+27.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.67 | ⚪ **CASH** | **-0.06%** | `MACRO_BEAR` | `59%` | `+4.3 bps` | Tendência neutra (-0.06% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 18:15:50 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,570.49 | ⚪ **CASH** | **-0.99%** | `MACRO_BEAR` | `52%` | `+64.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,638.00 | ⚪ **CASH** | **-1.37%** | `MACRO_BEAR` | `56%` | `+27.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.71 | ⚪ **CASH** | **-0.06%** | `MACRO_BEAR` | `59%` | `+4.3 bps` | Tendência neutra (-0.06% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 18:00:58 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,808.01 | ⚪ **CASH** | **-0.98%** | `MACRO_BEAR` | `52%` | `+64.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,642.61 | ⚪ **CASH** | **-1.37%** | `MACRO_BEAR` | `56%` | `+27.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.88 | ⚪ **CASH** | **-0.05%** | `MACRO_BEAR` | `59%` | `+4.3 bps` | Tendência neutra (-0.05% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 17:45:48 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,036.60 | ⚪ **CASH** | **-0.95%** | `MACRO_BEAR` | `52%` | `+68.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,644.22 | ⚪ **CASH** | **-1.36%** | `MACRO_BEAR` | `56%` | `+30.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.01 | ⚪ **CASH** | **-0.04%** | `MACRO_BEAR` | `60%` | `+4.4 bps` | Tendência neutra (-0.04% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 17:30:51 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,000.00 | ⚪ **CASH** | **-0.95%** | `MACRO_BEAR` | `52%` | `+68.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,641.48 | ⚪ **CASH** | **-1.37%** | `MACRO_BEAR` | `56%` | `+30.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.99 | ⚪ **CASH** | **-0.04%** | `MACRO_BEAR` | `60%` | `+4.4 bps` | Tendência neutra (-0.04% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-30 17:15:45 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,282.73 | ⚪ **CASH** | **-0.94%** | `MACRO_BEAR` | `52%` | `+68.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,646.59 | ⚪ **CASH** | **-1.36%** | `MACRO_BEAR` | `56%` | `+30.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.35 | ⚪ **CASH** | **-0.03%** | `MACRO_BEAR` | `60%` | `+4.4 bps` | Tendência neutra (-0.03% dentro do buffer ±0.80%) |
