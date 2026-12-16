# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-16 07:45:51 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-16 07:45:51 UTC` | Patrimônio: **$988.49 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,521.07 | ⚪ **CASH** | **-3.10%** | `MACRO_BEAR` | `64%` | `+39.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,396.50 | 🟠 **HOLD SHORT** | **-2.33%** | `MACRO_BEAR` | `66%` | `+19.0 bps` | Posição SHORT ativa há 32.7h (PnL: -1.71% · Stop ATR: $1,436.84 · MACRO_BEAR) |
| **SOLUSDT** | $55.69 | ⚪ **CASH** | **-2.99%** | `MACRO_BEAR` | `62%` | `-13.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 07:30:47 UTC` | Patrimônio: **$988.94 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,177.77 | ⚪ **CASH** | **-3.13%** | `MACRO_BEAR` | `64%` | `+39.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,391.31 | 🟠 **HOLD SHORT** | **-2.34%** | `MACRO_BEAR` | `66%` | `+19.0 bps` | Posição SHORT ativa há 32.5h (PnL: -1.33% · Stop ATR: $1,436.69 · MACRO_BEAR) |
| **SOLUSDT** | $55.32 | ⚪ **CASH** | **-3.01%** | `MACRO_BEAR` | `62%` | `-13.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 07:15:54 UTC` | Patrimônio: **$989.26 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,007.68 | ⚪ **CASH** | **-3.14%** | `MACRO_BEAR` | `64%` | `+39.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,387.50 | 🟠 **HOLD SHORT** | **-2.35%** | `MACRO_BEAR` | `66%` | `+19.0 bps` | Posição SHORT ativa há 32.2h (PnL: -1.06% · Stop ATR: $1,436.45 · MACRO_BEAR) |
| **SOLUSDT** | $55.01 | ⚪ **CASH** | **-3.03%** | `MACRO_BEAR` | `62%` | `-13.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 07:00:44 UTC` | Patrimônio: **$988.93 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,368.29 | ⚪ **CASH** | **-3.11%** | `MACRO_BEAR` | `64%` | `+39.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,391.33 | 🟠 **HOLD SHORT** | **-2.34%** | `MACRO_BEAR` | `66%` | `+19.0 bps` | Posição SHORT ativa há 32.0h (PnL: -1.33% · Stop ATR: $1,435.79 · MACRO_BEAR) |
| **SOLUSDT** | $55.32 | ⚪ **CASH** | **-3.01%** | `MACRO_BEAR` | `62%` | `-13.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 06:45:46 UTC` | Patrimônio: **$988.83 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,424.79 | ⚪ **CASH** | **-3.07%** | `MACRO_BEAR` | `65%` | `+45.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,392.48 | 🟠 **HOLD SHORT** | **-2.33%** | `MACRO_BEAR` | `67%` | `+18.2 bps` | Posição SHORT ativa há 31.7h (PnL: -1.42% · Stop ATR: $1,436.52 · MACRO_BEAR) |
| **SOLUSDT** | $55.29 | ⚪ **CASH** | **-3.01%** | `MACRO_BEAR` | `62%` | `-1.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 06:30:57 UTC` | Patrimônio: **$988.50 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,452.90 | ⚪ **CASH** | **-3.07%** | `MACRO_BEAR` | `65%` | `+45.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,396.34 | 🟠 **HOLD SHORT** | **-2.32%** | `MACRO_BEAR` | `67%` | `+18.2 bps` | Posição SHORT ativa há 31.5h (PnL: -1.70% · Stop ATR: $1,436.20 · MACRO_BEAR) |
| **SOLUSDT** | $55.45 | ⚪ **CASH** | **-3.00%** | `MACRO_BEAR` | `62%` | `-1.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 06:15:49 UTC` | Patrimônio: **$987.88 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,692.91 | ⚪ **CASH** | **-3.06%** | `MACRO_BEAR` | `65%` | `+45.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,403.65 | 🟠 **HOLD SHORT** | **-2.31%** | `MACRO_BEAR` | `67%` | `+18.2 bps` | Posição SHORT ativa há 31.2h (PnL: -2.23% · Stop ATR: $1,435.64 · MACRO_BEAR) |
| **SOLUSDT** | $55.62 | ⚪ **CASH** | **-3.00%** | `MACRO_BEAR` | `62%` | `-1.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 06:00:53 UTC` | Patrimônio: **$987.80 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,723.25 | ⚪ **CASH** | **-3.06%** | `MACRO_BEAR` | `65%` | `+45.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,404.50 | 🟠 **HOLD SHORT** | **-2.31%** | `MACRO_BEAR` | `67%` | `+18.2 bps` | Posição SHORT ativa há 31.0h (PnL: -2.29% · Stop ATR: $1,435.51 · MACRO_BEAR) |
| **SOLUSDT** | $55.72 | ⚪ **CASH** | **-2.99%** | `MACRO_BEAR` | `62%` | `-1.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 05:45:45 UTC` | Patrimônio: **$987.38 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,914.16 | ⚪ **CASH** | **-3.03%** | `MACRO_BEAR` | `64%` | `+49.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,409.40 | 🟠 **HOLD SHORT** | **-2.31%** | `MACRO_BEAR` | `67%` | `+28.9 bps` | Posição SHORT ativa há 30.7h (PnL: -2.65% · Stop ATR: $1,435.79 · MACRO_BEAR) |
| **SOLUSDT** | $55.96 | ⚪ **CASH** | **-3.00%** | `MACRO_BEAR` | `62%` | `-5.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 05:30:54 UTC` | Patrimônio: **$987.38 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,982.64 | ⚪ **CASH** | **-3.02%** | `MACRO_BEAR` | `64%` | `+49.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,409.41 | 🟠 **HOLD SHORT** | **-2.31%** | `MACRO_BEAR` | `67%` | `+28.9 bps` | Posição SHORT ativa há 30.5h (PnL: -2.65% · Stop ATR: $1,435.79 · MACRO_BEAR) |
| **SOLUSDT** | $56.01 | ⚪ **CASH** | **-2.99%** | `MACRO_BEAR` | `62%` | `-5.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 05:15:51 UTC` | Patrimônio: **$987.43 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,035.40 | ⚪ **CASH** | **-3.02%** | `MACRO_BEAR` | `64%` | `+49.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,408.86 | 🟠 **HOLD SHORT** | **-2.31%** | `MACRO_BEAR` | `67%` | `+28.9 bps` | Posição SHORT ativa há 30.2h (PnL: -2.61% · Stop ATR: $1,435.72 · MACRO_BEAR) |
| **SOLUSDT** | $56.00 | ⚪ **CASH** | **-3.00%** | `MACRO_BEAR` | `62%` | `-5.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 05:00:59 UTC` | Patrimônio: **$987.32 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,044.60 | ⚪ **CASH** | **-3.02%** | `MACRO_BEAR` | `64%` | `+49.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,410.12 | 🟠 **HOLD SHORT** | **-2.31%** | `MACRO_BEAR` | `67%` | `+28.9 bps` | Posição SHORT ativa há 30.0h (PnL: -2.70% · Stop ATR: $1,435.31 · MACRO_BEAR) |
| **SOLUSDT** | $56.05 | ⚪ **CASH** | **-2.99%** | `MACRO_BEAR` | `62%` | `-5.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 04:45:48 UTC` | Patrimônio: **$987.70 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,944.76 | ⚪ **CASH** | **-3.02%** | `MACRO_BEAR` | `64%` | `+36.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,405.69 | 🟠 **HOLD SHORT** | **-2.35%** | `MACRO_BEAR` | `66%` | `+35.5 bps` | Posição SHORT ativa há 29.7h (PnL: -2.38% · Stop ATR: $1,436.96 · MACRO_BEAR) |
| **SOLUSDT** | $55.87 | ⚪ **CASH** | **-3.03%** | `MACRO_BEAR` | `62%` | `-15.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 04:30:50 UTC` | Patrimônio: **$987.54 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,051.77 | ⚪ **CASH** | **-3.02%** | `MACRO_BEAR` | `64%` | `+36.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,407.58 | 🟠 **HOLD SHORT** | **-2.34%** | `MACRO_BEAR` | `67%` | `+35.5 bps` | Posição SHORT ativa há 29.5h (PnL: -2.52% · Stop ATR: $1,436.96 · MACRO_BEAR) |
| **SOLUSDT** | $55.96 | ⚪ **CASH** | **-3.03%** | `MACRO_BEAR` | `62%` | `-15.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 04:15:47 UTC` | Patrimônio: **$987.46 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,099.20 | ⚪ **CASH** | **-3.01%** | `MACRO_BEAR` | `64%` | `+36.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,408.53 | 🟠 **HOLD SHORT** | **-2.34%** | `MACRO_BEAR` | `67%` | `+35.5 bps` | Posição SHORT ativa há 29.2h (PnL: -2.59% · Stop ATR: $1,436.96 · MACRO_BEAR) |
| **SOLUSDT** | $55.97 | ⚪ **CASH** | **-3.03%** | `MACRO_BEAR` | `62%` | `-15.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 04:01:01 UTC` | Patrimônio: **$987.44 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,038.19 | ⚪ **CASH** | **-3.02%** | `MACRO_BEAR` | `64%` | `+36.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,408.80 | 🟠 **HOLD SHORT** | **-2.34%** | `MACRO_BEAR` | `67%` | `+35.5 bps` | Posição SHORT ativa há 29.0h (PnL: -2.61% · Stop ATR: $1,436.72 · MACRO_BEAR) |
| **SOLUSDT** | $56.05 | ⚪ **CASH** | **-3.02%** | `MACRO_BEAR` | `62%` | `-15.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 03:45:50 UTC` | Patrimônio: **$987.99 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,826.73 | ⚪ **CASH** | **-3.01%** | `MACRO_BEAR` | `64%` | `+40.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,402.38 | 🟠 **HOLD SHORT** | **-2.36%** | `MACRO_BEAR` | `66%` | `+40.8 bps` | Posição SHORT ativa há 28.7h (PnL: -2.14% · Stop ATR: $1,436.74 · MACRO_BEAR) |
| **SOLUSDT** | $55.93 | ⚪ **CASH** | **-3.05%** | `MACRO_BEAR` | `62%` | `-14.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 03:30:46 UTC` | Patrimônio: **$988.31 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,672.40 | ⚪ **CASH** | **-3.02%** | `MACRO_BEAR` | `64%` | `+40.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,398.56 | 🟠 **HOLD SHORT** | **-2.37%** | `MACRO_BEAR` | `66%` | `+40.8 bps` | Posição SHORT ativa há 28.5h (PnL: -1.86% · Stop ATR: $1,436.64 · MACRO_BEAR) |
| **SOLUSDT** | $55.71 | ⚪ **CASH** | **-3.06%** | `MACRO_BEAR` | `62%` | `-14.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 03:15:47 UTC` | Patrimônio: **$988.03 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,833.45 | ⚪ **CASH** | **-3.01%** | `MACRO_BEAR` | `64%` | `+40.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,401.81 | 🟠 **HOLD SHORT** | **-2.37%** | `MACRO_BEAR` | `66%` | `+40.8 bps` | Posição SHORT ativa há 28.2h (PnL: -2.10% · Stop ATR: $1,436.62 · MACRO_BEAR) |
| **SOLUSDT** | $55.79 | ⚪ **CASH** | **-3.06%** | `MACRO_BEAR` | `62%` | `-14.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 03:00:59 UTC` | Patrimônio: **$988.22 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,865.21 | ⚪ **CASH** | **-3.01%** | `MACRO_BEAR` | `64%` | `+40.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,399.69 | 🟠 **HOLD SHORT** | **-2.37%** | `MACRO_BEAR` | `66%` | `+40.8 bps` | Posição SHORT ativa há 28.0h (PnL: -1.94% · Stop ATR: $1,436.20 · MACRO_BEAR) |
| **SOLUSDT** | $55.69 | ⚪ **CASH** | **-3.06%** | `MACRO_BEAR` | `62%` | `-14.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 02:45:53 UTC` | Patrimônio: **$988.08 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,923.99 | ⚪ **CASH** | **-2.99%** | `MACRO_BEAR` | `65%` | `+50.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,401.28 | 🟠 **HOLD SHORT** | **-2.37%** | `MACRO_BEAR` | `67%` | `+33.3 bps` | Posição SHORT ativa há 27.7h (PnL: -2.06% · Stop ATR: $1,436.42 · MACRO_BEAR) |
| **SOLUSDT** | $55.68 | ⚪ **CASH** | **-3.08%** | `MACRO_BEAR` | `62%` | `-13.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 02:30:41 UTC` | Patrimônio: **$989.36 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,564.15 | ⚪ **CASH** | **-3.01%** | `MACRO_BEAR` | `65%` | `+50.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,386.39 | 🟠 **HOLD SHORT** | **-2.40%** | `MACRO_BEAR` | `66%` | `+33.3 bps` | Posição SHORT ativa há 27.5h (PnL: -0.97% · Stop ATR: $1,435.79 · MACRO_BEAR) |
| **SOLUSDT** | $55.14 | ⚪ **CASH** | **-3.10%** | `MACRO_BEAR` | `62%` | `-13.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 02:15:43 UTC` | Patrimônio: **$989.33 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,606.30 | ⚪ **CASH** | **-3.01%** | `MACRO_BEAR` | `65%` | `+50.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,386.69 | 🟠 **HOLD SHORT** | **-2.40%** | `MACRO_BEAR` | `66%` | `+33.3 bps` | Posição SHORT ativa há 27.2h (PnL: -1.00% · Stop ATR: $1,435.79 · MACRO_BEAR) |
| **SOLUSDT** | $55.13 | ⚪ **CASH** | **-3.10%** | `MACRO_BEAR` | `62%` | `-13.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 02:00:51 UTC` | Patrimônio: **$988.88 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,666.66 | ⚪ **CASH** | **-3.00%** | `MACRO_BEAR` | `65%` | `+50.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,391.94 | 🟠 **HOLD SHORT** | **-2.39%** | `MACRO_BEAR` | `66%` | `+33.3 bps` | Posição SHORT ativa há 27.0h (PnL: -1.38% · Stop ATR: $1,435.27 · MACRO_BEAR) |
| **SOLUSDT** | $55.26 | ⚪ **CASH** | **-3.10%** | `MACRO_BEAR` | `62%` | `-13.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 01:45:51 UTC` | Patrimônio: **$989.32 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,527.60 | ⚪ **CASH** | **-2.98%** | `MACRO_BEAR` | `65%` | `+46.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,386.79 | 🟠 **HOLD SHORT** | **-2.38%** | `MACRO_BEAR` | `67%` | `+34.0 bps` | Posição SHORT ativa há 26.7h (PnL: -1.00% · Stop ATR: $1,435.53 · MACRO_BEAR) |
| **SOLUSDT** | $55.02 | ⚪ **CASH** | **-3.10%** | `MACRO_BEAR` | `63%` | `+28.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 01:31:07 UTC` | Patrimônio: **$989.30 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,518.05 | ⚪ **CASH** | **-2.98%** | `MACRO_BEAR` | `65%` | `+46.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,387.06 | 🟠 **HOLD SHORT** | **-2.38%** | `MACRO_BEAR` | `67%` | `+34.0 bps` | Posição SHORT ativa há 26.5h (PnL: -1.02% · Stop ATR: $1,435.50 · MACRO_BEAR) |
| **SOLUSDT** | $55.01 | ⚪ **CASH** | **-3.10%** | `MACRO_BEAR` | `63%` | `+28.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 01:15:53 UTC` | Patrimônio: **$989.09 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,553.05 | ⚪ **CASH** | **-2.97%** | `MACRO_BEAR` | `65%` | `+46.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,389.55 | 🟠 **HOLD SHORT** | **-2.38%** | `MACRO_BEAR` | `67%` | `+34.0 bps` | Posição SHORT ativa há 26.2h (PnL: -1.20% · Stop ATR: $1,435.12 · MACRO_BEAR) |
| **SOLUSDT** | $55.10 | ⚪ **CASH** | **-3.09%** | `MACRO_BEAR` | `63%` | `+28.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 01:00:56 UTC` | Patrimônio: **$989.34 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,401.56 | ⚪ **CASH** | **-2.98%** | `MACRO_BEAR` | `65%` | `+46.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,386.64 | 🟠 **HOLD SHORT** | **-2.38%** | `MACRO_BEAR` | `67%` | `+34.0 bps` | Posição SHORT ativa há 26.0h (PnL: -0.99% · Stop ATR: $1,434.94 · MACRO_BEAR) |
| **SOLUSDT** | $54.97 | ⚪ **CASH** | **-3.10%** | `MACRO_BEAR` | `63%` | `+28.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 00:45:46 UTC` | Patrimônio: **$988.84 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,620.91 | ⚪ **CASH** | **-2.92%** | `MACRO_BEAR` | `66%` | `+61.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,392.42 | 🟠 **HOLD SHORT** | **-2.35%** | `MACRO_BEAR` | `67%` | `+36.6 bps` | Posição SHORT ativa há 25.7h (PnL: -1.41% · Stop ATR: $1,435.10 · MACRO_BEAR) |
| **SOLUSDT** | $55.21 | ⚪ **CASH** | **-3.07%** | `MACRO_BEAR` | `63%` | `+47.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 00:30:45 UTC` | Patrimônio: **$988.90 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,583.89 | ⚪ **CASH** | **-2.93%** | `MACRO_BEAR` | `66%` | `+61.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,391.77 | 🟠 **HOLD SHORT** | **-2.35%** | `MACRO_BEAR` | `67%` | `+36.6 bps` | Posição SHORT ativa há 25.5h (PnL: -1.37% · Stop ATR: $1,434.89 · MACRO_BEAR) |
| **SOLUSDT** | $55.35 | ⚪ **CASH** | **-3.06%** | `MACRO_BEAR` | `63%` | `+47.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 00:15:51 UTC` | Patrimônio: **$989.85 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,280.60 | ⚪ **CASH** | **-2.94%** | `MACRO_BEAR` | `65%` | `+61.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,380.60 | 🟠 **HOLD SHORT** | **-2.38%** | `MACRO_BEAR` | `67%` | `+36.6 bps` | Posição SHORT ativa há 25.2h (PnL: -0.55% · Stop ATR: $1,434.22 · MACRO_BEAR) |
| **SOLUSDT** | $54.89 | ⚪ **CASH** | **-3.08%** | `MACRO_BEAR` | `63%` | `+47.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 00:00:45 UTC` | Patrimônio: **$989.88 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,286.96 | ⚪ **CASH** | **-2.94%** | `MACRO_BEAR` | `65%` | `+61.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,380.29 | 🟠 **HOLD SHORT** | **-2.38%** | `MACRO_BEAR` | `67%` | `+36.6 bps` | Posição SHORT ativa há 25.0h (PnL: -0.53% · Stop ATR: $1,433.81 · MACRO_BEAR) |
| **SOLUSDT** | $54.86 | ⚪ **CASH** | **-3.08%** | `MACRO_BEAR` | `63%` | `+47.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 23:45:51 UTC` | Patrimônio: **$989.48 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,391.46 | ⚪ **CASH** | **-2.88%** | `MACRO_BEAR` | `65%` | `+24.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,384.90 | 🟠 **HOLD SHORT** | **-2.33%** | `MACRO_BEAR` | `67%` | `+0.1 bps` | Posição SHORT ativa há 24.7h (PnL: -0.87% · Stop ATR: $1,434.20 · MACRO_BEAR) |
| **SOLUSDT** | $54.99 | ⚪ **CASH** | **-3.04%** | `MACRO_BEAR` | `63%` | `-22.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 23:30:50 UTC` | Patrimônio: **$989.46 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,410.28 | ⚪ **CASH** | **-2.87%** | `MACRO_BEAR` | `65%` | `+24.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,385.15 | 🟠 **HOLD SHORT** | **-2.33%** | `MACRO_BEAR` | `67%` | `+0.1 bps` | Posição SHORT ativa há 24.5h (PnL: -0.88% · Stop ATR: $1,433.75 · MACRO_BEAR) |
| **SOLUSDT** | $55.07 | ⚪ **CASH** | **-3.04%** | `MACRO_BEAR` | `63%` | `-22.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 23:15:43 UTC` | Patrimônio: **$988.53 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,802.44 | ⚪ **CASH** | **-2.85%** | `MACRO_BEAR` | `64%` | `+24.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,396.04 | 🟠 **HOLD SHORT** | **-2.31%** | `MACRO_BEAR` | `66%` | `+0.1 bps` | Posição SHORT ativa há 24.2h (PnL: -1.68% · Stop ATR: $1,432.92 · MACRO_BEAR) |
| **SOLUSDT** | $55.53 | ⚪ **CASH** | **-3.02%** | `MACRO_BEAR` | `62%` | `-22.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-15 23:00:53 UTC` | Patrimônio: **$988.08 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,009.60 | ⚪ **CASH** | **-2.84%** | `MACRO_BEAR` | `64%` | `+24.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,401.29 | 🟠 **HOLD SHORT** | **-2.30%** | `MACRO_BEAR` | `66%` | `+0.1 bps` | Posição SHORT ativa há 24.0h (PnL: -2.06% · Stop ATR: $1,432.51 · MACRO_BEAR) |
| **SOLUSDT** | $55.69 | ⚪ **CASH** | **-3.01%** | `MACRO_BEAR` | `62%` | `-22.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
