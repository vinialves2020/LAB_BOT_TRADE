# 📋 BOT_TRADE V6.1 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.1 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x` em candle 1h fechado + Hard Stop `-10%` ao vivo), filtro assimétrico contra `LONG` em `MACRO_BEAR` e Ensemble 5x XGBoost com circuit breaker OOS.

**Última Atualização**: `2026-12-28 23:15:58 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-28 23:15:58 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,720.00 | ⚪ **CASH** | **+1.00%** | `MACRO_BEAR` | `56%` | `+65.9 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,561.61 | ⚪ **CASH** | **+0.66%** | `MACRO_BEAR` | `55%` | `+43.8 bps` | Tendência neutra (+0.66% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.66 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `58%` | `+58.8 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 23:00:56 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,582.19 | ⚪ **CASH** | **+1.00%** | `MACRO_BEAR` | `56%` | `+65.9 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,555.87 | ⚪ **CASH** | **+0.66%** | `MACRO_BEAR` | `55%` | `+43.8 bps` | Tendência neutra (+0.66% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.42 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `58%` | `+58.8 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 22:45:47 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,685.19 | ⚪ **CASH** | **+1.02%** | `MACRO_BEAR` | `56%` | `+65.3 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,558.19 | ⚪ **CASH** | **+0.67%** | `MACRO_BEAR` | `55%` | `+55.2 bps` | Tendência neutra (+0.67% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.47 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `58%` | `+40.7 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 22:30:46 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,560.01 | ⚪ **CASH** | **+1.02%** | `MACRO_BEAR` | `56%` | `+65.3 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,554.91 | ⚪ **CASH** | **+0.67%** | `MACRO_BEAR` | `55%` | `+55.2 bps` | Tendência neutra (+0.67% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.31 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `58%` | `+40.7 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 22:15:47 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,657.80 | ⚪ **CASH** | **+1.02%** | `MACRO_BEAR` | `56%` | `+65.3 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,558.14 | ⚪ **CASH** | **+0.67%** | `MACRO_BEAR` | `55%` | `+55.2 bps` | Tendência neutra (+0.67% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.31 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `58%` | `+40.7 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 22:00:57 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,637.11 | ⚪ **CASH** | **+1.02%** | `MACRO_BEAR` | `56%` | `+65.3 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,555.58 | ⚪ **CASH** | **+0.67%** | `MACRO_BEAR` | `55%` | `+55.2 bps` | Tendência neutra (+0.67% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.22 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `58%` | `+40.7 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 21:46:01 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,693.14 | ⚪ **CASH** | **+1.05%** | `MACRO_BEAR` | `56%` | `+71.2 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,558.92 | ⚪ **CASH** | **+0.69%** | `MACRO_BEAR` | `55%` | `+57.4 bps` | Tendência neutra (+0.69% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.32 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `58%` | `+39.7 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 21:30:49 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,820.04 | ⚪ **CASH** | **+1.05%** | `MACRO_BEAR` | `56%` | `+71.2 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,562.99 | ⚪ **CASH** | **+0.69%** | `MACRO_BEAR` | `55%` | `+57.4 bps` | Tendência neutra (+0.69% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.51 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `58%` | `+39.7 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 21:15:45 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,665.91 | ⚪ **CASH** | **+1.05%** | `MACRO_BEAR` | `56%` | `+71.2 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,557.27 | ⚪ **CASH** | **+0.69%** | `MACRO_BEAR` | `55%` | `+57.4 bps` | Tendência neutra (+0.69% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.34 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `58%` | `+39.7 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 21:00:53 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,691.41 | ⚪ **CASH** | **+1.05%** | `MACRO_BEAR` | `56%` | `+71.2 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,556.53 | ⚪ **CASH** | **+0.69%** | `MACRO_BEAR` | `55%` | `+57.4 bps` | Tendência neutra (+0.69% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.35 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `58%` | `+39.7 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 20:46:05 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,626.43 | ⚪ **CASH** | **+1.08%** | `MACRO_BEAR` | `56%` | `+59.7 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,553.13 | ⚪ **CASH** | **+0.71%** | `MACRO_BEAR` | `55%` | `+52.4 bps` | Tendência neutra (+0.71% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.25 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `58%` | `+41.3 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 20:30:46 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,696.03 | ⚪ **CASH** | **+1.08%** | `MACRO_BEAR` | `56%` | `+59.7 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,554.19 | ⚪ **CASH** | **+0.71%** | `MACRO_BEAR` | `55%` | `+52.4 bps` | Tendência neutra (+0.71% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.45 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `58%` | `+41.3 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 20:16:06 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,696.78 | ⚪ **CASH** | **+1.08%** | `MACRO_BEAR` | `56%` | `+59.7 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,553.14 | ⚪ **CASH** | **+0.71%** | `MACRO_BEAR` | `55%` | `+52.4 bps` | Tendência neutra (+0.71% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.49 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `58%` | `+41.3 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 20:01:04 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,636.05 | ⚪ **CASH** | **+1.08%** | `MACRO_BEAR` | `56%` | `+59.7 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,551.33 | ⚪ **CASH** | **+0.71%** | `MACRO_BEAR` | `55%` | `+52.4 bps` | Tendência neutra (+0.71% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.30 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `58%` | `+41.3 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 19:45:58 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,532.40 | ⚪ **CASH** | **+1.12%** | `MACRO_BEAR` | `56%` | `+46.2 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,547.85 | ⚪ **CASH** | **+0.74%** | `MACRO_BEAR` | `55%` | `+41.7 bps` | Tendência neutra (+0.74% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.19 | ⚪ **CASH** | **-0.07%** | `MACRO_BEAR` | `58%` | `+38.7 bps` | Tendência neutra (-0.07% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 19:30:57 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,512.28 | ⚪ **CASH** | **+1.12%** | `MACRO_BEAR` | `56%` | `+46.2 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,545.99 | ⚪ **CASH** | **+0.74%** | `MACRO_BEAR` | `55%` | `+41.7 bps` | Tendência neutra (+0.74% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.12 | ⚪ **CASH** | **-0.07%** | `MACRO_BEAR` | `58%` | `+38.7 bps` | Tendência neutra (-0.07% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 19:15:44 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,503.61 | ⚪ **CASH** | **+1.12%** | `MACRO_BEAR` | `56%` | `+46.2 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,542.60 | ⚪ **CASH** | **+0.74%** | `MACRO_BEAR` | `55%` | `+41.7 bps` | Tendência neutra (+0.74% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.07 | ⚪ **CASH** | **-0.07%** | `MACRO_BEAR` | `58%` | `+38.7 bps` | Tendência neutra (-0.07% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 19:00:56 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,504.75 | ⚪ **CASH** | **+1.12%** | `MACRO_BEAR` | `56%` | `+46.2 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,543.14 | ⚪ **CASH** | **+0.74%** | `MACRO_BEAR` | `55%` | `+41.7 bps` | Tendência neutra (+0.74% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.05 | ⚪ **CASH** | **-0.07%** | `MACRO_BEAR` | `58%` | `+38.7 bps` | Tendência neutra (-0.07% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 18:45:55 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,518.94 | ⚪ **CASH** | **+1.16%** | `MACRO_BEAR` | `56%` | `+44.5 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,542.44 | ⚪ **CASH** | **+0.80%** | `MACRO_BEAR` | `55%` | `+45.3 bps` | Tendência neutra (+0.80% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.08 | ⚪ **CASH** | **-0.04%** | `MACRO_BEAR` | `58%` | `+48.6 bps` | Tendência neutra (-0.04% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 18:30:59 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,606.51 | ⚪ **CASH** | **+1.16%** | `MACRO_BEAR` | `56%` | `+44.5 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,544.73 | ⚪ **CASH** | **+0.80%** | `MACRO_BEAR` | `55%` | `+45.3 bps` | Tendência neutra (+0.80% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.22 | ⚪ **CASH** | **-0.04%** | `MACRO_BEAR` | `58%` | `+48.6 bps` | Tendência neutra (-0.04% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 18:15:45 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,544.96 | ⚪ **CASH** | **+1.16%** | `MACRO_BEAR` | `56%` | `+44.5 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,542.30 | ⚪ **CASH** | **+0.80%** | `MACRO_BEAR` | `55%` | `+45.3 bps` | Tendência neutra (+0.80% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.08 | ⚪ **CASH** | **-0.04%** | `MACRO_BEAR` | `58%` | `+48.6 bps` | Tendência neutra (-0.04% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 18:01:21 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,633.52 | ⚪ **CASH** | **+1.16%** | `MACRO_BEAR` | `56%` | `+44.5 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,545.05 | ⚪ **CASH** | **+0.80%** | `MACRO_BEAR` | `55%` | `+45.3 bps` | Tendência neutra (+0.80% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.21 | ⚪ **CASH** | **-0.04%** | `MACRO_BEAR` | `58%` | `+48.6 bps` | Tendência neutra (-0.04% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 17:46:07 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,648.20 | ⚪ **CASH** | **+1.20%** | `MACRO_BEAR` | `56%` | `+69.8 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,545.57 | ⚪ **CASH** | **+0.84%** | `MACRO_BEAR` | `55%` | `+51.1 bps` | Tendência neutra (+0.84% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.09 | ⚪ **CASH** | **-0.01%** | `MACRO_BEAR` | `59%` | `+71.1 bps` | Tendência neutra (-0.01% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 17:31:00 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,634.44 | ⚪ **CASH** | **+1.20%** | `MACRO_BEAR` | `56%` | `+69.8 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,546.11 | ⚪ **CASH** | **+0.84%** | `MACRO_BEAR` | `55%` | `+51.1 bps` | Tendência neutra (+0.84% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.15 | ⚪ **CASH** | **-0.01%** | `MACRO_BEAR` | `59%` | `+71.1 bps` | Tendência neutra (-0.01% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 17:15:58 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,622.78 | ⚪ **CASH** | **+1.20%** | `MACRO_BEAR` | `56%` | `+69.8 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,546.37 | ⚪ **CASH** | **+0.84%** | `MACRO_BEAR` | `55%` | `+51.1 bps` | Tendência neutra (+0.84% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.16 | ⚪ **CASH** | **-0.01%** | `MACRO_BEAR` | `59%` | `+71.1 bps` | Tendência neutra (-0.01% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 17:00:59 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,630.70 | ⚪ **CASH** | **+1.20%** | `MACRO_BEAR` | `56%` | `+69.8 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,548.17 | ⚪ **CASH** | **+0.84%** | `MACRO_BEAR` | `55%` | `+51.1 bps` | Tendência neutra (+0.84% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.15 | ⚪ **CASH** | **-0.01%** | `MACRO_BEAR` | `59%` | `+71.1 bps` | Tendência neutra (-0.01% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 16:45:58 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,412.21 | ⚪ **CASH** | **+1.23%** | `MACRO_BEAR` | `56%` | `+54.2 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,540.47 | ⚪ **CASH** | **+0.89%** | `MACRO_BEAR` | `55%` | `+41.9 bps` | Tendência neutra (+0.89% dentro do buffer ±0.80%) |
| **SOLUSDT** | $58.75 | ⚪ **CASH** | **+0.01%** | `MACRO_BEAR` | `59%` | `+53.7 bps` | Tendência neutra (+0.01% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 16:31:05 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,304.95 | ⚪ **CASH** | **+1.23%** | `MACRO_BEAR` | `56%` | `+54.2 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,534.64 | ⚪ **CASH** | **+0.89%** | `MACRO_BEAR` | `55%` | `+41.9 bps` | Tendência neutra (+0.89% dentro do buffer ±0.80%) |
| **SOLUSDT** | $58.57 | ⚪ **CASH** | **+0.01%** | `MACRO_BEAR` | `59%` | `+53.7 bps` | Tendência neutra (+0.01% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 16:16:09 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,507.35 | ⚪ **CASH** | **+1.23%** | `MACRO_BEAR` | `56%` | `+54.2 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,540.18 | ⚪ **CASH** | **+0.89%** | `MACRO_BEAR` | `55%` | `+41.9 bps` | Tendência neutra (+0.89% dentro do buffer ±0.80%) |
| **SOLUSDT** | $58.87 | ⚪ **CASH** | **+0.01%** | `MACRO_BEAR` | `59%` | `+53.7 bps` | Tendência neutra (+0.01% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 16:00:51 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,530.30 | ⚪ **CASH** | **+1.23%** | `MACRO_BEAR` | `56%` | `+54.2 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,540.52 | ⚪ **CASH** | **+0.89%** | `MACRO_BEAR` | `55%` | `+41.9 bps` | Tendência neutra (+0.89% dentro do buffer ±0.80%) |
| **SOLUSDT** | $58.85 | ⚪ **CASH** | **+0.01%** | `MACRO_BEAR` | `59%` | `+53.7 bps` | Tendência neutra (+0.01% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 15:45:56 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,653.00 | ⚪ **CASH** | **+1.27%** | `MACRO_BEAR` | `56%` | `+62.2 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,541.76 | ⚪ **CASH** | **+0.94%** | `MACRO_BEAR` | `55%` | `+43.3 bps` | Tendência neutra (+0.94% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.03 | ⚪ **CASH** | **+0.06%** | `MACRO_BEAR` | `59%` | `+60.1 bps` | Tendência neutra (+0.06% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 15:30:53 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,905.26 | ⚪ **CASH** | **+1.27%** | `MACRO_BEAR` | `56%` | `+62.2 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,549.45 | ⚪ **CASH** | **+0.94%** | `MACRO_BEAR` | `55%` | `+43.3 bps` | Tendência neutra (+0.94% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.32 | ⚪ **CASH** | **+0.06%** | `MACRO_BEAR` | `59%` | `+60.1 bps` | Tendência neutra (+0.06% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 15:15:55 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,559.89 | ⚪ **CASH** | **+1.27%** | `MACRO_BEAR` | `56%` | `+62.2 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,540.62 | ⚪ **CASH** | **+0.94%** | `MACRO_BEAR` | `55%` | `+43.3 bps` | Tendência neutra (+0.94% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.00 | ⚪ **CASH** | **+0.06%** | `MACRO_BEAR` | `59%` | `+60.1 bps` | Tendência neutra (+0.06% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 15:01:03 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,549.72 | ⚪ **CASH** | **+1.27%** | `MACRO_BEAR` | `56%` | `+62.2 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,539.60 | ⚪ **CASH** | **+0.94%** | `MACRO_BEAR` | `55%` | `+43.3 bps` | Tendência neutra (+0.94% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.00 | ⚪ **CASH** | **+0.06%** | `MACRO_BEAR` | `59%` | `+60.1 bps` | Tendência neutra (+0.06% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 14:45:53 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,521.16 | ⚪ **CASH** | **+1.32%** | `MACRO_BEAR` | `56%` | `+67.0 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,538.77 | ⚪ **CASH** | **+1.01%** | `MACRO_BEAR` | `56%` | `+48.4 bps` | Tendência neutra (+1.01% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.02 | ⚪ **CASH** | **+0.09%** | `MACRO_BEAR` | `58%` | `+62.8 bps` | Tendência neutra (+0.09% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-28 14:31:03 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,555.33 | ⚪ **CASH** | **+1.32%** | `MACRO_BEAR` | `56%` | `+67.0 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
| **ETHUSDT** | $1,541.27 | ⚪ **CASH** | **+1.01%** | `MACRO_BEAR` | `56%` | `+48.4 bps` | Tendência neutra (+1.01% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.04 | ⚪ **CASH** | **+0.09%** | `MACRO_BEAR` | `58%` | `+62.8 bps` | Tendência neutra (+0.09% dentro do buffer ±0.80%) |
