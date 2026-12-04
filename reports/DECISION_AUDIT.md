# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-04 09:45:46 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-04 09:45:46 UTC` | Patrimônio: **$981.18 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,772.35 | 🟠 **HOLD SHORT** | **-5.62%** | `MACRO_BEAR` | `84%` | `+285.1 bps` | Posição SHORT ativa há 27.5h (PnL: +10.19% · Stop ATR: $54,723.15 · MACRO_BEAR) |
| **ETHUSDT** | $1,549.55 | ⚪ **CASH** | **-2.59%** | `MACRO_BEAR` | `77%` | `+66.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $66.74 | ⚪ **CASH** | **-2.43%** | `MACRO_BEAR` | `81%` | `+134.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 09:30:54 UTC` | Patrimônio: **$980.46 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,999.77 | 🟠 **HOLD SHORT** | **-5.61%** | `MACRO_BEAR` | `83%` | `+285.1 bps` | Posição SHORT ativa há 27.3h (PnL: +9.78% · Stop ATR: $54,720.80 · MACRO_BEAR) |
| **ETHUSDT** | $1,550.28 | ⚪ **CASH** | **-2.59%** | `MACRO_BEAR` | `77%` | `+66.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.05 | ⚪ **CASH** | **-2.42%** | `MACRO_BEAR` | `81%` | `+134.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 09:15:50 UTC` | Patrimônio: **$980.89 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,861.91 | 🟠 **HOLD SHORT** | **-5.61%** | `MACRO_BEAR` | `83%` | `+285.1 bps` | Posição SHORT ativa há 27.0h (PnL: +10.03% · Stop ATR: $54,720.80 · MACRO_BEAR) |
| **ETHUSDT** | $1,543.47 | ⚪ **CASH** | **-2.60%** | `MACRO_BEAR` | `77%` | `+66.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $66.77 | ⚪ **CASH** | **-2.43%** | `MACRO_BEAR` | `81%` | `+134.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 09:00:53 UTC` | Patrimônio: **$980.04 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,132.69 | 🟠 **HOLD SHORT** | **-5.60%** | `MACRO_BEAR` | `83%` | `+285.1 bps` | Posição SHORT ativa há 26.8h (PnL: +9.55% · Stop ATR: $54,694.74 · MACRO_BEAR) |
| **ETHUSDT** | $1,551.92 | ⚪ **CASH** | **-2.58%** | `MACRO_BEAR` | `77%` | `+66.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.08 | ⚪ **CASH** | **-2.42%** | `MACRO_BEAR` | `81%` | `+134.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 08:45:48 UTC` | Patrimônio: **$981.03 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,818.94 | 🟠 **HOLD SHORT** | **-5.49%** | `MACRO_BEAR` | `83%` | `+296.1 bps` | Posição SHORT ativa há 26.5h (PnL: +10.10% · Stop ATR: $54,721.37 · MACRO_BEAR) |
| **ETHUSDT** | $1,545.08 | ⚪ **CASH** | **-2.53%** | `MACRO_BEAR` | `77%` | `+84.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $66.74 | ⚪ **CASH** | **-2.38%** | `MACRO_BEAR` | `81%` | `+174.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 08:30:46 UTC` | Patrimônio: **$982.98 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,200.00 | 🟠 **HOLD SHORT** | **-5.52%** | `MACRO_BEAR` | `83%` | `+296.1 bps` | Posição SHORT ativa há 26.3h (PnL: +11.20% · Stop ATR: $54,659.79 · MACRO_BEAR) |
| **ETHUSDT** | $1,537.85 | ⚪ **CASH** | **-2.54%** | `MACRO_BEAR` | `77%` | `+84.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $66.18 | ⚪ **CASH** | **-2.40%** | `MACRO_BEAR` | `81%` | `+174.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 08:15:47 UTC` | Patrimônio: **$981.91 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,540.23 | 🟠 **HOLD SHORT** | **-5.50%** | `MACRO_BEAR` | `83%` | `+296.1 bps` | Posição SHORT ativa há 26.0h (PnL: +10.60% · Stop ATR: $54,954.81 · MACRO_BEAR) |
| **ETHUSDT** | $1,543.34 | ⚪ **CASH** | **-2.53%** | `MACRO_BEAR` | `77%` | `+84.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $66.63 | ⚪ **CASH** | **-2.38%** | `MACRO_BEAR` | `81%` | `+174.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 08:00:49 UTC` | Patrimônio: **$982.01 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,506.40 | 🟠 **HOLD SHORT** | **-5.51%** | `MACRO_BEAR` | `83%` | `+296.1 bps` | Posição SHORT ativa há 25.8h (PnL: +10.66% · Stop ATR: $54,923.03 · MACRO_BEAR) |
| **ETHUSDT** | $1,545.04 | ⚪ **CASH** | **-2.53%** | `MACRO_BEAR` | `77%` | `+84.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $66.86 | ⚪ **CASH** | **-2.38%** | `MACRO_BEAR` | `81%` | `+174.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 07:45:49 UTC` | Patrimônio: **$979.97 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,155.20 | 🟠 **HOLD SHORT** | **-5.31%** | `MACRO_BEAR` | `82%` | `+269.3 bps` | Posição SHORT ativa há 25.5h (PnL: +9.51% · Stop ATR: $55,528.56 · MACRO_BEAR) |
| **ETHUSDT** | $1,549.16 | ⚪ **CASH** | **-2.44%** | `MACRO_BEAR` | `77%` | `+70.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.23 | ⚪ **CASH** | **-2.30%** | `MACRO_BEAR` | `80%` | `+166.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 07:30:44 UTC` | Patrimônio: **$978.78 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,534.00 | 🟠 **HOLD SHORT** | **-5.29%** | `MACRO_BEAR` | `82%` | `+269.3 bps` | Posição SHORT ativa há 25.2h (PnL: +8.84% · Stop ATR: $55,546.29 · MACRO_BEAR) |
| **ETHUSDT** | $1,562.97 | ⚪ **CASH** | **-2.41%** | `MACRO_BEAR` | `77%` | `+70.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.98 | ⚪ **CASH** | **-2.27%** | `MACRO_BEAR` | `80%` | `+166.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 07:15:37 UTC` | Patrimônio: **$979.77 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,220.50 | 🟠 **HOLD SHORT** | **-5.31%** | `MACRO_BEAR` | `82%` | `+269.3 bps` | Posição SHORT ativa há 25.0h (PnL: +9.39% · Stop ATR: $55,540.10 · MACRO_BEAR) |
| **ETHUSDT** | $1,556.48 | ⚪ **CASH** | **-2.42%** | `MACRO_BEAR` | `77%` | `+70.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.70 | ⚪ **CASH** | **-2.29%** | `MACRO_BEAR` | `80%` | `+166.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 07:01:01 UTC` | Patrimônio: **$979.74 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,228.96 | 🟠 **HOLD SHORT** | **-5.31%** | `MACRO_BEAR` | `82%` | `+269.3 bps` | Posição SHORT ativa há 24.8h (PnL: +9.38% · Stop ATR: $55,525.66 · MACRO_BEAR) |
| **ETHUSDT** | $1,548.66 | ⚪ **CASH** | **-2.44%** | `MACRO_BEAR` | `77%` | `+70.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.55 | ⚪ **CASH** | **-2.29%** | `MACRO_BEAR` | `80%` | `+166.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 06:45:45 UTC` | Patrimônio: **$975.79 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,482.06 | 🟠 **HOLD SHORT** | **-5.11%** | `MACRO_BEAR` | `83%` | `+274.3 bps` | Posição SHORT ativa há 24.5h (PnL: +7.16% · Stop ATR: $55,513.09 · MACRO_BEAR) |
| **ETHUSDT** | $1,571.47 | ⚪ **CASH** | **-2.32%** | `MACRO_BEAR` | `77%` | `+97.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $68.20 | ⚪ **CASH** | **-2.24%** | `MACRO_BEAR` | `81%` | `+163.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 06:31:00 UTC` | Patrimônio: **$977.45 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,956.02 | 🟠 **HOLD SHORT** | **-5.14%** | `MACRO_BEAR` | `82%` | `+274.3 bps` | Posição SHORT ativa há 24.3h (PnL: +8.09% · Stop ATR: $55,470.41 · MACRO_BEAR) |
| **ETHUSDT** | $1,557.21 | ⚪ **CASH** | **-2.35%** | `MACRO_BEAR` | `77%` | `+97.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.20 | ⚪ **CASH** | **-2.28%** | `MACRO_BEAR` | `80%` | `+163.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 06:15:54 UTC` | Patrimônio: **$977.38 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,978.86 | 🟠 **HOLD SHORT** | **-5.14%** | `MACRO_BEAR` | `82%` | `+274.3 bps` | Posição SHORT ativa há 24.0h (PnL: +8.05% · Stop ATR: $55,466.59 · MACRO_BEAR) |
| **ETHUSDT** | $1,560.04 | ⚪ **CASH** | **-2.34%** | `MACRO_BEAR` | `77%` | `+97.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.37 | ⚪ **CASH** | **-2.27%** | `MACRO_BEAR` | `80%` | `+163.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 06:01:01 UTC` | Patrimônio: **$978.70 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,559.33 | 🟠 **HOLD SHORT** | **-5.16%** | `MACRO_BEAR` | `82%` | `+274.3 bps` | Posição SHORT ativa há 23.8h (PnL: +8.79% · Stop ATR: $55,423.10 · MACRO_BEAR) |
| **ETHUSDT** | $1,548.11 | ⚪ **CASH** | **-2.37%** | `MACRO_BEAR` | `76%` | `+97.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $66.84 | ⚪ **CASH** | **-2.29%** | `MACRO_BEAR` | `80%` | `+163.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 05:45:46 UTC` | Patrimônio: **$977.54 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,926.42 | 🟠 **HOLD SHORT** | **-5.00%** | `MACRO_BEAR` | `82%` | `+297.8 bps` | Posição SHORT ativa há 23.5h (PnL: +8.14% · Stop ATR: $55,446.36 · MACRO_BEAR) |
| **ETHUSDT** | $1,570.84 | ⚪ **CASH** | **-2.23%** | `MACRO_BEAR` | `76%` | `+65.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.27 | ⚪ **CASH** | **-2.21%** | `MACRO_BEAR` | `79%` | `+128.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 05:30:54 UTC` | Patrimônio: **$978.01 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,777.23 | 🟠 **HOLD SHORT** | **-5.01%** | `MACRO_BEAR` | `82%` | `+297.8 bps` | Posição SHORT ativa há 23.3h (PnL: +8.41% · Stop ATR: $55,439.87 · MACRO_BEAR) |
| **ETHUSDT** | $1,574.98 | ⚪ **CASH** | **-2.23%** | `MACRO_BEAR` | `75%` | `+65.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.31 | ⚪ **CASH** | **-2.21%** | `MACRO_BEAR` | `79%` | `+128.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 05:15:52 UTC` | Patrimônio: **$978.93 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,484.82 | 🟠 **HOLD SHORT** | **-5.02%** | `MACRO_BEAR` | `82%` | `+297.8 bps` | Posição SHORT ativa há 23.0h (PnL: +8.92% · Stop ATR: $55,432.88 · MACRO_BEAR) |
| **ETHUSDT** | $1,572.50 | ⚪ **CASH** | **-2.23%** | `MACRO_BEAR` | `75%` | `+65.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.12 | ⚪ **CASH** | **-2.21%** | `MACRO_BEAR` | `80%` | `+128.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 05:00:49 UTC` | Patrimônio: **$978.34 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,673.37 | 🟠 **HOLD SHORT** | **-5.01%** | `MACRO_BEAR` | `82%` | `+297.8 bps` | Posição SHORT ativa há 22.8h (PnL: +8.59% · Stop ATR: $55,412.37 · MACRO_BEAR) |
| **ETHUSDT** | $1,574.39 | ⚪ **CASH** | **-2.23%** | `MACRO_BEAR` | `75%` | `+65.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.40 | ⚪ **CASH** | **-2.20%** | `MACRO_BEAR` | `79%` | `+128.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 04:45:41 UTC` | Patrimônio: **$977.64 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,896.43 | 🟠 **HOLD SHORT** | **-4.86%** | `MACRO_BEAR` | `82%` | `+277.5 bps` | Posição SHORT ativa há 22.5h (PnL: +8.20% · Stop ATR: $55,432.28 · MACRO_BEAR) |
| **ETHUSDT** | $1,581.28 | ⚪ **CASH** | **-2.16%** | `MACRO_BEAR` | `75%` | `+75.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.78 | ⚪ **CASH** | **-2.14%** | `MACRO_BEAR` | `79%` | `+136.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 04:30:41 UTC` | Patrimônio: **$977.05 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,083.22 | 🟠 **HOLD SHORT** | **-4.85%** | `MACRO_BEAR` | `82%` | `+277.5 bps` | Posição SHORT ativa há 22.2h (PnL: +7.87% · Stop ATR: $55,432.28 · MACRO_BEAR) |
| **ETHUSDT** | $1,588.32 | ⚪ **CASH** | **-2.15%** | `MACRO_BEAR` | `75%` | `+75.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.94 | ⚪ **CASH** | **-2.13%** | `MACRO_BEAR` | `79%` | `+136.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 04:15:50 UTC` | Patrimônio: **$977.72 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,869.49 | 🟠 **HOLD SHORT** | **-4.86%** | `MACRO_BEAR` | `82%` | `+277.5 bps` | Posição SHORT ativa há 22.0h (PnL: +8.24% · Stop ATR: $55,418.38 · MACRO_BEAR) |
| **ETHUSDT** | $1,585.44 | ⚪ **CASH** | **-2.16%** | `MACRO_BEAR` | `75%` | `+75.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.84 | ⚪ **CASH** | **-2.14%** | `MACRO_BEAR` | `79%` | `+136.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 04:00:44 UTC` | Patrimônio: **$977.26 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,014.92 | 🟠 **HOLD SHORT** | **-4.86%** | `MACRO_BEAR` | `82%` | `+277.5 bps` | Posição SHORT ativa há 21.7h (PnL: +7.99% · Stop ATR: $55,399.25 · MACRO_BEAR) |
| **ETHUSDT** | $1,587.97 | ⚪ **CASH** | **-2.15%** | `MACRO_BEAR` | `75%` | `+75.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $68.08 | ⚪ **CASH** | **-2.13%** | `MACRO_BEAR` | `79%` | `+136.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 03:45:46 UTC` | Patrimônio: **$976.21 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,348.17 | 🟠 **HOLD SHORT** | **-4.71%** | `MACRO_BEAR` | `82%` | `+275.0 bps` | Posição SHORT ativa há 21.5h (PnL: +7.40% · Stop ATR: $55,415.62 · MACRO_BEAR) |
| **ETHUSDT** | $1,595.67 | ⚪ **CASH** | **-2.11%** | `MACRO_BEAR` | `75%` | `+84.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $68.60 | ⚪ **CASH** | **-2.08%** | `MACRO_BEAR` | `79%` | `+157.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 03:30:47 UTC` | Patrimônio: **$975.48 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,581.54 | 🟠 **HOLD SHORT** | **-4.70%** | `MACRO_BEAR` | `83%` | `+275.0 bps` | Posição SHORT ativa há 21.3h (PnL: +6.98% · Stop ATR: $55,415.62 · MACRO_BEAR) |
| **ETHUSDT** | $1,600.78 | ⚪ **CASH** | **-2.10%** | `MACRO_BEAR` | `76%` | `+84.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $68.93 | ⚪ **CASH** | **-2.07%** | `MACRO_BEAR` | `80%` | `+157.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 03:15:41 UTC` | Patrimônio: **$976.49 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,259.06 | 🟠 **HOLD SHORT** | **-4.71%** | `MACRO_BEAR` | `82%` | `+275.0 bps` | Posição SHORT ativa há 21.0h (PnL: +7.56% · Stop ATR: $55,405.84 · MACRO_BEAR) |
| **ETHUSDT** | $1,593.64 | ⚪ **CASH** | **-2.12%** | `MACRO_BEAR` | `75%` | `+84.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $68.46 | ⚪ **CASH** | **-2.08%** | `MACRO_BEAR` | `79%` | `+157.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 03:00:45 UTC` | Patrimônio: **$976.76 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,176.21 | 🟠 **HOLD SHORT** | **-4.72%** | `MACRO_BEAR` | `82%` | `+275.0 bps` | Posição SHORT ativa há 20.8h (PnL: +7.70% · Stop ATR: $55,379.03 · MACRO_BEAR) |
| **ETHUSDT** | $1,594.69 | ⚪ **CASH** | **-2.11%** | `MACRO_BEAR` | `75%` | `+84.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $68.39 | ⚪ **CASH** | **-2.09%** | `MACRO_BEAR` | `79%` | `+157.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 02:45:52 UTC` | Patrimônio: **$977.58 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,914.19 | 🟠 **HOLD SHORT** | **-4.59%** | `MACRO_BEAR` | `82%` | `+265.3 bps` | Posição SHORT ativa há 20.5h (PnL: +8.17% · Stop ATR: $55,390.98 · MACRO_BEAR) |
| **ETHUSDT** | $1,592.29 | ⚪ **CASH** | **-2.09%** | `MACRO_BEAR` | `75%` | `+89.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $68.03 | ⚪ **CASH** | **-2.08%** | `MACRO_BEAR` | `79%` | `+179.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 02:30:54 UTC` | Patrimônio: **$976.75 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,178.16 | 🟠 **HOLD SHORT** | **-4.58%** | `MACRO_BEAR` | `82%` | `+265.3 bps` | Posição SHORT ativa há 20.3h (PnL: +7.70% · Stop ATR: $55,373.54 · MACRO_BEAR) |
| **ETHUSDT** | $1,600.00 | ⚪ **CASH** | **-2.08%** | `MACRO_BEAR` | `75%` | `+89.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $68.54 | ⚪ **CASH** | **-2.06%** | `MACRO_BEAR` | `79%` | `+179.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 02:15:49 UTC` | Patrimônio: **$976.01 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,413.95 | 🟠 **HOLD SHORT** | **-4.57%** | `MACRO_BEAR` | `82%` | `+265.3 bps` | Posição SHORT ativa há 20.0h (PnL: +7.28% · Stop ATR: $55,354.81 · MACRO_BEAR) |
| **ETHUSDT** | $1,602.99 | ⚪ **CASH** | **-2.07%** | `MACRO_BEAR` | `75%` | `+89.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $68.64 | ⚪ **CASH** | **-2.05%** | `MACRO_BEAR` | `79%` | `+179.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 02:01:04 UTC` | Patrimônio: **$975.60 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,542.09 | 🟠 **HOLD SHORT** | **-4.56%** | `MACRO_BEAR` | `82%` | `+265.3 bps` | Posição SHORT ativa há 19.8h (PnL: +7.05% · Stop ATR: $55,332.69 · MACRO_BEAR) |
| **ETHUSDT** | $1,601.99 | ⚪ **CASH** | **-2.07%** | `MACRO_BEAR` | `75%` | `+89.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $68.67 | ⚪ **CASH** | **-2.05%** | `MACRO_BEAR` | `79%` | `+179.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 01:45:50 UTC` | Patrimônio: **$974.50 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,890.71 | 🟠 **HOLD SHORT** | **-4.42%** | `MACRO_BEAR` | `82%` | `+244.6 bps` | Posição SHORT ativa há 19.5h (PnL: +6.44% · Stop ATR: $55,415.79 · MACRO_BEAR) |
| **ETHUSDT** | $1,608.87 | ⚪ **CASH** | **-2.05%** | `MACRO_BEAR` | `76%` | `+84.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $69.12 | ⚪ **CASH** | **-2.03%** | `MACRO_BEAR` | `80%` | `+210.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 01:30:49 UTC` | Patrimônio: **$973.96 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $53,063.56 | 🟠 **HOLD SHORT** | **-4.41%** | `MACRO_BEAR` | `82%` | `+244.6 bps` | Posição SHORT ativa há 19.3h (PnL: +6.13% · Stop ATR: $55,376.59 · MACRO_BEAR) |
| **ETHUSDT** | $1,611.34 | ⚪ **CASH** | **-2.04%** | `MACRO_BEAR` | `76%` | `+84.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $69.28 | ⚪ **CASH** | **-2.02%** | `MACRO_BEAR` | `80%` | `+210.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 01:15:51 UTC` | Patrimônio: **$973.35 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $53,256.97 | 🟠 **HOLD SHORT** | **-4.40%** | `MACRO_BEAR` | `82%` | `+244.6 bps` | Posição SHORT ativa há 19.0h (PnL: +5.79% · Stop ATR: $55,376.59 · MACRO_BEAR) |
| **ETHUSDT** | $1,616.02 | ⚪ **CASH** | **-2.04%** | `MACRO_BEAR` | `76%` | `+84.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $69.50 | ⚪ **CASH** | **-2.01%** | `MACRO_BEAR` | `80%` | `+210.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-04 01:01:13 UTC` | Patrimônio: **$974.05 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $53,035.59 | 🟠 **HOLD SHORT** | **-4.41%** | `MACRO_BEAR` | `82%` | `+244.6 bps` | Posição SHORT ativa há 18.8h (PnL: +6.18% · Stop ATR: $55,332.09 · MACRO_BEAR) |
| **ETHUSDT** | $1,614.95 | ⚪ **CASH** | **-2.04%** | `MACRO_BEAR` | `76%` | `+84.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $69.42 | ⚪ **CASH** | **-2.01%** | `MACRO_BEAR` | `80%` | `+210.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
