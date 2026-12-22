# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-22 21:01:14 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-22 21:01:14 UTC` | Patrimônio: **$975.50 USDT** (Caixa: `$975.50`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,942.53 | 🚪 **CLOSE** | **-0.67%** | `MACRO_BEAR` | `66%` | `-13.9 bps` | Chandelier ATR(5.5x) SHORT acionado (stop $46,932.21 · melhor +0.40% · realizou -4.53%) |
| **ETHUSDT** | $1,524.45 | ⚪ **CASH** | **+0.28%** | `MACRO_BEAR` | `78%` | `+16.4 bps` | Tendência neutra (+0.28% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.73 | ⚪ **CASH** | **+0.00%** | `MACRO_BEAR` | `73%` | `+79.4 bps` | Tendência neutra (+0.00% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 20:46:06 UTC` | Patrimônio: **$976.52 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,686.21 | 🟠 **HOLD SHORT** | **-0.79%** | `MACRO_BEAR` | `64%` | `+22.5 bps` | Posição SHORT ativa há 19.8h (PnL: -3.96% · Stop ATR: $46,930.93 · MACRO_BEAR) |
| **ETHUSDT** | $1,515.30 | ⚪ **CASH** | **+0.20%** | `MACRO_BEAR` | `77%` | `+3.2 bps` | Tendência neutra (+0.20% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.44 | ⚪ **CASH** | **-0.11%** | `MACRO_BEAR` | `71%` | `+16.8 bps` | Tendência neutra (-0.11% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 20:31:02 UTC` | Patrimônio: **$977.78 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,330.24 | 🟠 **HOLD SHORT** | **-0.82%** | `MACRO_BEAR` | `62%` | `+22.5 bps` | Posição SHORT ativa há 19.5h (PnL: -3.17% · Stop ATR: $46,913.36 · MACRO_BEAR) |
| **ETHUSDT** | $1,499.34 | ⚪ **CASH** | **+0.17%** | `MACRO_BEAR` | `76%` | `+3.2 bps` | Tendência neutra (+0.17% dentro do buffer ±0.80%) |
| **SOLUSDT** | $58.89 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `70%` | `+16.8 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 20:15:55 UTC` | Patrimônio: **$980.83 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,465.72 | 🟠 **HOLD SHORT** | **-0.87%** | `MACRO_BEAR` | `60%` | `+22.5 bps` | Posição SHORT ativa há 19.2h (PnL: -1.25% · Stop ATR: $46,829.76 · MACRO_BEAR) |
| **ETHUSDT** | $1,479.94 | ⚪ **CASH** | **+0.13%** | `MACRO_BEAR` | `75%` | `+3.2 bps` | Tendência neutra (+0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $58.03 | ⚪ **CASH** | **-0.18%** | `MACRO_BEAR` | `69%` | `+16.8 bps` | Tendência neutra (-0.18% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 20:00:57 UTC` | Patrimônio: **$980.80 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,473.00 | 🟠 **HOLD SHORT** | **-0.87%** | `MACRO_BEAR` | `60%` | `+22.5 bps` | Posição SHORT ativa há 19.0h (PnL: -1.26% · Stop ATR: $46,823.50 · MACRO_BEAR) |
| **ETHUSDT** | $1,483.38 | ⚪ **CASH** | **+0.14%** | `MACRO_BEAR` | `75%` | `+3.2 bps` | Tendência neutra (+0.14% dentro do buffer ±0.80%) |
| **SOLUSDT** | $58.08 | ⚪ **CASH** | **-0.18%** | `MACRO_BEAR` | `69%` | `+16.8 bps` | Tendência neutra (-0.18% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 19:45:57 UTC` | Patrimônio: **$981.34 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,320.68 | 🟠 **HOLD SHORT** | **-0.89%** | `MACRO_BEAR` | `60%` | `+22.1 bps` | Posição SHORT ativa há 18.7h (PnL: -0.92% · Stop ATR: $46,823.62 · MACRO_BEAR) |
| **ETHUSDT** | $1,478.74 | ⚪ **CASH** | **+0.14%** | `MACRO_BEAR` | `75%` | `+8.1 bps` | Tendência neutra (+0.14% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.57 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `69%` | `+2.0 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 19:30:44 UTC` | Patrimônio: **$981.48 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,280.58 | 🟠 **HOLD SHORT** | **-0.89%** | `MACRO_BEAR` | `60%` | `+22.1 bps` | Posição SHORT ativa há 18.5h (PnL: -0.83% · Stop ATR: $46,820.48 · MACRO_BEAR) |
| **ETHUSDT** | $1,474.43 | ⚪ **CASH** | **+0.13%** | `MACRO_BEAR` | `75%` | `+8.1 bps` | Tendência neutra (+0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.53 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `69%` | `+2.0 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 19:15:54 UTC` | Patrimônio: **$981.71 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,216.22 | 🟠 **HOLD SHORT** | **-0.90%** | `MACRO_BEAR` | `60%` | `+22.1 bps` | Posição SHORT ativa há 18.2h (PnL: -0.69% · Stop ATR: $46,820.14 · MACRO_BEAR) |
| **ETHUSDT** | $1,472.44 | ⚪ **CASH** | **+0.13%** | `MACRO_BEAR` | `75%` | `+8.1 bps` | Tendência neutra (+0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.43 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `69%` | `+2.0 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 19:01:00 UTC` | Patrimônio: **$981.29 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,334.57 | 🟠 **HOLD SHORT** | **-0.89%** | `MACRO_BEAR` | `60%` | `+22.1 bps` | Posição SHORT ativa há 18.0h (PnL: -0.95% · Stop ATR: $46,810.01 · MACRO_BEAR) |
| **ETHUSDT** | $1,477.62 | ⚪ **CASH** | **+0.14%** | `MACRO_BEAR` | `75%` | `+8.1 bps` | Tendência neutra (+0.14% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.53 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `69%` | `+2.0 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 18:45:51 UTC` | Patrimônio: **$981.42 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,297.47 | 🟠 **HOLD SHORT** | **-0.89%** | `MACRO_BEAR` | `60%` | `+27.3 bps` | Posição SHORT ativa há 17.7h (PnL: -0.87% · Stop ATR: $46,824.16 · MACRO_BEAR) |
| **ETHUSDT** | $1,472.77 | ⚪ **CASH** | **+0.16%** | `MACRO_BEAR` | `75%` | `-1.2 bps` | Tendência neutra (+0.16% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.48 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `69%` | `+30.3 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 18:30:55 UTC` | Patrimônio: **$981.72 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,211.56 | 🟠 **HOLD SHORT** | **-0.90%** | `MACRO_BEAR` | `60%` | `+27.3 bps` | Posição SHORT ativa há 17.5h (PnL: -0.68% · Stop ATR: $46,818.77 · MACRO_BEAR) |
| **ETHUSDT** | $1,468.84 | ⚪ **CASH** | **+0.15%** | `MACRO_BEAR` | `75%` | `-1.2 bps` | Tendência neutra (+0.15% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.26 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `69%` | `+30.3 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 18:15:56 UTC` | Patrimônio: **$982.23 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,068.13 | 🟠 **HOLD SHORT** | **-0.91%** | `MACRO_BEAR` | `60%` | `+27.3 bps` | Posição SHORT ativa há 17.2h (PnL: -0.36% · Stop ATR: $46,809.75 · MACRO_BEAR) |
| **ETHUSDT** | $1,462.48 | ⚪ **CASH** | **+0.14%** | `MACRO_BEAR` | `75%` | `-1.2 bps` | Tendência neutra (+0.14% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.01 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `69%` | `+30.3 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 18:00:56 UTC` | Patrimônio: **$982.23 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,069.01 | 🟠 **HOLD SHORT** | **-0.91%** | `MACRO_BEAR` | `60%` | `+27.3 bps` | Posição SHORT ativa há 17.0h (PnL: -0.36% · Stop ATR: $46,803.23 · MACRO_BEAR) |
| **ETHUSDT** | $1,462.37 | ⚪ **CASH** | **+0.14%** | `MACRO_BEAR` | `75%` | `-1.2 bps` | Tendência neutra (+0.14% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.00 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `69%` | `+30.3 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 17:45:50 UTC` | Patrimônio: **$982.05 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,118.80 | 🟠 **HOLD SHORT** | **-0.89%** | `MACRO_BEAR` | `60%` | `+23.8 bps` | Posição SHORT ativa há 16.7h (PnL: -0.47% · Stop ATR: $46,828.68 · MACRO_BEAR) |
| **ETHUSDT** | $1,463.26 | ⚪ **CASH** | **+0.19%** | `MACRO_BEAR` | `75%` | `-2.3 bps` | Tendência neutra (+0.19% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.22 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `69%` | `+42.9 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 17:31:10 UTC` | Patrimônio: **$982.31 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,045.79 | 🟠 **HOLD SHORT** | **-0.89%** | `MACRO_BEAR` | `61%` | `+23.8 bps` | Posição SHORT ativa há 16.5h (PnL: -0.31% · Stop ATR: $46,827.68 · MACRO_BEAR) |
| **ETHUSDT** | $1,459.82 | ⚪ **CASH** | **+0.19%** | `MACRO_BEAR` | `75%` | `-2.3 bps` | Tendência neutra (+0.19% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.97 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `69%` | `+42.9 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 17:15:57 UTC` | Patrimônio: **$981.84 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,179.31 | 🟠 **HOLD SHORT** | **-0.88%** | `MACRO_BEAR` | `60%` | `+23.8 bps` | Posição SHORT ativa há 16.2h (PnL: -0.61% · Stop ATR: $46,811.85 · MACRO_BEAR) |
| **ETHUSDT** | $1,467.92 | ⚪ **CASH** | **+0.20%** | `MACRO_BEAR` | `75%` | `-2.3 bps` | Tendência neutra (+0.20% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.34 | ⚪ **CASH** | **-0.15%** | `MACRO_BEAR` | `69%` | `+42.9 bps` | Tendência neutra (-0.15% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 17:00:52 UTC` | Patrimônio: **$981.21 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,358.36 | 🟠 **HOLD SHORT** | **-0.87%** | `MACRO_BEAR` | `60%` | `+23.8 bps` | Posição SHORT ativa há 16.0h (PnL: -1.01% · Stop ATR: $46,799.01 · MACRO_BEAR) |
| **ETHUSDT** | $1,469.69 | ⚪ **CASH** | **+0.21%** | `MACRO_BEAR` | `75%` | `-2.3 bps` | Tendência neutra (+0.21% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.45 | ⚪ **CASH** | **-0.15%** | `MACRO_BEAR` | `69%` | `+42.9 bps` | Tendência neutra (-0.15% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 16:45:39 UTC` | Patrimônio: **$980.90 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,445.74 | 🟠 **HOLD SHORT** | **-0.87%** | `MACRO_BEAR` | `60%` | `+19.1 bps` | Posição SHORT ativa há 15.7h (PnL: -1.20% · Stop ATR: $46,846.02 · MACRO_BEAR) |
| **ETHUSDT** | $1,472.87 | ⚪ **CASH** | **+0.26%** | `MACRO_BEAR` | `75%` | `+2.4 bps` | Tendência neutra (+0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.56 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `69%` | `+34.9 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 16:31:01 UTC` | Patrimônio: **$981.39 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,307.26 | 🟠 **HOLD SHORT** | **-0.88%** | `MACRO_BEAR` | `60%` | `+19.1 bps` | Posição SHORT ativa há 15.5h (PnL: -0.89% · Stop ATR: $46,846.02 · MACRO_BEAR) |
| **ETHUSDT** | $1,470.62 | ⚪ **CASH** | **+0.25%** | `MACRO_BEAR` | `75%` | `+2.4 bps` | Tendência neutra (+0.25% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.42 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `69%` | `+34.9 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 16:15:56 UTC` | Patrimônio: **$981.48 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,279.61 | 🟠 **HOLD SHORT** | **-0.88%** | `MACRO_BEAR` | `60%` | `+19.1 bps` | Posição SHORT ativa há 15.2h (PnL: -0.83% · Stop ATR: $46,846.02 · MACRO_BEAR) |
| **ETHUSDT** | $1,467.47 | ⚪ **CASH** | **+0.25%** | `MACRO_BEAR` | `75%` | `+2.4 bps` | Tendência neutra (+0.25% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.23 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `69%` | `+34.9 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 16:00:54 UTC` | Patrimônio: **$980.49 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,562.33 | 🟠 **HOLD SHORT** | **-0.86%** | `MACRO_BEAR` | `60%` | `+19.1 bps` | Posição SHORT ativa há 15.0h (PnL: -1.46% · Stop ATR: $46,817.40 · MACRO_BEAR) |
| **ETHUSDT** | $1,476.69 | ⚪ **CASH** | **+0.26%** | `MACRO_BEAR` | `75%` | `+2.4 bps` | Tendência neutra (+0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.68 | ⚪ **CASH** | **-0.11%** | `MACRO_BEAR` | `69%` | `+34.9 bps` | Tendência neutra (-0.11% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 15:45:52 UTC` | Patrimônio: **$980.41 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,584.11 | 🟠 **HOLD SHORT** | **-0.87%** | `MACRO_BEAR` | `60%` | `+19.5 bps` | Posição SHORT ativa há 14.7h (PnL: -1.51% · Stop ATR: $46,825.58 · MACRO_BEAR) |
| **ETHUSDT** | $1,476.23 | ⚪ **CASH** | **+0.30%** | `MACRO_BEAR` | `75%` | `+7.4 bps` | Tendência neutra (+0.30% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.66 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `69%` | `+19.9 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 15:30:53 UTC` | Patrimônio: **$981.17 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,369.31 | 🟠 **HOLD SHORT** | **-0.89%** | `MACRO_BEAR` | `60%` | `+19.5 bps` | Posição SHORT ativa há 14.5h (PnL: -1.03% · Stop ATR: $46,820.35 · MACRO_BEAR) |
| **ETHUSDT** | $1,468.55 | ⚪ **CASH** | **+0.28%** | `MACRO_BEAR` | `75%` | `+7.4 bps` | Tendência neutra (+0.28% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.33 | ⚪ **CASH** | **-0.11%** | `MACRO_BEAR` | `69%` | `+19.9 bps` | Tendência neutra (-0.11% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 15:15:54 UTC` | Patrimônio: **$980.69 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,504.75 | 🟠 **HOLD SHORT** | **-0.88%** | `MACRO_BEAR` | `60%` | `+19.5 bps` | Posição SHORT ativa há 14.2h (PnL: -1.33% · Stop ATR: $46,809.01 · MACRO_BEAR) |
| **ETHUSDT** | $1,471.69 | ⚪ **CASH** | **+0.29%** | `MACRO_BEAR` | `75%` | `+7.4 bps` | Tendência neutra (+0.29% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.54 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `69%` | `+19.9 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 15:00:53 UTC` | Patrimônio: **$980.73 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,493.63 | 🟠 **HOLD SHORT** | **-0.88%** | `MACRO_BEAR` | `60%` | `+19.5 bps` | Posição SHORT ativa há 14.0h (PnL: -1.31% · Stop ATR: $46,801.62 · MACRO_BEAR) |
| **ETHUSDT** | $1,473.96 | ⚪ **CASH** | **+0.29%** | `MACRO_BEAR` | `75%` | `+7.4 bps` | Tendência neutra (+0.29% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.64 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `69%` | `+19.9 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 14:45:54 UTC` | Patrimônio: **$980.97 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,426.50 | 🟠 **HOLD SHORT** | **-0.89%** | `MACRO_BEAR` | `60%` | `+11.4 bps` | Posição SHORT ativa há 13.7h (PnL: -1.16% · Stop ATR: $46,810.85 · MACRO_BEAR) |
| **ETHUSDT** | $1,474.43 | ⚪ **CASH** | **+0.33%** | `MACRO_BEAR` | `75%` | `+4.7 bps` | Tendência neutra (+0.33% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.57 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `69%` | `+31.4 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 14:30:58 UTC` | Patrimônio: **$980.80 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,474.21 | 🟠 **HOLD SHORT** | **-0.89%** | `MACRO_BEAR` | `60%` | `+11.4 bps` | Posição SHORT ativa há 13.5h (PnL: -1.26% · Stop ATR: $46,810.85 · MACRO_BEAR) |
| **ETHUSDT** | $1,479.74 | ⚪ **CASH** | **+0.34%** | `MACRO_BEAR` | `75%` | `+4.7 bps` | Tendência neutra (+0.34% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.62 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `69%` | `+31.4 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 14:15:52 UTC` | Patrimônio: **$981.04 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,406.32 | 🟠 **HOLD SHORT** | **-0.89%** | `MACRO_BEAR` | `60%` | `+11.4 bps` | Posição SHORT ativa há 13.2h (PnL: -1.11% · Stop ATR: $46,803.72 · MACRO_BEAR) |
| **ETHUSDT** | $1,477.09 | ⚪ **CASH** | **+0.34%** | `MACRO_BEAR` | `75%` | `+4.7 bps` | Tendência neutra (+0.34% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.52 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `69%` | `+31.4 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 14:01:03 UTC` | Patrimônio: **$981.89 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,162.99 | 🟠 **HOLD SHORT** | **-0.91%** | `MACRO_BEAR` | `60%` | `+11.4 bps` | Posição SHORT ativa há 13.0h (PnL: -0.57% · Stop ATR: $46,787.01 · MACRO_BEAR) |
| **ETHUSDT** | $1,468.15 | ⚪ **CASH** | **+0.32%** | `MACRO_BEAR` | `75%` | `+4.7 bps` | Tendência neutra (+0.32% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.19 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `69%` | `+31.4 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 13:45:51 UTC` | Patrimônio: **$981.88 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,167.74 | 🟠 **HOLD SHORT** | **-0.90%** | `MACRO_BEAR` | `61%` | `+4.9 bps` | Posição SHORT ativa há 12.7h (PnL: -0.58% · Stop ATR: $46,791.86 · MACRO_BEAR) |
| **ETHUSDT** | $1,465.15 | ⚪ **CASH** | **+0.37%** | `MACRO_BEAR` | `75%` | `+9.2 bps` | Tendência neutra (+0.37% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.19 | ⚪ **CASH** | **-0.06%** | `MACRO_BEAR` | `69%` | `+2.5 bps` | Tendência neutra (-0.06% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 13:30:59 UTC` | Patrimônio: **$981.67 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,225.78 | 🟠 **HOLD SHORT** | **-0.89%** | `MACRO_BEAR` | `61%` | `+4.9 bps` | Posição SHORT ativa há 12.5h (PnL: -0.71% · Stop ATR: $46,791.34 · MACRO_BEAR) |
| **ETHUSDT** | $1,469.20 | ⚪ **CASH** | **+0.38%** | `MACRO_BEAR` | `75%` | `+9.2 bps` | Tendência neutra (+0.38% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.19 | ⚪ **CASH** | **-0.06%** | `MACRO_BEAR` | `69%` | `+2.5 bps` | Tendência neutra (-0.06% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 13:15:47 UTC` | Patrimônio: **$981.80 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,189.44 | 🟠 **HOLD SHORT** | **-0.89%** | `MACRO_BEAR` | `61%` | `+4.9 bps` | Posição SHORT ativa há 12.2h (PnL: -0.63% · Stop ATR: $46,789.99 · MACRO_BEAR) |
| **ETHUSDT** | $1,463.70 | ⚪ **CASH** | **+0.37%** | `MACRO_BEAR` | `75%` | `+9.2 bps` | Tendência neutra (+0.37% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.08 | ⚪ **CASH** | **-0.07%** | `MACRO_BEAR` | `69%` | `+2.5 bps` | Tendência neutra (-0.07% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 13:01:00 UTC` | Patrimônio: **$981.73 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,208.83 | 🟠 **HOLD SHORT** | **-0.89%** | `MACRO_BEAR` | `61%` | `+4.9 bps` | Posição SHORT ativa há 12.0h (PnL: -0.67% · Stop ATR: $46,784.27 · MACRO_BEAR) |
| **ETHUSDT** | $1,464.10 | ⚪ **CASH** | **+0.37%** | `MACRO_BEAR` | `75%` | `+9.2 bps` | Tendência neutra (+0.37% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.28 | ⚪ **CASH** | **-0.06%** | `MACRO_BEAR` | `69%` | `+2.5 bps` | Tendência neutra (-0.06% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 12:45:56 UTC` | Patrimônio: **$981.42 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,298.93 | 🟠 **HOLD SHORT** | **-0.88%** | `MACRO_BEAR` | `61%` | `+11.0 bps` | Posição SHORT ativa há 11.7h (PnL: -0.87% · Stop ATR: $46,792.73 · MACRO_BEAR) |
| **ETHUSDT** | $1,466.60 | ⚪ **CASH** | **+0.43%** | `MACRO_BEAR` | `75%` | `+13.0 bps` | Tendência neutra (+0.43% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.33 | ⚪ **CASH** | **-0.02%** | `MACRO_BEAR` | `69%` | `+5.3 bps` | Tendência neutra (-0.02% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 12:31:15 UTC` | Patrimônio: **$980.67 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,510.76 | 🟠 **HOLD SHORT** | **-0.87%** | `MACRO_BEAR` | `61%` | `+11.0 bps` | Posição SHORT ativa há 11.5h (PnL: -1.35% · Stop ATR: $46,790.35 · MACRO_BEAR) |
| **ETHUSDT** | $1,471.55 | ⚪ **CASH** | **+0.44%** | `MACRO_BEAR` | `75%` | `+13.0 bps` | Tendência neutra (+0.44% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.45 | ⚪ **CASH** | **-0.01%** | `MACRO_BEAR` | `69%` | `+5.3 bps` | Tendência neutra (-0.01% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-22 12:16:02 UTC` | Patrimônio: **$981.09 USDT** (Caixa: `$824.49`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,390.98 | 🟠 **HOLD SHORT** | **-0.87%** | `MACRO_BEAR` | `61%` | `+11.0 bps` | Posição SHORT ativa há 11.3h (PnL: -1.08% · Stop ATR: $46,782.36 · MACRO_BEAR) |
| **ETHUSDT** | $1,471.70 | ⚪ **CASH** | **+0.44%** | `MACRO_BEAR` | `75%` | `+13.0 bps` | Tendência neutra (+0.44% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.42 | ⚪ **CASH** | **-0.01%** | `MACRO_BEAR` | `69%` | `+5.3 bps` | Tendência neutra (-0.01% dentro do buffer ±0.80%) |
