# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-07 02:30:52 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-07 02:30:52 UTC` | Patrimônio: **$993.10 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,986.43 | 🟠 **HOLD SHORT** | **-10.10%** | `MACRO_BEAR` | `115%` | `+169.2 bps` | Posição SHORT ativa há 92.3h (PnL: +16.88% · Stop ATR: $47,721.46 · MACRO_BEAR) |
| **ETHUSDT** | $1,456.10 | ⚪ **CASH** | **-6.30%** | `MACRO_BEAR` | `114%` | `-147.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.66 | ⚪ **CASH** | **-6.39%** | `MACRO_BEAR` | `117%` | `+57.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-07 02:15:47 UTC` | Patrimônio: **$992.74 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,102.39 | 🟠 **HOLD SHORT** | **-10.10%** | `MACRO_BEAR` | `115%` | `+169.2 bps` | Posição SHORT ativa há 92.0h (PnL: +16.68% · Stop ATR: $47,721.46 · MACRO_BEAR) |
| **ETHUSDT** | $1,459.60 | ⚪ **CASH** | **-6.29%** | `MACRO_BEAR` | `114%` | `-147.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.67 | ⚪ **CASH** | **-6.39%** | `MACRO_BEAR` | `117%` | `+57.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-07 02:00:54 UTC` | Patrimônio: **$993.39 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,893.67 | 🟠 **HOLD SHORT** | **-10.11%** | `MACRO_BEAR` | `115%` | `+169.2 bps` | Posição SHORT ativa há 91.8h (PnL: +17.05% · Stop ATR: $47,686.22 · MACRO_BEAR) |
| **ETHUSDT** | $1,454.13 | ⚪ **CASH** | **-6.30%** | `MACRO_BEAR` | `114%` | `-147.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.48 | ⚪ **CASH** | **-6.40%** | `MACRO_BEAR` | `117%` | `+57.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-07 01:45:38 UTC` | Patrimônio: **$995.67 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,170.48 | 🟠 **HOLD SHORT** | **-10.29%** | `MACRO_BEAR` | `115%` | `+180.1 bps` | Posição SHORT ativa há 91.5h (PnL: +18.33% · Stop ATR: $47,716.03 · MACRO_BEAR) |
| **ETHUSDT** | $1,432.68 | ⚪ **CASH** | **-6.45%** | `MACRO_BEAR` | `114%` | `-132.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $60.59 | ⚪ **CASH** | **-6.54%** | `MACRO_BEAR` | `117%` | `+84.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-07 01:30:51 UTC` | Patrimônio: **$995.74 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,148.54 | 🟠 **HOLD SHORT** | **-10.29%** | `MACRO_BEAR` | `115%` | `+180.1 bps` | Posição SHORT ativa há 91.3h (PnL: +18.36% · Stop ATR: $47,716.03 · MACRO_BEAR) |
| **ETHUSDT** | $1,431.06 | ⚪ **CASH** | **-6.46%** | `MACRO_BEAR` | `114%` | `-132.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $60.57 | ⚪ **CASH** | **-6.54%** | `MACRO_BEAR` | `117%` | `+84.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-07 01:15:54 UTC` | Patrimônio: **$995.46 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,238.78 | 🟠 **HOLD SHORT** | **-10.29%** | `MACRO_BEAR` | `115%` | `+180.1 bps` | Posição SHORT ativa há 91.0h (PnL: +18.20% · Stop ATR: $47,703.63 · MACRO_BEAR) |
| **ETHUSDT** | $1,432.33 | ⚪ **CASH** | **-6.46%** | `MACRO_BEAR` | `114%` | `-132.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $60.81 | ⚪ **CASH** | **-6.53%** | `MACRO_BEAR` | `117%` | `+84.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-07 01:01:00 UTC` | Patrimônio: **$995.67 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,171.41 | 🟠 **HOLD SHORT** | **-10.29%** | `MACRO_BEAR` | `115%` | `+180.1 bps` | Posição SHORT ativa há 90.8h (PnL: +18.32% · Stop ATR: $47,680.46 · MACRO_BEAR) |
| **ETHUSDT** | $1,429.32 | ⚪ **CASH** | **-6.46%** | `MACRO_BEAR` | `114%` | `-132.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $60.68 | ⚪ **CASH** | **-6.54%** | `MACRO_BEAR` | `117%` | `+84.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-07 00:45:53 UTC` | Patrimônio: **$994.46 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,553.74 | 🟠 **HOLD SHORT** | **-10.39%** | `MACRO_BEAR` | `115%` | `+152.1 bps` | Posição SHORT ativa há 90.5h (PnL: +17.65% · Stop ATR: $47,753.83 · MACRO_BEAR) |
| **ETHUSDT** | $1,435.65 | ⚪ **CASH** | **-6.54%** | `MACRO_BEAR` | `114%` | `-157.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.23 | ⚪ **CASH** | **-6.60%** | `MACRO_BEAR` | `117%` | `+92.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-07 00:30:54 UTC` | Patrimônio: **$994.67 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,487.70 | 🟠 **HOLD SHORT** | **-10.40%** | `MACRO_BEAR` | `115%` | `+152.1 bps` | Posição SHORT ativa há 90.3h (PnL: +17.76% · Stop ATR: $47,753.34 · MACRO_BEAR) |
| **ETHUSDT** | $1,431.85 | ⚪ **CASH** | **-6.54%** | `MACRO_BEAR` | `114%` | `-157.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.16 | ⚪ **CASH** | **-6.61%** | `MACRO_BEAR` | `117%` | `+92.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-07 00:15:49 UTC` | Patrimônio: **$994.48 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,547.43 | 🟠 **HOLD SHORT** | **-10.39%** | `MACRO_BEAR` | `115%` | `+152.1 bps` | Posição SHORT ativa há 90.0h (PnL: +17.66% · Stop ATR: $47,751.04 · MACRO_BEAR) |
| **ETHUSDT** | $1,433.02 | ⚪ **CASH** | **-6.54%** | `MACRO_BEAR` | `114%` | `-157.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.31 | ⚪ **CASH** | **-6.60%** | `MACRO_BEAR` | `117%` | `+92.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-07 00:00:49 UTC` | Patrimônio: **$994.86 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,428.20 | 🟠 **HOLD SHORT** | **-10.40%** | `MACRO_BEAR` | `115%` | `+152.1 bps` | Posição SHORT ativa há 89.8h (PnL: +17.87% · Stop ATR: $47,731.05 · MACRO_BEAR) |
| **ETHUSDT** | $1,431.14 | ⚪ **CASH** | **-6.55%** | `MACRO_BEAR` | `114%` | `-157.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.17 | ⚪ **CASH** | **-6.61%** | `MACRO_BEAR` | `117%` | `+92.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 23:45:42 UTC` | Patrimônio: **$994.96 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,396.34 | 🟠 **HOLD SHORT** | **-10.54%** | `MACRO_BEAR` | `115%` | `+206.0 bps` | Posição SHORT ativa há 89.5h (PnL: +17.93% · Stop ATR: $47,790.25 · MACRO_BEAR) |
| **ETHUSDT** | $1,432.33 | ⚪ **CASH** | **-6.63%** | `MACRO_BEAR` | `114%` | `-158.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $60.98 | ⚪ **CASH** | **-6.73%** | `MACRO_BEAR` | `116%` | `+119.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 23:30:53 UTC` | Patrimônio: **$994.91 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,412.45 | 🟠 **HOLD SHORT** | **-10.54%** | `MACRO_BEAR` | `115%` | `+206.0 bps` | Posição SHORT ativa há 89.3h (PnL: +17.90% · Stop ATR: $47,790.25 · MACRO_BEAR) |
| **ETHUSDT** | $1,439.23 | ⚪ **CASH** | **-6.62%** | `MACRO_BEAR` | `114%` | `-158.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.11 | ⚪ **CASH** | **-6.72%** | `MACRO_BEAR` | `117%` | `+119.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 23:15:45 UTC` | Patrimônio: **$995.52 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,217.65 | 🟠 **HOLD SHORT** | **-10.55%** | `MACRO_BEAR` | `114%` | `+206.0 bps` | Posição SHORT ativa há 89.0h (PnL: +18.24% · Stop ATR: $47,782.59 · MACRO_BEAR) |
| **ETHUSDT** | $1,436.10 | ⚪ **CASH** | **-6.63%** | `MACRO_BEAR` | `114%` | `-158.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.05 | ⚪ **CASH** | **-6.73%** | `MACRO_BEAR` | `117%` | `+119.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 23:00:57 UTC` | Patrimônio: **$996.52 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,900.09 | 🟠 **HOLD SHORT** | **-10.57%** | `MACRO_BEAR` | `114%` | `+206.0 bps` | Posição SHORT ativa há 88.8h (PnL: +18.80% · Stop ATR: $47,747.47 · MACRO_BEAR) |
| **ETHUSDT** | $1,429.22 | ⚪ **CASH** | **-6.64%** | `MACRO_BEAR` | `114%` | `-158.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $60.64 | ⚪ **CASH** | **-6.74%** | `MACRO_BEAR` | `116%` | `+119.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 22:45:45 UTC` | Patrimônio: **$996.62 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,867.95 | 🟠 **HOLD SHORT** | **-10.68%** | `MACRO_BEAR` | `114%` | `+182.1 bps` | Posição SHORT ativa há 88.5h (PnL: +18.86% · Stop ATR: $47,820.29 · MACRO_BEAR) |
| **ETHUSDT** | $1,431.84 | ⚪ **CASH** | **-6.72%** | `MACRO_BEAR` | `114%` | `-151.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $60.76 | ⚪ **CASH** | **-6.83%** | `MACRO_BEAR` | `117%` | `+99.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 22:30:56 UTC` | Patrimônio: **$996.06 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,046.55 | 🟠 **HOLD SHORT** | **-10.67%** | `MACRO_BEAR` | `114%` | `+182.1 bps` | Posição SHORT ativa há 88.3h (PnL: +18.55% · Stop ATR: $47,786.19 · MACRO_BEAR) |
| **ETHUSDT** | $1,433.62 | ⚪ **CASH** | **-6.71%** | `MACRO_BEAR` | `114%` | `-151.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.26 | ⚪ **CASH** | **-6.80%** | `MACRO_BEAR` | `116%` | `+99.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 22:15:38 UTC` | Patrimônio: **$994.84 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,432.85 | 🟠 **HOLD SHORT** | **-10.64%** | `MACRO_BEAR` | `114%` | `+182.1 bps` | Posição SHORT ativa há 88.0h (PnL: +17.86% · Stop ATR: $47,776.92 · MACRO_BEAR) |
| **ETHUSDT** | $1,441.30 | ⚪ **CASH** | **-6.70%** | `MACRO_BEAR` | `114%` | `-151.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.47 | ⚪ **CASH** | **-6.79%** | `MACRO_BEAR` | `116%` | `+99.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 22:00:55 UTC` | Patrimônio: **$995.26 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,299.91 | 🟠 **HOLD SHORT** | **-10.65%** | `MACRO_BEAR` | `114%` | `+182.1 bps` | Posição SHORT ativa há 87.8h (PnL: +18.10% · Stop ATR: $47,765.37 · MACRO_BEAR) |
| **ETHUSDT** | $1,433.88 | ⚪ **CASH** | **-6.71%** | `MACRO_BEAR` | `114%` | `-151.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.31 | ⚪ **CASH** | **-6.80%** | `MACRO_BEAR` | `116%` | `+99.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 21:45:48 UTC` | Patrimônio: **$994.24 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,626.29 | 🟠 **HOLD SHORT** | **-10.78%** | `MACRO_BEAR` | `114%` | `+125.4 bps` | Posição SHORT ativa há 87.5h (PnL: +17.52% · Stop ATR: $47,811.65 · MACRO_BEAR) |
| **ETHUSDT** | $1,443.21 | ⚪ **CASH** | **-6.80%** | `MACRO_BEAR` | `114%` | `-180.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.90 | ⚪ **CASH** | **-6.91%** | `MACRO_BEAR` | `116%` | `+70.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 21:30:53 UTC` | Patrimônio: **$994.21 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,635.75 | 🟠 **HOLD SHORT** | **-10.78%** | `MACRO_BEAR` | `114%` | `+125.4 bps` | Posição SHORT ativa há 87.3h (PnL: +17.50% · Stop ATR: $47,811.65 · MACRO_BEAR) |
| **ETHUSDT** | $1,444.17 | ⚪ **CASH** | **-6.80%** | `MACRO_BEAR` | `114%` | `-180.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.90 | ⚪ **CASH** | **-6.91%** | `MACRO_BEAR` | `116%` | `+70.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 21:15:46 UTC` | Patrimônio: **$994.55 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,526.93 | 🟠 **HOLD SHORT** | **-10.78%** | `MACRO_BEAR` | `114%` | `+125.4 bps` | Posição SHORT ativa há 87.0h (PnL: +17.70% · Stop ATR: $47,811.65 · MACRO_BEAR) |
| **ETHUSDT** | $1,443.77 | ⚪ **CASH** | **-6.80%** | `MACRO_BEAR` | `114%` | `-180.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.78 | ⚪ **CASH** | **-6.91%** | `MACRO_BEAR` | `116%` | `+70.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 21:01:00 UTC` | Patrimônio: **$993.90 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,732.45 | 🟠 **HOLD SHORT** | **-10.77%** | `MACRO_BEAR` | `114%` | `+125.4 bps` | Posição SHORT ativa há 86.8h (PnL: +17.33% · Stop ATR: $47,792.32 · MACRO_BEAR) |
| **ETHUSDT** | $1,451.00 | ⚪ **CASH** | **-6.79%** | `MACRO_BEAR` | `114%` | `-180.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $62.19 | ⚪ **CASH** | **-6.89%** | `MACRO_BEAR` | `116%` | `+70.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 20:45:49 UTC` | Patrimônio: **$993.68 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,801.63 | 🟠 **HOLD SHORT** | **-10.93%** | `MACRO_BEAR` | `114%` | `+129.2 bps` | Posição SHORT ativa há 86.5h (PnL: +17.21% · Stop ATR: $47,983.21 · MACRO_BEAR) |
| **ETHUSDT** | $1,454.20 | ⚪ **CASH** | **-6.92%** | `MACRO_BEAR` | `114%` | `-187.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $62.20 | ⚪ **CASH** | **-7.06%** | `MACRO_BEAR` | `117%` | `+57.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 20:30:51 UTC` | Patrimônio: **$994.15 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,654.90 | 🟠 **HOLD SHORT** | **-10.94%** | `MACRO_BEAR` | `114%` | `+129.2 bps` | Posição SHORT ativa há 86.3h (PnL: +17.47% · Stop ATR: $47,973.90 · MACRO_BEAR) |
| **ETHUSDT** | $1,452.59 | ⚪ **CASH** | **-6.92%** | `MACRO_BEAR` | `114%` | `-187.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $62.08 | ⚪ **CASH** | **-7.07%** | `MACRO_BEAR` | `117%` | `+57.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 20:15:48 UTC` | Patrimônio: **$993.95 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,717.87 | 🟠 **HOLD SHORT** | **-10.94%** | `MACRO_BEAR` | `114%` | `+129.2 bps` | Posição SHORT ativa há 86.0h (PnL: +17.36% · Stop ATR: $47,970.76 · MACRO_BEAR) |
| **ETHUSDT** | $1,452.58 | ⚪ **CASH** | **-6.92%** | `MACRO_BEAR` | `114%` | `-187.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $62.09 | ⚪ **CASH** | **-7.07%** | `MACRO_BEAR` | `117%` | `+57.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 20:00:56 UTC` | Patrimônio: **$993.99 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,704.85 | 🟠 **HOLD SHORT** | **-10.94%** | `MACRO_BEAR` | `114%` | `+129.2 bps` | Posição SHORT ativa há 85.8h (PnL: +17.38% · Stop ATR: $47,956.70 · MACRO_BEAR) |
| **ETHUSDT** | $1,450.76 | ⚪ **CASH** | **-6.92%** | `MACRO_BEAR` | `114%` | `-187.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $62.02 | ⚪ **CASH** | **-7.07%** | `MACRO_BEAR` | `117%` | `+57.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 19:45:47 UTC` | Patrimônio: **$995.07 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,362.69 | 🟠 **HOLD SHORT** | **-11.12%** | `MACRO_BEAR` | `114%` | `+160.9 bps` | Posição SHORT ativa há 85.5h (PnL: +17.99% · Stop ATR: $48,089.70 · MACRO_BEAR) |
| **ETHUSDT** | $1,442.82 | ⚪ **CASH** | **-7.07%** | `MACRO_BEAR` | `114%` | `-223.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.70 | ⚪ **CASH** | **-7.25%** | `MACRO_BEAR` | `116%` | `+68.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 19:30:52 UTC` | Patrimônio: **$995.81 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,125.97 | 🟠 **HOLD SHORT** | **-11.13%** | `MACRO_BEAR` | `114%` | `+160.9 bps` | Posição SHORT ativa há 85.3h (PnL: +18.40% · Stop ATR: $48,080.75 · MACRO_BEAR) |
| **ETHUSDT** | $1,438.84 | ⚪ **CASH** | **-7.08%** | `MACRO_BEAR` | `114%` | `-223.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.82 | ⚪ **CASH** | **-7.25%** | `MACRO_BEAR` | `117%` | `+68.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 19:15:38 UTC` | Patrimônio: **$995.85 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,114.22 | 🟠 **HOLD SHORT** | **-11.14%** | `MACRO_BEAR` | `114%` | `+160.9 bps` | Posição SHORT ativa há 85.0h (PnL: +18.43% · Stop ATR: $48,075.48 · MACRO_BEAR) |
| **ETHUSDT** | $1,444.87 | ⚪ **CASH** | **-7.07%** | `MACRO_BEAR` | `114%` | `-223.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.62 | ⚪ **CASH** | **-7.25%** | `MACRO_BEAR` | `116%` | `+68.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 19:00:49 UTC` | Patrimônio: **$995.76 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,142.93 | 🟠 **HOLD SHORT** | **-11.13%** | `MACRO_BEAR` | `114%` | `+160.9 bps` | Posição SHORT ativa há 84.8h (PnL: +18.37% · Stop ATR: $48,067.49 · MACRO_BEAR) |
| **ETHUSDT** | $1,445.82 | ⚪ **CASH** | **-7.07%** | `MACRO_BEAR` | `114%` | `-223.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.76 | ⚪ **CASH** | **-7.25%** | `MACRO_BEAR` | `117%` | `+68.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 18:45:51 UTC` | Patrimônio: **$995.87 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,108.83 | 🟠 **HOLD SHORT** | **-11.27%** | `MACRO_BEAR` | `114%` | `+144.4 bps` | Posição SHORT ativa há 84.5h (PnL: +18.43% · Stop ATR: $48,123.77 · MACRO_BEAR) |
| **ETHUSDT** | $1,444.04 | ⚪ **CASH** | **-7.20%** | `MACRO_BEAR` | `114%` | `-196.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.47 | ⚪ **CASH** | **-7.42%** | `MACRO_BEAR` | `117%` | `+73.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 18:30:54 UTC` | Patrimônio: **$996.00 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,066.78 | 🟠 **HOLD SHORT** | **-11.27%** | `MACRO_BEAR` | `114%` | `+144.4 bps` | Posição SHORT ativa há 84.3h (PnL: +18.51% · Stop ATR: $48,123.77 · MACRO_BEAR) |
| **ETHUSDT** | $1,439.41 | ⚪ **CASH** | **-7.21%** | `MACRO_BEAR` | `114%` | `-196.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.63 | ⚪ **CASH** | **-7.41%** | `MACRO_BEAR` | `117%` | `+73.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 18:15:53 UTC` | Patrimônio: **$994.90 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,414.91 | 🟠 **HOLD SHORT** | **-11.25%** | `MACRO_BEAR` | `114%` | `+144.4 bps` | Posição SHORT ativa há 84.0h (PnL: +17.89% · Stop ATR: $48,099.00 · MACRO_BEAR) |
| **ETHUSDT** | $1,444.90 | ⚪ **CASH** | **-7.20%** | `MACRO_BEAR` | `114%` | `-196.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.87 | ⚪ **CASH** | **-7.40%** | `MACRO_BEAR` | `117%` | `+73.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 18:00:50 UTC` | Patrimônio: **$994.91 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,413.67 | 🟠 **HOLD SHORT** | **-11.25%** | `MACRO_BEAR` | `114%` | `+144.4 bps` | Posição SHORT ativa há 83.8h (PnL: +17.90% · Stop ATR: $48,081.90 · MACRO_BEAR) |
| **ETHUSDT** | $1,439.58 | ⚪ **CASH** | **-7.21%** | `MACRO_BEAR` | `114%` | `-196.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.85 | ⚪ **CASH** | **-7.40%** | `MACRO_BEAR` | `117%` | `+73.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 17:45:48 UTC` | Patrimônio: **$994.91 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,413.38 | 🟠 **HOLD SHORT** | **-11.40%** | `MACRO_BEAR` | `114%` | `+144.1 bps` | Posição SHORT ativa há 83.5h (PnL: +17.90% · Stop ATR: $48,171.90 · MACRO_BEAR) |
| **ETHUSDT** | $1,441.54 | ⚪ **CASH** | **-7.33%** | `MACRO_BEAR` | `114%` | `-218.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $61.83 | ⚪ **CASH** | **-7.57%** | `MACRO_BEAR` | `117%` | `+30.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
