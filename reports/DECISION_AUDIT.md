# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-22 09:45:54 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-22 09:45:54 UTC` | Patrimônio: **$980.93 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,436.99 | 🟠 **HOLD SHORT** | **-0.88%** | `MACRO_BEAR` | `62%` | `-4.2 bps` | Posição SHORT ativa há 8.7h (PnL: -1.18% · Stop ATR: $46,759.25 · MACRO_BEAR) |
| **ETHUSDT** | $1,466.72 | ⚪ **CASH** | **+0.60%** | `MACRO_BEAR` | `76%` | `-1.7 bps` | Tendência neutra (+0.60% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.46 | ⚪ **CASH** | **+0.09%** | `MACRO_BEAR` | `69%` | `-4.9 bps` | Tendência neutra (+0.09% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 09:30:47 UTC` | Patrimônio: **$980.17 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,651.61 | 🟠 **HOLD SHORT** | **-0.87%** | `MACRO_BEAR` | `62%` | `-4.2 bps` | Posição SHORT ativa há 8.5h (PnL: -1.66% · Stop ATR: $46,745.06 · MACRO_BEAR) |
| **ETHUSDT** | $1,477.75 | ⚪ **CASH** | **+0.62%** | `MACRO_BEAR` | `75%` | `-1.7 bps` | Tendência neutra (+0.62% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.72 | ⚪ **CASH** | **+0.10%** | `MACRO_BEAR` | `69%` | `-4.9 bps` | Tendência neutra (+0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 09:15:53 UTC` | Patrimônio: **$980.49 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,562.69 | 🟠 **HOLD SHORT** | **-0.87%** | `MACRO_BEAR` | `62%` | `-4.2 bps` | Posição SHORT ativa há 8.2h (PnL: -1.46% · Stop ATR: $46,742.86 · MACRO_BEAR) |
| **ETHUSDT** | $1,476.73 | ⚪ **CASH** | **+0.62%** | `MACRO_BEAR` | `75%` | `-1.7 bps` | Tendência neutra (+0.62% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.64 | ⚪ **CASH** | **+0.10%** | `MACRO_BEAR` | `69%` | `-4.9 bps` | Tendência neutra (+0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 09:01:05 UTC` | Patrimônio: **$980.44 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,574.38 | 🟠 **HOLD SHORT** | **-0.87%** | `MACRO_BEAR` | `62%` | `-4.2 bps` | Posição SHORT ativa há 8.0h (PnL: -1.49% · Stop ATR: $46,733.76 · MACRO_BEAR) |
| **ETHUSDT** | $1,476.56 | ⚪ **CASH** | **+0.62%** | `MACRO_BEAR` | `75%` | `-1.7 bps` | Tendência neutra (+0.62% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.60 | ⚪ **CASH** | **+0.09%** | `MACRO_BEAR` | `69%` | `-4.9 bps` | Tendência neutra (+0.09% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 08:45:49 UTC` | Patrimônio: **$980.79 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,476.24 | 🟠 **HOLD SHORT** | **-0.89%** | `MACRO_BEAR` | `62%` | `+10.5 bps` | Posição SHORT ativa há 7.7h (PnL: -1.27% · Stop ATR: $46,739.65 · MACRO_BEAR) |
| **ETHUSDT** | $1,468.72 | ⚪ **CASH** | **+0.66%** | `MACRO_BEAR` | `75%` | `-61.7 bps` | Tendência neutra (+0.66% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.38 | ⚪ **CASH** | **+0.12%** | `MACRO_BEAR` | `69%` | `+3.6 bps` | Tendência neutra (+0.12% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 08:30:57 UTC` | Patrimônio: **$981.23 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,350.80 | 🟠 **HOLD SHORT** | **-0.89%** | `MACRO_BEAR` | `61%` | `+10.5 bps` | Posição SHORT ativa há 7.5h (PnL: -0.99% · Stop ATR: $46,720.03 · MACRO_BEAR) |
| **ETHUSDT** | $1,463.38 | ⚪ **CASH** | **+0.65%** | `MACRO_BEAR` | `75%` | `-61.7 bps` | Tendência neutra (+0.65% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.32 | ⚪ **CASH** | **+0.11%** | `MACRO_BEAR` | `69%` | `+3.6 bps` | Tendência neutra (+0.11% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 08:16:04 UTC` | Patrimônio: **$982.29 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,049.49 | 🟠 **HOLD SHORT** | **-0.91%** | `MACRO_BEAR` | `61%` | `+10.5 bps` | Posição SHORT ativa há 7.3h (PnL: -0.32% · Stop ATR: $46,696.74 · MACRO_BEAR) |
| **ETHUSDT** | $1,453.96 | ⚪ **CASH** | **+0.63%** | `MACRO_BEAR` | `75%` | `-61.7 bps` | Tendência neutra (+0.63% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.93 | ⚪ **CASH** | **+0.09%** | `MACRO_BEAR` | `69%` | `+3.6 bps` | Tendência neutra (+0.09% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 08:01:06 UTC` | Patrimônio: **$982.67 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,941.96 | 🟠 **HOLD SHORT** | **-0.92%** | `MACRO_BEAR` | `61%` | `+10.5 bps` | Posição SHORT ativa há 7.0h (PnL: -0.08% · Stop ATR: $46,682.03 · MACRO_BEAR) |
| **ETHUSDT** | $1,452.43 | ⚪ **CASH** | **+0.63%** | `MACRO_BEAR` | `75%` | `-61.7 bps` | Tendência neutra (+0.63% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.98 | ⚪ **CASH** | **+0.10%** | `MACRO_BEAR` | `69%` | `+3.6 bps` | Tendência neutra (+0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 07:45:56 UTC` | Patrimônio: **$982.83 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,898.15 | 🟠 **HOLD SHORT** | **-0.90%** | `MACRO_BEAR` | `62%` | `+10.9 bps` | Posição SHORT ativa há 6.7h (PnL: +0.02% · Stop ATR: $46,726.92 · MACRO_BEAR) |
| **ETHUSDT** | $1,451.48 | ⚪ **CASH** | **+0.72%** | `MACRO_BEAR` | `75%` | `-50.0 bps` | Tendência neutra (+0.72% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.94 | ⚪ **CASH** | **+0.16%** | `MACRO_BEAR` | `69%` | `-5.0 bps` | Tendência neutra (+0.16% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 07:30:54 UTC` | Patrimônio: **$982.79 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,908.50 | 🟠 **HOLD SHORT** | **-0.89%** | `MACRO_BEAR` | `62%` | `+10.9 bps` | Posição SHORT ativa há 6.5h (PnL: -0.00% · Stop ATR: $46,722.83 · MACRO_BEAR) |
| **ETHUSDT** | $1,451.92 | ⚪ **CASH** | **+0.72%** | `MACRO_BEAR` | `75%` | `-50.0 bps` | Tendência neutra (+0.72% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.92 | ⚪ **CASH** | **+0.16%** | `MACRO_BEAR` | `69%` | `-5.0 bps` | Tendência neutra (+0.16% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 07:15:41 UTC` | Patrimônio: **$983.20 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,792.78 | 🟠 **HOLD SHORT** | **-0.90%** | `MACRO_BEAR` | `62%` | `+10.9 bps` | Posição SHORT ativa há 6.2h (PnL: +0.25% · Stop ATR: $46,717.36 · MACRO_BEAR) |
| **ETHUSDT** | $1,449.97 | ⚪ **CASH** | **+0.72%** | `MACRO_BEAR` | `75%` | `-50.0 bps` | Tendência neutra (+0.72% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.73 | ⚪ **CASH** | **+0.15%** | `MACRO_BEAR` | `69%` | `-5.0 bps` | Tendência neutra (+0.15% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 07:00:56 UTC` | Patrimônio: **$983.17 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,800.00 | 🟠 **HOLD SHORT** | **-0.90%** | `MACRO_BEAR` | `62%` | `+10.9 bps` | Posição SHORT ativa há 6.0h (PnL: +0.24% · Stop ATR: $46,712.00 · MACRO_BEAR) |
| **ETHUSDT** | $1,452.37 | ⚪ **CASH** | **+0.73%** | `MACRO_BEAR` | `75%` | `-50.0 bps` | Tendência neutra (+0.73% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.67 | ⚪ **CASH** | **+0.14%** | `MACRO_BEAR` | `69%` | `-5.0 bps` | Tendência neutra (+0.14% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 06:45:55 UTC` | Patrimônio: **$983.43 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,727.87 | 🟠 **HOLD SHORT** | **-0.87%** | `MACRO_BEAR` | `62%` | `+15.4 bps` | Posição SHORT ativa há 5.7h (PnL: +0.40% · Stop ATR: $46,734.45 · MACRO_BEAR) |
| **ETHUSDT** | $1,451.55 | ⚪ **CASH** | **+0.82%** | `MACRO_BEAR` | `75%` | `+3.5 bps` | Tendência neutra (+0.82% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.69 | ⚪ **CASH** | **+0.22%** | `MACRO_BEAR` | `69%` | `+2.1 bps` | Tendência neutra (+0.22% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 06:30:50 UTC` | Patrimônio: **$982.91 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,873.58 | 🟠 **HOLD SHORT** | **-0.86%** | `MACRO_BEAR` | `62%` | `+15.4 bps` | Posição SHORT ativa há 5.5h (PnL: +0.07% · Stop ATR: $46,781.88 · MACRO_BEAR) |
| **ETHUSDT** | $1,460.76 | ⚪ **CASH** | **+0.84%** | `MACRO_BEAR` | `75%` | `+3.5 bps` | Tendência neutra (+0.84% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.88 | ⚪ **CASH** | **+0.23%** | `MACRO_BEAR` | `69%` | `+2.1 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 06:15:50 UTC` | Patrimônio: **$982.76 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,917.51 | 🟠 **HOLD SHORT** | **-0.86%** | `MACRO_BEAR` | `62%` | `+15.4 bps` | Posição SHORT ativa há 5.2h (PnL: -0.02% · Stop ATR: $46,774.94 · MACRO_BEAR) |
| **ETHUSDT** | $1,465.67 | ⚪ **CASH** | **+0.85%** | `MACRO_BEAR` | `75%` | `+3.5 bps` | Tendência neutra (+0.85% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.99 | ⚪ **CASH** | **+0.24%** | `MACRO_BEAR` | `69%` | `+2.1 bps` | Tendência neutra (+0.24% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 06:00:55 UTC` | Patrimônio: **$983.24 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,779.97 | 🟠 **HOLD SHORT** | **-0.87%** | `MACRO_BEAR` | `62%` | `+15.4 bps` | Posição SHORT ativa há 5.0h (PnL: +0.28% · Stop ATR: $46,760.50 · MACRO_BEAR) |
| **ETHUSDT** | $1,459.83 | ⚪ **CASH** | **+0.84%** | `MACRO_BEAR` | `75%` | `+3.5 bps` | Tendência neutra (+0.84% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.73 | ⚪ **CASH** | **+0.22%** | `MACRO_BEAR` | `69%` | `+2.1 bps` | Tendência neutra (+0.22% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 05:45:45 UTC` | Patrimônio: **$982.87 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,885.65 | 🟠 **HOLD SHORT** | **-0.82%** | `MACRO_BEAR` | `63%` | `+6.7 bps` | Posição SHORT ativa há 4.7h (PnL: +0.05% · Stop ATR: $46,848.48 · MACRO_BEAR) |
| **ETHUSDT** | $1,465.11 | ⚪ **CASH** | **+0.94%** | `MACRO_BEAR` | `75%` | `+19.8 bps` | Tendência neutra (+0.94% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.90 | ⚪ **CASH** | **+0.31%** | `MACRO_BEAR` | `69%` | `+33.3 bps` | Tendência neutra (+0.31% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 05:30:54 UTC` | Patrimônio: **$982.51 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,988.39 | 🟠 **HOLD SHORT** | **-0.81%** | `MACRO_BEAR` | `63%` | `+6.7 bps` | Posição SHORT ativa há 4.5h (PnL: -0.18% · Stop ATR: $46,836.32 · MACRO_BEAR) |
| **ETHUSDT** | $1,468.14 | ⚪ **CASH** | **+0.95%** | `MACRO_BEAR` | `75%` | `+19.8 bps` | Tendência neutra (+0.95% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.02 | ⚪ **CASH** | **+0.32%** | `MACRO_BEAR` | `69%` | `+33.3 bps` | Tendência neutra (+0.32% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 05:15:41 UTC` | Patrimônio: **$980.25 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,630.74 | 🟠 **HOLD SHORT** | **-0.77%** | `MACRO_BEAR` | `62%` | `+6.7 bps` | Posição SHORT ativa há 4.2h (PnL: -1.61% · Stop ATR: $46,790.39 · MACRO_BEAR) |
| **ETHUSDT** | $1,492.47 | ⚪ **CASH** | **+1.00%** | `MACRO_BEAR` | `74%` | `+19.8 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando reset de tendência |
| **SOLUSDT** | $57.83 | ⚪ **CASH** | **+0.36%** | `MACRO_BEAR` | `68%` | `+33.3 bps` | Tendência neutra (+0.36% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 05:00:59 UTC` | Patrimônio: **$980.31 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,611.20 | 🟠 **HOLD SHORT** | **-0.77%** | `MACRO_BEAR` | `62%` | `+6.7 bps` | Posição SHORT ativa há 4.0h (PnL: -1.57% · Stop ATR: $46,784.57 · MACRO_BEAR) |
| **ETHUSDT** | $1,490.93 | ⚪ **CASH** | **+0.99%** | `MACRO_BEAR` | `74%` | `+19.8 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando reset de tendência |
| **SOLUSDT** | $57.80 | ⚪ **CASH** | **+0.36%** | `MACRO_BEAR` | `68%` | `+33.3 bps` | Tendência neutra (+0.36% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 04:45:42 UTC` | Patrimônio: **$980.08 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,676.42 | 🟠 **HOLD SHORT** | **-0.78%** | `MACRO_BEAR` | `62%` | `-13.8 bps` | Posição SHORT ativa há 3.7h (PnL: -1.71% · Stop ATR: $46,812.62 · MACRO_BEAR) |
| **ETHUSDT** | $1,495.66 | ⚪ **CASH** | **+1.04%** | `MACRO_BEAR` | `74%` | `+1.5 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando reset de tendência |
| **SOLUSDT** | $58.00 | ⚪ **CASH** | **+0.40%** | `MACRO_BEAR` | `68%` | `+18.6 bps` | Tendência neutra (+0.40% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 04:30:57 UTC` | Patrimônio: **$979.96 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,712.00 | 🟠 **HOLD SHORT** | **-0.78%** | `MACRO_BEAR` | `62%` | `-13.8 bps` | Posição SHORT ativa há 3.5h (PnL: -1.79% · Stop ATR: $46,804.90 · MACRO_BEAR) |
| **ETHUSDT** | $1,498.46 | ⚪ **CASH** | **+1.05%** | `MACRO_BEAR` | `74%` | `+1.5 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando reset de tendência |
| **SOLUSDT** | $57.97 | ⚪ **CASH** | **+0.40%** | `MACRO_BEAR` | `68%` | `+18.6 bps` | Tendência neutra (+0.40% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 04:15:51 UTC` | Patrimônio: **$979.35 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,885.41 | 🟠 **HOLD SHORT** | **-0.77%** | `MACRO_BEAR` | `62%` | `-13.8 bps` | Posição SHORT ativa há 3.2h (PnL: -2.18% · Stop ATR: $46,800.80 · MACRO_BEAR) |
| **ETHUSDT** | $1,507.60 | ⚪ **CASH** | **+1.07%** | `MACRO_BEAR` | `73%` | `+1.5 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando reset de tendência |
| **SOLUSDT** | $58.22 | ⚪ **CASH** | **+0.41%** | `MACRO_BEAR` | `68%` | `+18.6 bps` | Tendência neutra (+0.41% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 04:00:49 UTC` | Patrimônio: **$979.45 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,856.55 | 🟠 **HOLD SHORT** | **-0.77%** | `MACRO_BEAR` | `62%` | `-13.8 bps` | Posição SHORT ativa há 3.0h (PnL: -2.12% · Stop ATR: $46,792.31 · MACRO_BEAR) |
| **ETHUSDT** | $1,508.20 | ⚪ **CASH** | **+1.07%** | `MACRO_BEAR` | `73%` | `+1.5 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando reset de tendência |
| **SOLUSDT** | $58.17 | ⚪ **CASH** | **+0.41%** | `MACRO_BEAR` | `68%` | `+18.6 bps` | Tendência neutra (+0.41% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 03:45:46 UTC` | Patrimônio: **$979.94 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,716.21 | 🟠 **HOLD SHORT** | **-0.80%** | `MACRO_BEAR` | `62%` | `-3.1 bps` | Posição SHORT ativa há 2.7h (PnL: -1.80% · Stop ATR: $46,804.69 · MACRO_BEAR) |
| **ETHUSDT** | $1,505.53 | ⚪ **CASH** | **+1.07%** | `MACRO_BEAR` | `73%` | `-3.3 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando reset de tendência |
| **SOLUSDT** | $58.00 | ⚪ **CASH** | **+0.42%** | `MACRO_BEAR` | `68%` | `+8.0 bps` | Tendência neutra (+0.42% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 03:30:51 UTC` | Patrimônio: **$979.95 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,714.69 | 🟠 **HOLD SHORT** | **-0.80%** | `MACRO_BEAR` | `62%` | `-3.1 bps` | Posição SHORT ativa há 2.5h (PnL: -1.80% · Stop ATR: $46,801.65 · MACRO_BEAR) |
| **ETHUSDT** | $1,508.94 | ⚪ **CASH** | **+1.08%** | `MACRO_BEAR` | `73%` | `-3.3 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando reset de tendência |
| **SOLUSDT** | $58.10 | ⚪ **CASH** | **+0.42%** | `MACRO_BEAR` | `68%` | `+8.0 bps` | Tendência neutra (+0.42% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 03:15:40 UTC` | Patrimônio: **$979.75 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,772.08 | 🟠 **HOLD SHORT** | **-0.80%** | `MACRO_BEAR` | `62%` | `-3.1 bps` | Posição SHORT ativa há 2.2h (PnL: -1.93% · Stop ATR: $46,801.54 · MACRO_BEAR) |
| **ETHUSDT** | $1,513.03 | ⚪ **CASH** | **+1.09%** | `MACRO_BEAR` | `74%` | `-3.3 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando reset de tendência |
| **SOLUSDT** | $58.26 | ⚪ **CASH** | **+0.43%** | `MACRO_BEAR` | `68%` | `+8.0 bps` | Tendência neutra (+0.43% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 03:00:50 UTC` | Patrimônio: **$980.82 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,468.68 | 🟠 **HOLD SHORT** | **-0.81%** | `MACRO_BEAR` | `62%` | `-3.1 bps` | Posição SHORT ativa há 2.0h (PnL: -1.25% · Stop ATR: $46,774.27 · MACRO_BEAR) |
| **ETHUSDT** | $1,504.22 | ⚪ **CASH** | **+1.07%** | `MACRO_BEAR` | `73%` | `-3.3 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando reset de tendência |
| **SOLUSDT** | $57.93 | ⚪ **CASH** | **+0.41%** | `MACRO_BEAR` | `68%` | `+8.0 bps` | Tendência neutra (+0.41% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 02:45:49 UTC` | Patrimônio: **$980.50 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,559.20 | 🟠 **HOLD SHORT** | **-0.81%** | `MACRO_BEAR` | `62%` | `+13.9 bps` | Posição SHORT ativa há 1.7h (PnL: -1.45% · Stop ATR: $46,796.85 · MACRO_BEAR) |
| **ETHUSDT** | $1,506.39 | ⚪ **CASH** | **+1.09%** | `MACRO_BEAR` | `74%` | `-2.7 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando reset de tendência |
| **SOLUSDT** | $58.18 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `68%` | `+12.9 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 02:31:01 UTC` | Patrimônio: **$981.23 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,351.01 | 🟠 **HOLD SHORT** | **-0.82%** | `MACRO_BEAR` | `62%` | `+13.9 bps` | Posição SHORT ativa há 1.5h (PnL: -0.99% · Stop ATR: $46,780.92 · MACRO_BEAR) |
| **ETHUSDT** | $1,495.42 | ⚪ **CASH** | **+1.07%** | `MACRO_BEAR` | `73%` | `-2.7 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando reset de tendência |
| **SOLUSDT** | $57.81 | ⚪ **CASH** | **+0.44%** | `MACRO_BEAR` | `68%` | `+12.9 bps` | Tendência neutra (+0.44% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 02:15:47 UTC` | Patrimônio: **$982.40 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,020.00 | 🟠 **HOLD SHORT** | **-0.84%** | `MACRO_BEAR` | `62%` | `+13.9 bps` | Posição SHORT ativa há 1.2h (PnL: -0.25% · Stop ATR: $46,761.82 · MACRO_BEAR) |
| **ETHUSDT** | $1,486.01 | ⚪ **CASH** | **+1.05%** | `MACRO_BEAR` | `73%` | `-2.7 bps` | Tendência neutra (+1.05% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.47 | ⚪ **CASH** | **+0.42%** | `MACRO_BEAR` | `68%` | `+12.9 bps` | Tendência neutra (+0.42% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 02:01:02 UTC` | Patrimônio: **$982.05 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,118.80 | 🟠 **HOLD SHORT** | **-0.84%** | `MACRO_BEAR` | `62%` | `+13.9 bps` | Posição SHORT ativa há 1.0h (PnL: -0.47% · Stop ATR: $46,756.91 · MACRO_BEAR) |
| **ETHUSDT** | $1,489.69 | ⚪ **CASH** | **+1.06%** | `MACRO_BEAR` | `73%` | `-2.7 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando reset de tendência |
| **SOLUSDT** | $57.67 | ⚪ **CASH** | **+0.43%** | `MACRO_BEAR` | `68%` | `+12.9 bps` | Tendência neutra (+0.43% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 01:45:56 UTC` | Patrimônio: **$982.99 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,851.26 | 🟠 **HOLD SHORT** | **-0.83%** | `MACRO_BEAR` | `62%` | `+15.2 bps` | Posição SHORT ativa há 0.7h (PnL: +0.12% · Stop ATR: $46,777.43 · MACRO_BEAR) |
| **ETHUSDT** | $1,479.90 | ⚪ **CASH** | **+1.08%** | `MACRO_BEAR` | `73%` | `-8.9 bps` | Tendência neutra (+1.08% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.47 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `68%` | `+14.3 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 01:31:01 UTC` | Patrimônio: **$982.94 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,866.17 | 🟠 **HOLD SHORT** | **-0.83%** | `MACRO_BEAR` | `62%` | `+15.2 bps` | Posição SHORT ativa há 0.5h (PnL: +0.09% · Stop ATR: $46,791.06 · MACRO_BEAR) |
| **ETHUSDT** | $1,478.64 | ⚪ **CASH** | **+1.08%** | `MACRO_BEAR` | `73%` | `-8.9 bps` | Tendência neutra (+1.08% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.48 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `68%` | `+14.3 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 01:15:46 UTC` | Patrimônio: **$982.70 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,934.88 | 🟠 **HOLD SHORT** | **-0.82%** | `MACRO_BEAR` | `62%` | `+15.2 bps` | Posição SHORT ativa há 0.2h (PnL: -0.06% · Stop ATR: $46,831.45 · MACRO_BEAR) |
| **ETHUSDT** | $1,482.01 | ⚪ **CASH** | **+1.09%** | `MACRO_BEAR` | `73%` | `-8.9 bps` | Tendência neutra (+1.09% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.62 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `68%` | `+14.3 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 01:00:59 UTC` | Patrimônio: **$982.80 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,906.56 | 🔴 **SHORT** | **-0.82%** | `MACRO_BEAR` | `62%` | `+15.2 bps` | Entrada CTA SHORT 1x [A Favor do Macro] · Spread EMA48/168: -0.82% · Peso: 16.1% · Stop ATR: $46,825.10 |
| **ETHUSDT** | $1,480.95 | ⚪ **CASH** | **+1.09%** | `MACRO_BEAR` | `73%` | `-8.9 bps` | Tendência neutra (+1.09% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.70 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `68%` | `+14.3 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
