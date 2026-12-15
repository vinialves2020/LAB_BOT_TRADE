# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-15 15:30:58 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-15 15:30:58 UTC` | Patrimônio: **$989.78 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,894.04 | ⚪ **CASH** | **-2.70%** | `MACRO_BEAR` | `66%` | `+43.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,381.45 | 🟠 **HOLD SHORT** | **-2.24%** | `MACRO_BEAR` | `67%` | `+2.3 bps` | Posição SHORT ativa há 16.5h (PnL: -0.61% · Stop ATR: $1,428.99 · MACRO_BEAR) |
| **SOLUSDT** | $55.25 | ⚪ **CASH** | **-3.02%** | `MACRO_BEAR` | `64%` | `+5.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 15:15:49 UTC` | Patrimônio: **$990.47 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,688.14 | ⚪ **CASH** | **-2.71%** | `MACRO_BEAR` | `66%` | `+43.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,373.45 | 🟠 **HOLD SHORT** | **-2.25%** | `MACRO_BEAR` | `67%` | `+2.3 bps` | Posição SHORT ativa há 16.2h (PnL: -0.03% · Stop ATR: $1,428.99 · MACRO_BEAR) |
| **SOLUSDT** | $54.93 | ⚪ **CASH** | **-3.04%** | `MACRO_BEAR` | `65%` | `+5.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 15:00:52 UTC` | Patrimônio: **$988.95 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,100.01 | ⚪ **CASH** | **-2.69%** | `MACRO_BEAR` | `66%` | `+43.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,391.09 | 🟠 **HOLD SHORT** | **-2.22%** | `MACRO_BEAR` | `67%` | `+2.3 bps` | Posição SHORT ativa há 16.0h (PnL: -1.32% · Stop ATR: $1,427.52 · MACRO_BEAR) |
| **SOLUSDT** | $55.72 | ⚪ **CASH** | **-3.00%** | `MACRO_BEAR` | `64%` | `+5.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 14:45:53 UTC` | Patrimônio: **$989.08 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,077.89 | ⚪ **CASH** | **-2.65%** | `MACRO_BEAR` | `66%` | `+2.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,389.58 | 🟠 **HOLD SHORT** | **-2.18%** | `MACRO_BEAR` | `67%` | `+17.2 bps` | Posição SHORT ativa há 15.7h (PnL: -1.21% · Stop ATR: $1,427.95 · MACRO_BEAR) |
| **SOLUSDT** | $55.81 | ⚪ **CASH** | **-2.99%** | `MACRO_BEAR` | `64%` | `+14.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 14:30:48 UTC` | Patrimônio: **$989.03 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,213.65 | ⚪ **CASH** | **-2.64%** | `MACRO_BEAR` | `66%` | `+2.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,390.24 | 🟠 **HOLD SHORT** | **-2.18%** | `MACRO_BEAR` | `67%` | `+17.2 bps` | Posição SHORT ativa há 15.5h (PnL: -1.25% · Stop ATR: $1,427.80 · MACRO_BEAR) |
| **SOLUSDT** | $55.87 | ⚪ **CASH** | **-2.99%** | `MACRO_BEAR` | `64%` | `+14.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 14:15:50 UTC` | Patrimônio: **$988.94 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,414.97 | ⚪ **CASH** | **-2.63%** | `MACRO_BEAR` | `65%` | `+2.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,391.28 | 🟠 **HOLD SHORT** | **-2.18%** | `MACRO_BEAR` | `67%` | `+17.2 bps` | Posição SHORT ativa há 15.2h (PnL: -1.33% · Stop ATR: $1,427.80 · MACRO_BEAR) |
| **SOLUSDT** | $56.02 | ⚪ **CASH** | **-2.98%** | `MACRO_BEAR` | `64%` | `+14.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 14:01:02 UTC` | Patrimônio: **$988.47 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,750.78 | ⚪ **CASH** | **-2.61%** | `MACRO_BEAR` | `65%` | `+2.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,396.75 | 🟠 **HOLD SHORT** | **-2.17%** | `MACRO_BEAR` | `67%` | `+17.2 bps` | Posição SHORT ativa há 15.0h (PnL: -1.73% · Stop ATR: $1,427.01 · MACRO_BEAR) |
| **SOLUSDT** | $56.23 | ⚪ **CASH** | **-2.97%** | `MACRO_BEAR` | `64%` | `+14.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 13:45:50 UTC` | Patrimônio: **$988.37 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,806.74 | ⚪ **CASH** | **-2.61%** | `MACRO_BEAR` | `67%` | `+9.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,397.91 | 🟠 **HOLD SHORT** | **-2.14%** | `MACRO_BEAR` | `68%` | `+24.6 bps` | Posição SHORT ativa há 14.7h (PnL: -1.81% · Stop ATR: $1,427.45 · MACRO_BEAR) |
| **SOLUSDT** | $56.23 | ⚪ **CASH** | **-2.99%** | `MACRO_BEAR` | `65%` | `+17.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 13:30:46 UTC` | Patrimônio: **$988.36 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,713.29 | ⚪ **CASH** | **-2.62%** | `MACRO_BEAR` | `67%` | `+9.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,398.02 | 🟠 **HOLD SHORT** | **-2.14%** | `MACRO_BEAR` | `68%` | `+24.6 bps` | Posição SHORT ativa há 14.5h (PnL: -1.82% · Stop ATR: $1,427.39 · MACRO_BEAR) |
| **SOLUSDT** | $56.17 | ⚪ **CASH** | **-2.99%** | `MACRO_BEAR` | `65%` | `+17.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 13:15:50 UTC` | Patrimônio: **$987.90 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,820.19 | ⚪ **CASH** | **-2.61%** | `MACRO_BEAR` | `67%` | `+9.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,403.33 | 🟠 **HOLD SHORT** | **-2.13%** | `MACRO_BEAR` | `68%` | `+24.6 bps` | Posição SHORT ativa há 14.2h (PnL: -2.21% · Stop ATR: $1,426.80 · MACRO_BEAR) |
| **SOLUSDT** | $56.36 | ⚪ **CASH** | **-2.98%** | `MACRO_BEAR` | `65%` | `+17.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 13:00:58 UTC` | Patrimônio: **$988.00 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,879.47 | ⚪ **CASH** | **-2.61%** | `MACRO_BEAR` | `67%` | `+9.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,402.24 | 🟠 **HOLD SHORT** | **-2.13%** | `MACRO_BEAR` | `68%` | `+24.6 bps` | Posição SHORT ativa há 14.0h (PnL: -2.13% · Stop ATR: $1,426.54 · MACRO_BEAR) |
| **SOLUSDT** | $56.30 | ⚪ **CASH** | **-2.99%** | `MACRO_BEAR` | `65%` | `+17.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 12:45:39 UTC` | Patrimônio: **$988.01 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,839.62 | ⚪ **CASH** | **-2.62%** | `MACRO_BEAR` | `66%` | `+2.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,402.13 | 🟠 **HOLD SHORT** | **-2.11%** | `MACRO_BEAR` | `68%` | `-23.3 bps` | Posição SHORT ativa há 13.7h (PnL: -2.12% · Stop ATR: $1,427.04 · MACRO_BEAR) |
| **SOLUSDT** | $56.42 | ⚪ **CASH** | **-3.00%** | `MACRO_BEAR` | `65%` | `-42.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 12:30:58 UTC` | Patrimônio: **$988.70 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,581.88 | ⚪ **CASH** | **-2.63%** | `MACRO_BEAR` | `66%` | `+2.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,394.02 | 🟠 **HOLD SHORT** | **-2.13%** | `MACRO_BEAR` | `68%` | `-23.3 bps` | Posição SHORT ativa há 13.5h (PnL: -1.53% · Stop ATR: $1,425.81 · MACRO_BEAR) |
| **SOLUSDT** | $55.96 | ⚪ **CASH** | **-3.03%** | `MACRO_BEAR` | `64%` | `-42.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 12:15:50 UTC` | Patrimônio: **$988.94 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,516.39 | ⚪ **CASH** | **-2.64%** | `MACRO_BEAR` | `66%` | `+2.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,391.30 | 🟠 **HOLD SHORT** | **-2.13%** | `MACRO_BEAR` | `68%` | `-23.3 bps` | Posição SHORT ativa há 13.2h (PnL: -1.33% · Stop ATR: $1,425.53 · MACRO_BEAR) |
| **SOLUSDT** | $55.89 | ⚪ **CASH** | **-3.03%** | `MACRO_BEAR` | `64%` | `-42.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 12:00:58 UTC` | Patrimônio: **$989.05 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,471.65 | ⚪ **CASH** | **-2.64%** | `MACRO_BEAR` | `66%` | `+2.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,390.00 | 🟠 **HOLD SHORT** | **-2.14%** | `MACRO_BEAR` | `68%` | `-23.3 bps` | Posição SHORT ativa há 13.0h (PnL: -1.24% · Stop ATR: $1,425.35 · MACRO_BEAR) |
| **SOLUSDT** | $55.79 | ⚪ **CASH** | **-3.04%** | `MACRO_BEAR` | `64%` | `-42.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 11:45:42 UTC` | Patrimônio: **$989.05 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,489.99 | ⚪ **CASH** | **-2.61%** | `MACRO_BEAR` | `66%` | `-8.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,389.93 | 🟠 **HOLD SHORT** | **-2.09%** | `MACRO_BEAR` | `68%` | `-34.1 bps` | Posição SHORT ativa há 12.7h (PnL: -1.23% · Stop ATR: $1,425.71 · MACRO_BEAR) |
| **SOLUSDT** | $55.88 | ⚪ **CASH** | **-3.02%** | `MACRO_BEAR` | `64%` | `-40.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 11:30:45 UTC` | Patrimônio: **$989.54 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,353.27 | ⚪ **CASH** | **-2.62%** | `MACRO_BEAR` | `66%` | `-8.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,384.23 | 🟠 **HOLD SHORT** | **-2.10%** | `MACRO_BEAR` | `68%` | `-34.1 bps` | Posição SHORT ativa há 12.5h (PnL: -0.82% · Stop ATR: $1,425.71 · MACRO_BEAR) |
| **SOLUSDT** | $55.72 | ⚪ **CASH** | **-3.03%** | `MACRO_BEAR` | `64%` | `-40.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 11:15:49 UTC` | Patrimônio: **$989.36 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,430.74 | ⚪ **CASH** | **-2.62%** | `MACRO_BEAR` | `66%` | `-8.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,386.41 | 🟠 **HOLD SHORT** | **-2.09%** | `MACRO_BEAR` | `68%` | `-34.1 bps` | Posição SHORT ativa há 12.2h (PnL: -0.98% · Stop ATR: $1,425.46 · MACRO_BEAR) |
| **SOLUSDT** | $55.80 | ⚪ **CASH** | **-3.03%** | `MACRO_BEAR` | `64%` | `-40.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 11:00:59 UTC` | Patrimônio: **$989.14 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,439.95 | ⚪ **CASH** | **-2.62%** | `MACRO_BEAR` | `66%` | `-8.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,388.93 | 🟠 **HOLD SHORT** | **-2.09%** | `MACRO_BEAR` | `68%` | `-34.1 bps` | Posição SHORT ativa há 12.0h (PnL: -1.16% · Stop ATR: $1,425.28 · MACRO_BEAR) |
| **SOLUSDT** | $55.88 | ⚪ **CASH** | **-3.02%** | `MACRO_BEAR` | `64%` | `-40.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 10:45:54 UTC` | Patrimônio: **$989.32 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,345.00 | ⚪ **CASH** | **-2.59%** | `MACRO_BEAR` | `66%` | `+0.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,386.84 | 🟠 **HOLD SHORT** | **-2.04%** | `MACRO_BEAR` | `68%` | `-10.4 bps` | Posição SHORT ativa há 11.7h (PnL: -1.01% · Stop ATR: $1,425.33 · MACRO_BEAR) |
| **SOLUSDT** | $55.68 | ⚪ **CASH** | **-3.02%** | `MACRO_BEAR` | `64%` | `-35.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 10:30:47 UTC` | Patrimônio: **$989.44 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,264.11 | ⚪ **CASH** | **-2.60%** | `MACRO_BEAR` | `66%` | `+0.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,385.38 | 🟠 **HOLD SHORT** | **-2.04%** | `MACRO_BEAR` | `68%` | `-10.4 bps` | Posição SHORT ativa há 11.5h (PnL: -0.90% · Stop ATR: $1,425.33 · MACRO_BEAR) |
| **SOLUSDT** | $55.56 | ⚪ **CASH** | **-3.03%** | `MACRO_BEAR` | `64%` | `-35.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 10:15:41 UTC` | Patrimônio: **$990.00 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,056.40 | ⚪ **CASH** | **-2.61%** | `MACRO_BEAR` | `66%` | `+0.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,378.85 | 🟠 **HOLD SHORT** | **-2.05%** | `MACRO_BEAR` | `68%` | `-10.4 bps` | Posição SHORT ativa há 11.2h (PnL: -0.43% · Stop ATR: $1,424.76 · MACRO_BEAR) |
| **SOLUSDT** | $55.46 | ⚪ **CASH** | **-3.04%** | `MACRO_BEAR` | `64%` | `-35.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 10:00:54 UTC` | Patrimônio: **$990.31 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,967.22 | ⚪ **CASH** | **-2.61%** | `MACRO_BEAR` | `66%` | `+0.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,375.28 | 🟠 **HOLD SHORT** | **-2.06%** | `MACRO_BEAR` | `68%` | `-10.4 bps` | Posição SHORT ativa há 11.0h (PnL: -0.17% · Stop ATR: $1,424.26 · MACRO_BEAR) |
| **SOLUSDT** | $55.53 | ⚪ **CASH** | **-3.03%** | `MACRO_BEAR` | `64%` | `-35.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 09:45:48 UTC` | Patrimônio: **$990.68 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,749.55 | ⚪ **CASH** | **-2.57%** | `MACRO_BEAR` | `66%` | `+26.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,370.93 | 🟠 **HOLD SHORT** | **-1.98%** | `MACRO_BEAR` | `68%` | `+110.0 bps` | Posição SHORT ativa há 10.7h (PnL: +0.15% · Stop ATR: $1,424.37 · MACRO_BEAR) |
| **SOLUSDT** | $55.60 | ⚪ **CASH** | **-3.01%** | `MACRO_BEAR` | `64%` | `-6.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 09:30:57 UTC` | Patrimônio: **$990.43 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,715.52 | ⚪ **CASH** | **-2.57%** | `MACRO_BEAR` | `66%` | `+26.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,373.83 | 🟠 **HOLD SHORT** | **-1.98%** | `MACRO_BEAR` | `68%` | `+110.0 bps` | Posição SHORT ativa há 10.5h (PnL: -0.06% · Stop ATR: $1,424.36 · MACRO_BEAR) |
| **SOLUSDT** | $55.71 | ⚪ **CASH** | **-3.00%** | `MACRO_BEAR` | `64%` | `-6.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 09:15:47 UTC` | Patrimônio: **$990.23 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,753.59 | ⚪ **CASH** | **-2.57%** | `MACRO_BEAR` | `66%` | `+26.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,376.23 | 🟠 **HOLD SHORT** | **-1.97%** | `MACRO_BEAR` | `68%` | `+110.0 bps` | Posição SHORT ativa há 10.2h (PnL: -0.23% · Stop ATR: $1,424.36 · MACRO_BEAR) |
| **SOLUSDT** | $55.81 | ⚪ **CASH** | **-3.00%** | `MACRO_BEAR` | `64%` | `-6.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 09:00:53 UTC` | Patrimônio: **$990.60 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,699.97 | ⚪ **CASH** | **-2.57%** | `MACRO_BEAR` | `66%` | `+26.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,371.86 | 🟠 **HOLD SHORT** | **-1.98%** | `MACRO_BEAR` | `68%` | `+110.0 bps` | Posição SHORT ativa há 10.0h (PnL: +0.08% · Stop ATR: $1,423.95 · MACRO_BEAR) |
| **SOLUSDT** | $55.63 | ⚪ **CASH** | **-3.01%** | `MACRO_BEAR` | `64%` | `-6.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 08:45:38 UTC` | Patrimônio: **$991.14 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,390.91 | ⚪ **CASH** | **-2.51%** | `MACRO_BEAR` | `65%` | `+85.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,365.60 | 🟠 **HOLD SHORT** | **-1.89%** | `MACRO_BEAR` | `68%` | `+129.8 bps` | Posição SHORT ativa há 9.7h (PnL: +0.54% · Stop ATR: $1,423.96 · MACRO_BEAR) |
| **SOLUSDT** | $55.16 | ⚪ **CASH** | **-3.00%** | `MACRO_BEAR` | `64%` | `+24.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 08:30:46 UTC` | Patrimônio: **$991.64 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,005.88 | ⚪ **CASH** | **-2.53%** | `MACRO_BEAR` | `65%` | `+85.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,359.76 | 🟠 **HOLD SHORT** | **-1.90%** | `MACRO_BEAR` | `68%` | `+129.8 bps` | Posição SHORT ativa há 9.5h (PnL: +0.97% · Stop ATR: $1,423.65 · MACRO_BEAR) |
| **SOLUSDT** | $54.97 | ⚪ **CASH** | **-3.01%** | `MACRO_BEAR` | `64%` | `+24.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 08:15:43 UTC` | Patrimônio: **$991.10 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,099.58 | ⚪ **CASH** | **-2.53%** | `MACRO_BEAR` | `65%` | `+85.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,366.01 | 🟠 **HOLD SHORT** | **-1.89%** | `MACRO_BEAR` | `68%` | `+129.8 bps` | Posição SHORT ativa há 9.2h (PnL: +0.51% · Stop ATR: $1,422.68 · MACRO_BEAR) |
| **SOLUSDT** | $55.13 | ⚪ **CASH** | **-3.00%** | `MACRO_BEAR` | `64%` | `+24.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 08:00:55 UTC` | Patrimônio: **$991.29 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,110.25 | ⚪ **CASH** | **-2.53%** | `MACRO_BEAR` | `65%` | `+85.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,363.81 | 🟠 **HOLD SHORT** | **-1.90%** | `MACRO_BEAR` | `68%` | `+129.8 bps` | Posição SHORT ativa há 9.0h (PnL: +0.67% · Stop ATR: $1,422.59 · MACRO_BEAR) |
| **SOLUSDT** | $55.07 | ⚪ **CASH** | **-3.01%** | `MACRO_BEAR` | `64%` | `+24.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 07:45:43 UTC` | Patrimônio: **$990.77 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,346.01 | ⚪ **CASH** | **-2.40%** | `MACRO_BEAR` | `66%` | `+83.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,369.92 | 🟠 **HOLD SHORT** | **-1.77%** | `MACRO_BEAR` | `68%` | `+123.7 bps` | Posição SHORT ativa há 8.7h (PnL: +0.23% · Stop ATR: $1,422.93 · MACRO_BEAR) |
| **SOLUSDT** | $55.22 | ⚪ **CASH** | **-2.95%** | `MACRO_BEAR` | `64%` | `-15.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 07:30:38 UTC` | Patrimônio: **$990.81 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,228.98 | ⚪ **CASH** | **-2.40%** | `MACRO_BEAR` | `66%` | `+83.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,369.41 | 🟠 **HOLD SHORT** | **-1.77%** | `MACRO_BEAR` | `68%` | `+123.7 bps` | Posição SHORT ativa há 8.5h (PnL: +0.26% · Stop ATR: $1,422.86 · MACRO_BEAR) |
| **SOLUSDT** | $55.26 | ⚪ **CASH** | **-2.95%** | `MACRO_BEAR` | `64%` | `-15.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 07:15:48 UTC` | Patrimônio: **$990.99 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,226.26 | ⚪ **CASH** | **-2.40%** | `MACRO_BEAR` | `66%` | `+83.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,367.35 | 🟠 **HOLD SHORT** | **-1.77%** | `MACRO_BEAR` | `68%` | `+123.7 bps` | Posição SHORT ativa há 8.2h (PnL: +0.41% · Stop ATR: $1,422.80 · MACRO_BEAR) |
| **SOLUSDT** | $55.34 | ⚪ **CASH** | **-2.95%** | `MACRO_BEAR` | `64%` | `-15.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 07:00:53 UTC` | Patrimônio: **$991.89 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,721.26 | ⚪ **CASH** | **-2.43%** | `MACRO_BEAR` | `65%` | `+83.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,356.81 | 🟠 **HOLD SHORT** | **-1.80%** | `MACRO_BEAR` | `68%` | `+123.7 bps` | Posição SHORT ativa há 8.0h (PnL: +1.18% · Stop ATR: $1,421.83 · MACRO_BEAR) |
| **SOLUSDT** | $54.85 | ⚪ **CASH** | **-2.97%** | `MACRO_BEAR` | `64%` | `-15.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 06:45:42 UTC` | Patrimônio: **$991.63 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,809.79 | ⚪ **CASH** | **-2.28%** | `MACRO_BEAR` | `65%` | `+58.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,359.86 | 🟠 **HOLD SHORT** | **-1.65%** | `MACRO_BEAR` | `68%` | `+99.5 bps` | Posição SHORT ativa há 7.7h (PnL: +0.96% · Stop ATR: $1,425.35 · MACRO_BEAR) |
| **SOLUSDT** | $54.91 | ⚪ **CASH** | **-2.90%** | `MACRO_BEAR` | `64%` | `+2.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
