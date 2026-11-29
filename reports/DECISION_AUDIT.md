# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-11-29 12:45:35 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-11-29 12:45:35 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,833.60 | ⚪ **CASH** | **-1.39%** | `MACRO_BEAR` | `59%` | `-12.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,633.52 | ⚪ **CASH** | **-1.93%** | `MACRO_BEAR` | `66%` | `+3.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.43 | ⚪ **CASH** | **-0.53%** | `MACRO_BEAR` | `73%` | `+16.0 bps` | Tendência neutra (-0.53% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 12:30:55 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,804.95 | ⚪ **CASH** | **-1.39%** | `MACRO_BEAR` | `59%` | `-12.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,627.81 | ⚪ **CASH** | **-1.94%** | `MACRO_BEAR` | `66%` | `+3.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.35 | ⚪ **CASH** | **-0.53%** | `MACRO_BEAR` | `73%` | `+16.0 bps` | Tendência neutra (-0.53% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 12:15:49 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,036.61 | ⚪ **CASH** | **-1.38%** | `MACRO_BEAR` | `59%` | `-12.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,636.68 | ⚪ **CASH** | **-1.92%** | `MACRO_BEAR` | `66%` | `+3.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.53 | ⚪ **CASH** | **-0.52%** | `MACRO_BEAR` | `73%` | `+16.0 bps` | Tendência neutra (-0.52% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 12:00:51 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,057.20 | ⚪ **CASH** | **-1.38%** | `MACRO_BEAR` | `59%` | `-12.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,637.32 | ⚪ **CASH** | **-1.92%** | `MACRO_BEAR` | `66%` | `+3.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.44 | ⚪ **CASH** | **-0.53%** | `MACRO_BEAR` | `73%` | `+16.0 bps` | Tendência neutra (-0.53% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 11:45:41 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,000.00 | ⚪ **CASH** | **-1.38%** | `MACRO_BEAR` | `59%` | `+24.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,633.32 | ⚪ **CASH** | **-1.92%** | `MACRO_BEAR` | `66%` | `+27.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.38 | ⚪ **CASH** | **-0.52%** | `MACRO_BEAR` | `73%` | `+6.9 bps` | Tendência neutra (-0.52% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 11:30:47 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,910.50 | ⚪ **CASH** | **-1.38%** | `MACRO_BEAR` | `59%` | `+24.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,628.90 | ⚪ **CASH** | **-1.93%** | `MACRO_BEAR` | `66%` | `+27.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.04 | ⚪ **CASH** | **-0.54%** | `MACRO_BEAR` | `73%` | `+6.9 bps` | Tendência neutra (-0.54% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 11:15:47 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,718.86 | ⚪ **CASH** | **-1.39%** | `MACRO_BEAR` | `59%` | `+24.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,623.97 | ⚪ **CASH** | **-1.94%** | `MACRO_BEAR` | `66%` | `+27.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $69.74 | ⚪ **CASH** | **-0.55%** | `MACRO_BEAR` | `72%` | `+6.9 bps` | Tendência neutra (-0.55% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 11:00:55 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,618.00 | ⚪ **CASH** | **-1.39%** | `MACRO_BEAR` | `59%` | `+24.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,621.49 | ⚪ **CASH** | **-1.94%** | `MACRO_BEAR` | `66%` | `+27.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $69.65 | ⚪ **CASH** | **-0.55%** | `MACRO_BEAR` | `72%` | `+6.9 bps` | Tendência neutra (-0.55% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 10:45:45 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,429.49 | ⚪ **CASH** | **-1.37%** | `MACRO_BEAR` | `59%` | `+25.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,613.87 | ⚪ **CASH** | **-1.91%** | `MACRO_BEAR` | `66%` | `+25.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $69.44 | ⚪ **CASH** | **-0.51%** | `MACRO_BEAR` | `72%` | `+9.8 bps` | Tendência neutra (-0.51% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 10:30:48 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,402.00 | ⚪ **CASH** | **-1.37%** | `MACRO_BEAR` | `59%` | `+25.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,611.06 | ⚪ **CASH** | **-1.91%** | `MACRO_BEAR` | `66%` | `+25.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $69.34 | ⚪ **CASH** | **-0.52%** | `MACRO_BEAR` | `72%` | `+9.8 bps` | Tendência neutra (-0.52% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 10:15:48 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,629.61 | ⚪ **CASH** | **-1.36%** | `MACRO_BEAR` | `59%` | `+25.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,617.58 | ⚪ **CASH** | **-1.90%** | `MACRO_BEAR` | `66%` | `+25.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $69.51 | ⚪ **CASH** | **-0.51%** | `MACRO_BEAR` | `72%` | `+9.8 bps` | Tendência neutra (-0.51% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 10:00:50 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,631.56 | ⚪ **CASH** | **-1.36%** | `MACRO_BEAR` | `59%` | `+25.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,621.11 | ⚪ **CASH** | **-1.89%** | `MACRO_BEAR` | `66%` | `+25.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $69.63 | ⚪ **CASH** | **-0.50%** | `MACRO_BEAR` | `72%` | `+9.8 bps` | Tendência neutra (-0.50% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 09:45:39 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,486.80 | ⚪ **CASH** | **-1.33%** | `MACRO_BEAR` | `59%` | `+25.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,617.19 | ⚪ **CASH** | **-1.86%** | `MACRO_BEAR` | `66%` | `+31.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $69.50 | ⚪ **CASH** | **-0.46%** | `MACRO_BEAR` | `72%` | `+8.0 bps` | Tendência neutra (-0.46% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 09:30:51 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,743.48 | ⚪ **CASH** | **-1.32%** | `MACRO_BEAR` | `59%` | `+25.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,623.97 | ⚪ **CASH** | **-1.85%** | `MACRO_BEAR` | `66%` | `+31.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $69.80 | ⚪ **CASH** | **-0.45%** | `MACRO_BEAR` | `72%` | `+8.0 bps` | Tendência neutra (-0.45% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 09:15:46 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,799.73 | ⚪ **CASH** | **-1.32%** | `MACRO_BEAR` | `59%` | `+25.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,627.81 | ⚪ **CASH** | **-1.84%** | `MACRO_BEAR` | `66%` | `+31.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $69.96 | ⚪ **CASH** | **-0.44%** | `MACRO_BEAR` | `72%` | `+8.0 bps` | Tendência neutra (-0.44% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 09:00:50 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,716.62 | ⚪ **CASH** | **-1.32%** | `MACRO_BEAR` | `59%` | `+25.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,625.22 | ⚪ **CASH** | **-1.85%** | `MACRO_BEAR` | `66%` | `+31.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $69.81 | ⚪ **CASH** | **-0.45%** | `MACRO_BEAR` | `72%` | `+8.0 bps` | Tendência neutra (-0.45% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 08:45:45 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,790.01 | ⚪ **CASH** | **-1.29%** | `MACRO_BEAR` | `61%` | `+9.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,628.99 | ⚪ **CASH** | **-1.80%** | `MACRO_BEAR` | `67%` | `+5.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $69.98 | ⚪ **CASH** | **-0.40%** | `MACRO_BEAR` | `73%` | `+22.7 bps` | Tendência neutra (-0.40% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 08:30:42 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,861.35 | ⚪ **CASH** | **-1.28%** | `MACRO_BEAR` | `61%` | `+9.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,628.79 | ⚪ **CASH** | **-1.80%** | `MACRO_BEAR` | `67%` | `+5.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.05 | ⚪ **CASH** | **-0.40%** | `MACRO_BEAR` | `72%` | `+22.7 bps` | Tendência neutra (-0.40% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 08:15:37 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,328.90 | ⚪ **CASH** | **-1.26%** | `MACRO_BEAR` | `61%` | `+9.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,646.91 | ⚪ **CASH** | **-1.77%** | `MACRO_BEAR` | `66%` | `+5.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.85 | ⚪ **CASH** | **-0.37%** | `MACRO_BEAR` | `72%` | `+22.7 bps` | Tendência neutra (-0.37% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 08:00:59 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,340.94 | ⚪ **CASH** | **-1.26%** | `MACRO_BEAR` | `61%` | `+9.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,647.34 | ⚪ **CASH** | **-1.77%** | `MACRO_BEAR` | `66%` | `+5.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.70 | ⚪ **CASH** | **-0.37%** | `MACRO_BEAR` | `72%` | `+22.7 bps` | Tendência neutra (-0.37% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 07:45:40 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,508.69 | ⚪ **CASH** | **-1.25%** | `MACRO_BEAR` | `61%` | `+3.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,652.30 | ⚪ **CASH** | **-1.76%** | `MACRO_BEAR` | `67%` | `+3.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.94 | ⚪ **CASH** | **-0.36%** | `MACRO_BEAR` | `73%` | `+23.3 bps` | Tendência neutra (-0.36% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 07:30:49 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,618.76 | ⚪ **CASH** | **-1.24%** | `MACRO_BEAR` | `61%` | `+3.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,655.20 | ⚪ **CASH** | **-1.76%** | `MACRO_BEAR` | `67%` | `+3.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.19 | ⚪ **CASH** | **-0.35%** | `MACRO_BEAR` | `73%` | `+23.3 bps` | Tendência neutra (-0.35% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 07:15:47 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,533.04 | ⚪ **CASH** | **-1.25%** | `MACRO_BEAR` | `61%` | `+3.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,650.75 | ⚪ **CASH** | **-1.77%** | `MACRO_BEAR` | `67%` | `+3.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.85 | ⚪ **CASH** | **-0.36%** | `MACRO_BEAR` | `73%` | `+23.3 bps` | Tendência neutra (-0.36% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 07:01:02 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,427.04 | ⚪ **CASH** | **-1.25%** | `MACRO_BEAR` | `61%` | `+3.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,647.85 | ⚪ **CASH** | **-1.77%** | `MACRO_BEAR` | `67%` | `+3.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.67 | ⚪ **CASH** | **-0.37%** | `MACRO_BEAR` | `73%` | `+23.3 bps` | Tendência neutra (-0.37% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 06:45:37 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,497.43 | ⚪ **CASH** | **-1.25%** | `MACRO_BEAR` | `61%` | `+8.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,650.27 | ⚪ **CASH** | **-1.77%** | `MACRO_BEAR` | `67%` | `+1.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.86 | ⚪ **CASH** | **-0.35%** | `MACRO_BEAR` | `72%` | `+24.2 bps` | Tendência neutra (-0.35% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 06:30:50 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,516.97 | ⚪ **CASH** | **-1.25%** | `MACRO_BEAR` | `61%` | `+8.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,652.82 | ⚪ **CASH** | **-1.76%** | `MACRO_BEAR` | `67%` | `+1.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.91 | ⚪ **CASH** | **-0.35%** | `MACRO_BEAR` | `72%` | `+24.2 bps` | Tendência neutra (-0.35% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 06:15:46 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,523.68 | ⚪ **CASH** | **-1.25%** | `MACRO_BEAR` | `61%` | `+8.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,651.71 | ⚪ **CASH** | **-1.76%** | `MACRO_BEAR` | `67%` | `+1.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.86 | ⚪ **CASH** | **-0.35%** | `MACRO_BEAR` | `72%` | `+24.2 bps` | Tendência neutra (-0.35% dentro do buffer ±0.80%) |

---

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
