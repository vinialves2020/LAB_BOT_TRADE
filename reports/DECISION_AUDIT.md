# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-11-29 18:15:51 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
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

---

### 🕒 Ciclo `2026-11-29 16:00:57 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,954.63 | ⚪ **CASH** | **-1.26%** | `MACRO_BEAR` | `60%` | `+10.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,658.99 | ⚪ **CASH** | **-1.82%** | `MACRO_BEAR` | `67%` | `+6.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.04 | ⚪ **CASH** | **-0.33%** | `MACRO_BEAR` | `74%` | `+37.9 bps` | Tendência neutra (-0.33% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 15:45:47 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,984.72 | ⚪ **CASH** | **-1.29%** | `MACRO_BEAR` | `60%` | `+8.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,661.38 | ⚪ **CASH** | **-1.84%** | `MACRO_BEAR` | `67%` | `+10.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.17 | ⚪ **CASH** | **-0.37%** | `MACRO_BEAR` | `74%` | `+34.7 bps` | Tendência neutra (-0.37% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 15:30:44 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,922.59 | ⚪ **CASH** | **-1.30%** | `MACRO_BEAR` | `60%` | `+8.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,658.88 | ⚪ **CASH** | **-1.85%** | `MACRO_BEAR` | `67%` | `+10.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.01 | ⚪ **CASH** | **-0.38%** | `MACRO_BEAR` | `74%` | `+34.7 bps` | Tendência neutra (-0.38% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 15:15:51 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,878.04 | ⚪ **CASH** | **-1.30%** | `MACRO_BEAR` | `60%` | `+8.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,657.17 | ⚪ **CASH** | **-1.85%** | `MACRO_BEAR` | `67%` | `+10.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.98 | ⚪ **CASH** | **-0.38%** | `MACRO_BEAR` | `74%` | `+34.7 bps` | Tendência neutra (-0.38% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 15:00:55 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,900.49 | ⚪ **CASH** | **-1.30%** | `MACRO_BEAR` | `60%` | `+8.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,657.05 | ⚪ **CASH** | **-1.85%** | `MACRO_BEAR` | `67%` | `+10.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.91 | ⚪ **CASH** | **-0.38%** | `MACRO_BEAR` | `74%` | `+34.7 bps` | Tendência neutra (-0.38% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 14:45:48 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,030.28 | ⚪ **CASH** | **-1.32%** | `MACRO_BEAR` | `60%` | `-1.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,662.32 | ⚪ **CASH** | **-1.87%** | `MACRO_BEAR` | `67%` | `+3.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $72.09 | ⚪ **CASH** | **-0.42%** | `MACRO_BEAR` | `74%` | `+35.1 bps` | Tendência neutra (-0.42% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 14:30:54 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,641.43 | ⚪ **CASH** | **-1.34%** | `MACRO_BEAR` | `60%` | `-1.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,651.26 | ⚪ **CASH** | **-1.89%** | `MACRO_BEAR` | `67%` | `+3.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.64 | ⚪ **CASH** | **-0.44%** | `MACRO_BEAR` | `74%` | `+35.1 bps` | Tendência neutra (-0.44% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 14:15:52 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,626.56 | ⚪ **CASH** | **-1.34%** | `MACRO_BEAR` | `60%` | `-1.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,653.47 | ⚪ **CASH** | **-1.88%** | `MACRO_BEAR` | `67%` | `+3.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.65 | ⚪ **CASH** | **-0.44%** | `MACRO_BEAR` | `74%` | `+35.1 bps` | Tendência neutra (-0.44% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 14:00:45 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,625.14 | ⚪ **CASH** | **-1.34%** | `MACRO_BEAR` | `60%` | `-1.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,651.82 | ⚪ **CASH** | **-1.89%** | `MACRO_BEAR` | `67%` | `+3.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.55 | ⚪ **CASH** | **-0.45%** | `MACRO_BEAR` | `74%` | `+35.1 bps` | Tendência neutra (-0.45% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 13:45:37 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,547.47 | ⚪ **CASH** | **-1.37%** | `MACRO_BEAR` | `60%` | `-5.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,653.08 | ⚪ **CASH** | **-1.91%** | `MACRO_BEAR` | `67%` | `+9.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.43 | ⚪ **CASH** | **-0.49%** | `MACRO_BEAR` | `74%` | `+21.0 bps` | Tendência neutra (-0.49% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 13:30:51 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,901.51 | ⚪ **CASH** | **-1.35%** | `MACRO_BEAR` | `61%` | `-5.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,657.54 | ⚪ **CASH** | **-1.90%** | `MACRO_BEAR` | `67%` | `+9.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $71.81 | ⚪ **CASH** | **-0.47%** | `MACRO_BEAR` | `74%` | `+21.0 bps` | Tendência neutra (-0.47% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 13:15:48 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,904.42 | ⚪ **CASH** | **-1.40%** | `MACRO_BEAR` | `59%` | `-5.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,633.27 | ⚪ **CASH** | **-1.94%** | `MACRO_BEAR` | `66%` | `+9.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.61 | ⚪ **CASH** | **-0.52%** | `MACRO_BEAR` | `73%` | `+21.0 bps` | Tendência neutra (-0.52% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-11-29 13:00:54 UTC` | Patrimônio: **$974.54 USDT** (Caixa: `$974.54`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $58,975.77 | ⚪ **CASH** | **-1.40%** | `MACRO_BEAR` | `59%` | `-5.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,635.05 | ⚪ **CASH** | **-1.94%** | `MACRO_BEAR` | `66%` | `+9.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $70.66 | ⚪ **CASH** | **-0.52%** | `MACRO_BEAR` | `73%` | `+21.0 bps` | Tendência neutra (-0.52% dentro do buffer ±0.80%) |

---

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
