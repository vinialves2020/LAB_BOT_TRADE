# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-02 06:45:46 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-02 06:45:46 UTC` | Patrimônio: **$973.04 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,912.01 | ⚪ **CASH** | **-0.18%** | `MACRO_BEAR` | `52%` | `+62.2 bps` | Tendência neutra (-0.18% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,668.01 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `57%` | `-1.6 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.37 | 🟡 **HOLD LONG** | **+0.97%** | `MACRO_BEAR` | `59%` | `+34.1 bps` | Posição LONG ativa há 18.0h (PnL: -2.00% · Stop ATR: $69.92 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 06:30:42 UTC` | Patrimônio: **$973.04 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,900.01 | ⚪ **CASH** | **-0.18%** | `MACRO_BEAR` | `52%` | `+62.2 bps` | Tendência neutra (-0.18% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,668.50 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `57%` | `-1.6 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.37 | 🟡 **HOLD LONG** | **+0.97%** | `MACRO_BEAR` | `59%` | `+34.1 bps` | Posição LONG ativa há 17.7h (PnL: -2.00% · Stop ATR: $69.93 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 06:15:45 UTC` | Patrimônio: **$973.08 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,903.84 | ⚪ **CASH** | **-0.18%** | `MACRO_BEAR` | `52%` | `+62.2 bps` | Tendência neutra (-0.18% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,669.15 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `57%` | `-1.6 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.41 | 🟡 **HOLD LONG** | **+0.97%** | `MACRO_BEAR` | `59%` | `+34.1 bps` | Posição LONG ativa há 17.5h (PnL: -1.95% · Stop ATR: $69.94 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 06:00:51 UTC` | Patrimônio: **$973.02 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,881.95 | ⚪ **CASH** | **-0.18%** | `MACRO_BEAR` | `52%` | `+62.2 bps` | Tendência neutra (-0.18% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,668.97 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `57%` | `-1.6 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.35 | 🟡 **HOLD LONG** | **+0.96%** | `MACRO_BEAR` | `59%` | `+34.1 bps` | Posição LONG ativa há 17.3h (PnL: -2.03% · Stop ATR: $69.94 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 05:45:51 UTC` | Patrimônio: **$973.19 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,003.01 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `51%` | `+26.3 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,672.31 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `57%` | `-11.4 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.52 | 🟡 **HOLD LONG** | **+0.99%** | `MACRO_BEAR` | `59%` | `+32.9 bps` | Posição LONG ativa há 17.0h (PnL: -1.80% · Stop ATR: $69.93 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 05:30:51 UTC` | Patrimônio: **$973.43 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,194.91 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `51%` | `+26.3 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,676.93 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `57%` | `-11.4 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.77 | 🟡 **HOLD LONG** | **+1.00%** | `MACRO_BEAR` | `59%` | `+32.9 bps` | Posição LONG ativa há 16.8h (PnL: -1.46% · Stop ATR: $69.94 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 05:15:37 UTC` | Patrimônio: **$973.33 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,123.61 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `51%` | `+26.3 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,673.08 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `57%` | `-11.4 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.67 | 🟡 **HOLD LONG** | **+0.99%** | `MACRO_BEAR` | `59%` | `+32.9 bps` | Posição LONG ativa há 16.5h (PnL: -1.60% · Stop ATR: $69.95 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 05:00:50 UTC` | Patrimônio: **$973.40 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,143.80 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `51%` | `+26.3 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,673.63 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `57%` | `-11.4 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.74 | 🟡 **HOLD LONG** | **+1.00%** | `MACRO_BEAR` | `59%` | `+32.9 bps` | Posição LONG ativa há 16.3h (PnL: -1.50% · Stop ATR: $69.96 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 04:45:51 UTC` | Patrimônio: **$973.54 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,219.90 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `52%` | `+15.1 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,676.39 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `57%` | `+5.6 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.88 | 🟡 **HOLD LONG** | **+1.00%** | `MACRO_BEAR` | `59%` | `+33.3 bps` | Posição LONG ativa há 16.0h (PnL: -1.31% · Stop ATR: $69.92 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 04:30:51 UTC` | Patrimônio: **$973.33 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,072.66 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `51%` | `+15.1 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,672.80 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `57%` | `+5.6 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.67 | 🟡 **HOLD LONG** | **+1.00%** | `MACRO_BEAR` | `59%` | `+33.3 bps` | Posição LONG ativa há 15.8h (PnL: -1.60% · Stop ATR: $69.92 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 04:15:46 UTC` | Patrimônio: **$973.37 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,034.01 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `51%` | `+15.1 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,672.24 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `57%` | `+5.6 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.71 | 🟡 **HOLD LONG** | **+1.00%** | `MACRO_BEAR` | `59%` | `+33.3 bps` | Posição LONG ativa há 15.5h (PnL: -1.54% · Stop ATR: $69.93 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 04:00:43 UTC` | Patrimônio: **$973.13 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,860.01 | ⚪ **CASH** | **-0.18%** | `MACRO_BEAR` | `51%` | `+15.1 bps` | Tendência neutra (-0.18% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,665.16 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `57%` | `+5.6 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.46 | 🟡 **HOLD LONG** | **+0.99%** | `MACRO_BEAR` | `59%` | `+33.3 bps` | Posição LONG ativa há 15.2h (PnL: -1.88% · Stop ATR: $69.96 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 03:45:52 UTC` | Patrimônio: **$972.97 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,757.93 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `51%` | `+6.6 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,661.31 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `57%` | `+7.7 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.30 | 🟡 **HOLD LONG** | **+1.00%** | `MACRO_BEAR` | `60%` | `+31.3 bps` | Posição LONG ativa há 15.0h (PnL: -2.10% · Stop ATR: $69.95 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 03:30:50 UTC` | Patrimônio: **$972.89 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,709.72 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `51%` | `+6.6 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,662.01 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `57%` | `+7.7 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.21 | 🟡 **HOLD LONG** | **+0.99%** | `MACRO_BEAR` | `60%` | `+31.3 bps` | Posição LONG ativa há 14.8h (PnL: -2.22% · Stop ATR: $69.97 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 03:15:50 UTC` | Patrimônio: **$972.94 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,647.06 | ⚪ **CASH** | **-0.18%** | `MACRO_BEAR` | `51%` | `+6.6 bps` | Tendência neutra (-0.18% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,659.95 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `57%` | `+7.7 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.27 | 🟡 **HOLD LONG** | **+0.99%** | `MACRO_BEAR` | `60%` | `+31.3 bps` | Posição LONG ativa há 14.5h (PnL: -2.14% · Stop ATR: $69.98 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 03:00:46 UTC` | Patrimônio: **$972.96 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,742.61 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `51%` | `+6.6 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,662.18 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `57%` | `+7.7 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.29 | 🟡 **HOLD LONG** | **+0.99%** | `MACRO_BEAR` | `60%` | `+31.3 bps` | Posição LONG ativa há 14.2h (PnL: -2.11% · Stop ATR: $69.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 02:45:48 UTC` | Patrimônio: **$973.18 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,856.01 | ⚪ **CASH** | **-0.15%** | `MACRO_BEAR` | `51%` | `-18.9 bps` | Tendência neutra (-0.15% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,666.17 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `57%` | `+0.6 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.51 | 🟡 **HOLD LONG** | **+1.02%** | `MACRO_BEAR` | `60%` | `+21.4 bps` | Posição LONG ativa há 14.0h (PnL: -1.81% · Stop ATR: $69.96 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 02:30:49 UTC` | Patrimônio: **$973.04 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,741.15 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `51%` | `-18.9 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,660.43 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `57%` | `+0.6 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.37 | 🟡 **HOLD LONG** | **+1.02%** | `MACRO_BEAR` | `60%` | `+21.4 bps` | Posição LONG ativa há 13.8h (PnL: -2.00% · Stop ATR: $69.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 02:15:46 UTC` | Patrimônio: **$972.92 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,709.99 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `51%` | `-18.9 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,659.96 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `57%` | `+0.6 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.24 | 🟡 **HOLD LONG** | **+1.01%** | `MACRO_BEAR` | `60%` | `+21.4 bps` | Posição LONG ativa há 13.5h (PnL: -2.18% · Stop ATR: $69.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 02:00:56 UTC` | Patrimônio: **$972.91 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,732.31 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `51%` | `-18.9 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,661.87 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `57%` | `+0.6 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.23 | 🟡 **HOLD LONG** | **+1.01%** | `MACRO_BEAR` | `60%` | `+21.4 bps` | Posição LONG ativa há 13.3h (PnL: -2.19% · Stop ATR: $70.00 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 01:45:37 UTC` | Patrimônio: **$972.89 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,731.21 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `51%` | `-19.8 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,662.11 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `57%` | `-3.1 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.21 | 🟡 **HOLD LONG** | **+1.04%** | `MACRO_BEAR` | `60%` | `+19.9 bps` | Posição LONG ativa há 13.0h (PnL: -2.22% · Stop ATR: $69.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 01:30:43 UTC` | Patrimônio: **$973.01 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,789.44 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `51%` | `-19.8 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,662.17 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `57%` | `-3.1 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.34 | 🟡 **HOLD LONG** | **+1.04%** | `MACRO_BEAR` | `60%` | `+19.9 bps` | Posição LONG ativa há 12.7h (PnL: -2.04% · Stop ATR: $69.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 01:15:47 UTC` | Patrimônio: **$973.01 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,730.04 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `51%` | `-19.8 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,661.22 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `57%` | `-3.1 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.34 | 🟡 **HOLD LONG** | **+1.04%** | `MACRO_BEAR` | `60%` | `+19.9 bps` | Posição LONG ativa há 12.5h (PnL: -2.04% · Stop ATR: $69.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 01:00:48 UTC` | Patrimônio: **$973.17 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,785.05 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `51%` | `-19.8 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,663.42 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `57%` | `-3.1 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.50 | 🟡 **HOLD LONG** | **+1.05%** | `MACRO_BEAR` | `60%` | `+19.9 bps` | Posição LONG ativa há 12.2h (PnL: -1.83% · Stop ATR: $70.01 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 00:45:38 UTC` | Patrimônio: **$973.16 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,792.01 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `52%` | `-25.1 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,662.36 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `57%` | `+23.0 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.49 | 🟡 **HOLD LONG** | **+1.06%** | `MACRO_BEAR` | `60%` | `+30.7 bps` | Posição LONG ativa há 12.0h (PnL: -1.84% · Stop ATR: $69.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 00:30:54 UTC` | Patrimônio: **$973.08 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,737.53 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `52%` | `-25.1 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,662.99 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `57%` | `+23.0 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.41 | 🟡 **HOLD LONG** | **+1.06%** | `MACRO_BEAR` | `60%` | `+30.7 bps` | Posição LONG ativa há 11.8h (PnL: -1.95% · Stop ATR: $70.00 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 00:15:56 UTC` | Patrimônio: **$973.25 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,836.88 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `52%` | `-25.1 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,664.79 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `57%` | `+23.0 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.58 | 🟡 **HOLD LONG** | **+1.06%** | `MACRO_BEAR` | `60%` | `+30.7 bps` | Posição LONG ativa há 11.5h (PnL: -1.72% · Stop ATR: $70.00 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 00:00:50 UTC` | Patrimônio: **$973.22 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,729.03 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `52%` | `-25.1 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,663.78 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `57%` | `+23.0 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.55 | 🟡 **HOLD LONG** | **+1.06%** | `MACRO_BEAR` | `60%` | `+30.7 bps` | Posição LONG ativa há 11.3h (PnL: -1.76% · Stop ATR: $70.02 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 23:45:47 UTC` | Patrimônio: **$973.20 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,562.11 | ⚪ **CASH** | **-0.12%** | `MACRO_BEAR` | `52%` | `-41.6 bps` | Tendência neutra (-0.12% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,661.02 | ⚪ **CASH** | **-0.18%** | `MACRO_BEAR` | `57%` | `+25.3 bps` | Tendência neutra (-0.18% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.53 | 🟡 **HOLD LONG** | **+1.08%** | `MACRO_BEAR` | `60%` | `+28.3 bps` | Posição LONG ativa há 11.0h (PnL: -1.79% · Stop ATR: $69.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 23:30:52 UTC` | Patrimônio: **$973.37 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,684.26 | ⚪ **CASH** | **-0.11%** | `MACRO_BEAR` | `52%` | `-41.6 bps` | Tendência neutra (-0.11% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,664.94 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `57%` | `+25.3 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.71 | 🟡 **HOLD LONG** | **+1.08%** | `MACRO_BEAR` | `60%` | `+28.3 bps` | Posição LONG ativa há 10.8h (PnL: -1.54% · Stop ATR: $69.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 23:15:51 UTC` | Patrimônio: **$973.31 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,790.00 | ⚪ **CASH** | **-0.11%** | `MACRO_BEAR` | `52%` | `-41.6 bps` | Tendência neutra (-0.11% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,664.72 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `57%` | `+25.3 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.65 | 🟡 **HOLD LONG** | **+1.08%** | `MACRO_BEAR` | `60%` | `+28.3 bps` | Posição LONG ativa há 10.5h (PnL: -1.62% · Stop ATR: $69.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 23:01:01 UTC` | Patrimônio: **$973.28 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,945.43 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `52%` | `-41.6 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,665.84 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `57%` | `+25.3 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.61 | 🟡 **HOLD LONG** | **+1.08%** | `MACRO_BEAR` | `60%` | `+28.3 bps` | Posição LONG ativa há 10.3h (PnL: -1.68% · Stop ATR: $70.00 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 22:45:43 UTC` | Patrimônio: **$972.84 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,648.56 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `52%` | `-50.2 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,652.63 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `58%` | `-14.5 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.16 | 🟡 **HOLD LONG** | **+1.08%** | `MACRO_BEAR` | `61%` | `+23.7 bps` | Posição LONG ativa há 10.0h (PnL: -2.29% · Stop ATR: $69.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 22:30:51 UTC` | Patrimônio: **$973.68 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,260.24 | ⚪ **CASH** | **-0.07%** | `MACRO_BEAR` | `51%` | `-50.2 bps` | Tendência neutra (-0.07% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,676.46 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `57%` | `-14.5 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.03 | 🟡 **HOLD LONG** | **+1.11%** | `MACRO_BEAR` | `60%` | `+23.7 bps` | Posição LONG ativa há 9.8h (PnL: -1.11% · Stop ATR: $70.06 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 22:15:39 UTC` | Patrimônio: **$973.75 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,311.26 | ⚪ **CASH** | **-0.07%** | `MACRO_BEAR` | `51%` | `-50.2 bps` | Tendência neutra (-0.07% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,678.28 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `57%` | `-14.5 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.10 | 🟡 **HOLD LONG** | **+1.11%** | `MACRO_BEAR` | `60%` | `+23.7 bps` | Posição LONG ativa há 9.5h (PnL: -1.02% · Stop ATR: $70.06 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 22:00:56 UTC` | Patrimônio: **$973.82 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,347.05 | ⚪ **CASH** | **-0.07%** | `MACRO_BEAR` | `51%` | `-50.2 bps` | Tendência neutra (-0.07% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,679.09 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `57%` | `-14.5 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.17 | 🟡 **HOLD LONG** | **+1.12%** | `MACRO_BEAR` | `60%` | `+23.7 bps` | Posição LONG ativa há 9.3h (PnL: -0.92% · Stop ATR: $70.07 · MACRO_BEAR) |
