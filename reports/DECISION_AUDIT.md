# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-11-29 06:01:03 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-11-29 06:01:03 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,621.79 | ⚪ **CASH** | **-1.24%** | `MACRO_BEAR` | `61%` | `+8.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,653.20 | ⚪ **CASH** | **-1.76%** | `MACRO_BEAR` | `67%` | `+1.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.97 | ⚪ **CASH** | **-0.35%** | `MACRO_BEAR` | `72%` | `+24.2 bps` | Tendência neutra (-0.35% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 05:45:53 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,532.61 | ⚪ **CASH** | **-1.26%** | `MACRO_BEAR` | `61%` | `+14.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,650.93 | ⚪ **CASH** | **-1.77%** | `MACRO_BEAR` | `67%` | `+1.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.73 | ⚪ **CASH** | **-0.36%** | `MACRO_BEAR` | `72%` | `+17.2 bps` | Tendência neutra (-0.36% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 05:30:47 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,424.01 | ⚪ **CASH** | **-1.26%** | `MACRO_BEAR` | `61%` | `+14.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,646.07 | ⚪ **CASH** | **-1.78%** | `MACRO_BEAR` | `67%` | `+1.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.47 | ⚪ **CASH** | **-0.37%** | `MACRO_BEAR` | `72%` | `+17.2 bps` | Tendência neutra (-0.37% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 05:15:50 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,413.09 | ⚪ **CASH** | **-1.26%** | `MACRO_BEAR` | `61%` | `+14.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,645.74 | ⚪ **CASH** | **-1.78%** | `MACRO_BEAR` | `67%` | `+1.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.56 | ⚪ **CASH** | **-0.37%** | `MACRO_BEAR` | `72%` | `+17.2 bps` | Tendência neutra (-0.37% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 05:00:53 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,320.01 | ⚪ **CASH** | **-1.27%** | `MACRO_BEAR` | `61%` | `+14.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,643.18 | ⚪ **CASH** | **-1.78%** | `MACRO_BEAR` | `67%` | `+1.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.35 | ⚪ **CASH** | **-0.38%** | `MACRO_BEAR` | `72%` | `+17.2 bps` | Tendência neutra (-0.38% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 04:45:42 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,289.68 | ⚪ **CASH** | **-1.26%** | `MACRO_BEAR` | `61%` | `+13.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,643.08 | ⚪ **CASH** | **-1.77%** | `MACRO_BEAR` | `67%` | `+4.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.34 | ⚪ **CASH** | **-0.35%** | `MACRO_BEAR` | `72%` | `+30.7 bps` | Tendência neutra (-0.35% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 04:30:52 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,319.63 | ⚪ **CASH** | **-1.26%** | `MACRO_BEAR` | `61%` | `+13.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,643.03 | ⚪ **CASH** | **-1.77%** | `MACRO_BEAR` | `67%` | `+4.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.29 | ⚪ **CASH** | **-0.36%** | `MACRO_BEAR` | `72%` | `+30.7 bps` | Tendência neutra (-0.36% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 04:15:44 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,318.11 | ⚪ **CASH** | **-1.26%** | `MACRO_BEAR` | `61%` | `+13.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,644.10 | ⚪ **CASH** | **-1.77%** | `MACRO_BEAR` | `67%` | `+4.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.32 | ⚪ **CASH** | **-0.36%** | `MACRO_BEAR` | `72%` | `+30.7 bps` | Tendência neutra (-0.36% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 04:00:50 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,269.07 | ⚪ **CASH** | **-1.26%** | `MACRO_BEAR` | `61%` | `+13.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,642.51 | ⚪ **CASH** | **-1.77%** | `MACRO_BEAR` | `67%` | `+4.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.30 | ⚪ **CASH** | **-0.36%** | `MACRO_BEAR` | `72%` | `+30.7 bps` | Tendência neutra (-0.36% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 03:45:40 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,268.99 | ⚪ **CASH** | **-1.25%** | `MACRO_BEAR` | `61%` | `+9.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,643.05 | ⚪ **CASH** | **-1.76%** | `MACRO_BEAR` | `67%` | `+4.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.39 | ⚪ **CASH** | **-0.33%** | `MACRO_BEAR` | `72%` | `+33.2 bps` | Tendência neutra (-0.33% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 03:30:48 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,330.40 | ⚪ **CASH** | **-1.25%** | `MACRO_BEAR` | `61%` | `+9.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,644.25 | ⚪ **CASH** | **-1.76%** | `MACRO_BEAR` | `67%` | `+4.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.49 | ⚪ **CASH** | **-0.33%** | `MACRO_BEAR` | `72%` | `+33.2 bps` | Tendência neutra (-0.33% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 03:15:44 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,424.72 | ⚪ **CASH** | **-1.25%** | `MACRO_BEAR` | `61%` | `+9.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,648.46 | ⚪ **CASH** | **-1.75%** | `MACRO_BEAR` | `67%` | `+4.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.70 | ⚪ **CASH** | **-0.32%** | `MACRO_BEAR` | `73%` | `+33.2 bps` | Tendência neutra (-0.32% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 03:00:58 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,361.00 | ⚪ **CASH** | **-1.25%** | `MACRO_BEAR` | `61%` | `+9.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,646.12 | ⚪ **CASH** | **-1.75%** | `MACRO_BEAR` | `67%` | `+4.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.49 | ⚪ **CASH** | **-0.33%** | `MACRO_BEAR` | `72%` | `+33.2 bps` | Tendência neutra (-0.33% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 02:45:51 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,333.26 | ⚪ **CASH** | **-1.24%** | `MACRO_BEAR` | `61%` | `+19.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,644.79 | ⚪ **CASH** | **-1.75%** | `MACRO_BEAR` | `67%` | `+5.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.46 | ⚪ **CASH** | **-0.31%** | `MACRO_BEAR` | `72%` | `+25.0 bps` | Tendência neutra (-0.31% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 02:30:40 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,330.40 | ⚪ **CASH** | **-1.24%** | `MACRO_BEAR` | `61%` | `+19.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,644.30 | ⚪ **CASH** | **-1.75%** | `MACRO_BEAR` | `67%` | `+5.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.45 | ⚪ **CASH** | **-0.31%** | `MACRO_BEAR` | `72%` | `+25.0 bps` | Tendência neutra (-0.31% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 02:15:36 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,318.13 | ⚪ **CASH** | **-1.24%** | `MACRO_BEAR` | `61%` | `+19.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,643.98 | ⚪ **CASH** | **-1.75%** | `MACRO_BEAR` | `67%` | `+5.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.54 | ⚪ **CASH** | **-0.30%** | `MACRO_BEAR` | `72%` | `+25.0 bps` | Tendência neutra (-0.30% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 02:00:57 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,268.24 | ⚪ **CASH** | **-1.25%** | `MACRO_BEAR` | `61%` | `+19.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,643.27 | ⚪ **CASH** | **-1.75%** | `MACRO_BEAR` | `67%` | `+5.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.52 | ⚪ **CASH** | **-0.30%** | `MACRO_BEAR` | `72%` | `+25.0 bps` | Tendência neutra (-0.30% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 01:45:52 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,240.97 | ⚪ **CASH** | **-1.23%** | `MACRO_BEAR` | `62%` | `+10.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,641.65 | ⚪ **CASH** | **-1.73%** | `MACRO_BEAR` | `67%` | `+2.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.40 | ⚪ **CASH** | **-0.29%** | `MACRO_BEAR` | `73%` | `+3.5 bps` | Tendência neutra (-0.29% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 01:30:52 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,193.65 | ⚪ **CASH** | **-1.24%** | `MACRO_BEAR` | `62%` | `+10.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,640.85 | ⚪ **CASH** | **-1.73%** | `MACRO_BEAR` | `67%` | `+2.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.43 | ⚪ **CASH** | **-0.29%** | `MACRO_BEAR` | `73%` | `+3.5 bps` | Tendência neutra (-0.29% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 01:15:49 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,230.00 | ⚪ **CASH** | **-1.23%** | `MACRO_BEAR` | `62%` | `+10.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,641.61 | ⚪ **CASH** | **-1.73%** | `MACRO_BEAR` | `67%` | `+2.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.37 | ⚪ **CASH** | **-0.29%** | `MACRO_BEAR` | `73%` | `+3.5 bps` | Tendência neutra (-0.29% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 01:00:57 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,242.16 | ⚪ **CASH** | **-1.23%** | `MACRO_BEAR` | `62%` | `+10.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,642.19 | ⚪ **CASH** | **-1.73%** | `MACRO_BEAR` | `67%` | `+2.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.26 | ⚪ **CASH** | **-0.29%** | `MACRO_BEAR` | `73%` | `+3.5 bps` | Tendência neutra (-0.29% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 00:45:46 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,211.20 | ⚪ **CASH** | **-1.22%** | `MACRO_BEAR` | `62%` | `+6.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,641.56 | ⚪ **CASH** | **-1.71%** | `MACRO_BEAR` | `67%` | `+2.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.23 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `73%` | `+16.0 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 00:30:55 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,208.91 | ⚪ **CASH** | **-1.22%** | `MACRO_BEAR` | `62%` | `+6.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,640.63 | ⚪ **CASH** | **-1.72%** | `MACRO_BEAR` | `67%` | `+2.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.20 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `73%` | `+16.0 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 00:15:43 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,285.67 | ⚪ **CASH** | **-1.22%** | `MACRO_BEAR` | `62%` | `+6.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,645.45 | ⚪ **CASH** | **-1.71%** | `MACRO_BEAR` | `67%` | `+2.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.37 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `73%` | `+16.0 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 00:00:55 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,316.00 | ⚪ **CASH** | **-1.22%** | `MACRO_BEAR` | `62%` | `+6.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,646.35 | ⚪ **CASH** | **-1.71%** | `MACRO_BEAR` | `67%` | `+2.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.46 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `73%` | `+16.0 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-28 23:45:32 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,371.80 | ⚪ **CASH** | **-1.20%** | `MACRO_BEAR` | `62%` | `+0.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,647.27 | ⚪ **CASH** | **-1.69%** | `MACRO_BEAR` | `67%` | `+8.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.57 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `73%` | `+5.5 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-28 23:30:56 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,379.52 | ⚪ **CASH** | **-1.20%** | `MACRO_BEAR` | `62%` | `+0.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,646.76 | ⚪ **CASH** | **-1.69%** | `MACRO_BEAR` | `67%` | `+8.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.59 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `73%` | `+5.5 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-28 23:15:46 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,447.05 | ⚪ **CASH** | **-1.20%** | `MACRO_BEAR` | `62%` | `+0.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,648.33 | ⚪ **CASH** | **-1.69%** | `MACRO_BEAR` | `67%` | `+8.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.66 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `73%` | `+5.5 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-28 23:00:52 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,431.14 | ⚪ **CASH** | **-1.20%** | `MACRO_BEAR` | `62%` | `+0.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,648.01 | ⚪ **CASH** | **-1.69%** | `MACRO_BEAR` | `67%` | `+8.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.66 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `73%` | `+5.5 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-28 22:45:50 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,362.85 | ⚪ **CASH** | **-1.19%** | `MACRO_BEAR` | `62%` | `+9.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,645.96 | ⚪ **CASH** | **-1.68%** | `MACRO_BEAR` | `67%` | `+10.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.52 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `73%` | `+3.5 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-28 22:30:54 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,391.80 | ⚪ **CASH** | **-1.19%** | `MACRO_BEAR` | `62%` | `+9.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,647.77 | ⚪ **CASH** | **-1.68%** | `MACRO_BEAR` | `67%` | `+10.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.57 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `73%` | `+3.5 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-28 22:15:41 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,311.99 | ⚪ **CASH** | **-1.20%** | `MACRO_BEAR` | `62%` | `+9.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,642.69 | ⚪ **CASH** | **-1.68%** | `MACRO_BEAR` | `67%` | `+10.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.32 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `73%` | `+3.5 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-28 22:00:52 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,358.00 | ⚪ **CASH** | **-1.19%** | `MACRO_BEAR` | `62%` | `+9.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,645.84 | ⚪ **CASH** | **-1.68%** | `MACRO_BEAR` | `67%` | `+10.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.37 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `73%` | `+3.5 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-28 21:45:42 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,221.28 | ⚪ **CASH** | **-1.19%** | `MACRO_BEAR` | `62%` | `+8.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,640.84 | ⚪ **CASH** | **-1.67%** | `MACRO_BEAR` | `67%` | `+6.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.22 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `73%` | `+11.4 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-28 21:30:51 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,244.97 | ⚪ **CASH** | **-1.18%** | `MACRO_BEAR` | `62%` | `+8.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,641.91 | ⚪ **CASH** | **-1.66%** | `MACRO_BEAR` | `67%` | `+6.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.17 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `73%` | `+11.4 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-28 21:15:41 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,298.91 | ⚪ **CASH** | **-1.18%** | `MACRO_BEAR` | `62%` | `+8.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,645.72 | ⚪ **CASH** | **-1.66%** | `MACRO_BEAR` | `67%` | `+6.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.30 | ⚪ **CASH** | **-0.18%** | `MACRO_BEAR` | `73%` | `+11.4 bps` | Tendência neutra (-0.18% dentro do buffer ±0.80%) |
