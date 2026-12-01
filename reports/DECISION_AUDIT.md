# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-01 21:30:54 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-01 21:30:54 UTC` | Patrimônio: **$973.95 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,358.01 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `51%` | `-46.5 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,681.40 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `57%` | `-34.6 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.30 | 🟡 **HOLD LONG** | **+1.11%** | `MACRO_BEAR` | `60%` | `+30.3 bps` | Posição LONG ativa há 8.8h (PnL: -0.74% · Stop ATR: $70.06 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 21:15:52 UTC` | Patrimônio: **$973.95 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,265.52 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `51%` | `-46.5 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,678.43 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `57%` | `-34.6 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.30 | 🟡 **HOLD LONG** | **+1.11%** | `MACRO_BEAR` | `60%` | `+30.3 bps` | Posição LONG ativa há 8.5h (PnL: -0.74% · Stop ATR: $70.06 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 21:00:49 UTC` | Patrimônio: **$974.04 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,417.70 | ⚪ **CASH** | **-0.07%** | `MACRO_BEAR` | `51%` | `-46.5 bps` | Tendência neutra (-0.07% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,682.38 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `57%` | `-34.6 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.40 | 🟡 **HOLD LONG** | **+1.11%** | `MACRO_BEAR` | `60%` | `+30.3 bps` | Posição LONG ativa há 8.3h (PnL: -0.61% · Stop ATR: $70.07 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 20:45:44 UTC` | Patrimônio: **$974.35 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,592.97 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `51%` | `-32.2 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,687.62 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `57%` | `-36.4 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.71 | 🟡 **HOLD LONG** | **+1.09%** | `MACRO_BEAR` | `60%` | `+33.1 bps` | Posição LONG ativa há 8.0h (PnL: -0.19% · Stop ATR: $70.07 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 20:30:55 UTC` | Patrimônio: **$974.16 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,540.01 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `51%` | `-32.2 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,685.98 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `57%` | `-36.4 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.52 | 🟡 **HOLD LONG** | **+1.08%** | `MACRO_BEAR` | `60%` | `+33.1 bps` | Posição LONG ativa há 7.8h (PnL: -0.45% · Stop ATR: $70.07 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 20:15:51 UTC` | Patrimônio: **$974.13 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,536.01 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `51%` | `-32.2 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,686.90 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `57%` | `-36.4 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.49 | 🟡 **HOLD LONG** | **+1.08%** | `MACRO_BEAR` | `60%` | `+33.1 bps` | Posição LONG ativa há 7.5h (PnL: -0.49% · Stop ATR: $70.07 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 20:01:03 UTC` | Patrimônio: **$974.37 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,674.01 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `51%` | `-32.2 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,689.20 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `57%` | `-36.4 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.73 | 🟡 **HOLD LONG** | **+1.09%** | `MACRO_BEAR` | `60%` | `+33.1 bps` | Posição LONG ativa há 7.3h (PnL: -0.16% · Stop ATR: $70.09 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 19:45:51 UTC` | Patrimônio: **$974.40 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,742.51 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `51%` | `-41.3 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,691.13 | ⚪ **CASH** | **-0.15%** | `MACRO_BEAR` | `57%` | `-35.8 bps` | Tendência neutra (-0.15% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.76 | 🟡 **HOLD LONG** | **+1.06%** | `MACRO_BEAR` | `60%` | `+39.1 bps` | Posição LONG ativa há 7.0h (PnL: -0.12% · Stop ATR: $70.07 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 19:31:00 UTC` | Patrimônio: **$974.32 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,755.67 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `51%` | `-41.3 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,690.81 | ⚪ **CASH** | **-0.15%** | `MACRO_BEAR` | `57%` | `-35.8 bps` | Tendência neutra (-0.15% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.68 | 🟡 **HOLD LONG** | **+1.05%** | `MACRO_BEAR` | `60%` | `+39.1 bps` | Posição LONG ativa há 6.8h (PnL: -0.23% · Stop ATR: $70.07 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 19:15:36 UTC` | Patrimônio: **$974.37 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,814.01 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `51%` | `-41.3 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,691.94 | ⚪ **CASH** | **-0.15%** | `MACRO_BEAR` | `57%` | `-35.8 bps` | Tendência neutra (-0.15% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.73 | 🟡 **HOLD LONG** | **+1.05%** | `MACRO_BEAR` | `60%` | `+39.1 bps` | Posição LONG ativa há 6.5h (PnL: -0.16% · Stop ATR: $70.08 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 19:00:47 UTC` | Patrimônio: **$974.40 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,817.30 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `51%` | `-41.3 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,691.37 | ⚪ **CASH** | **-0.15%** | `MACRO_BEAR` | `57%` | `-35.8 bps` | Tendência neutra (-0.15% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.77 | 🟡 **HOLD LONG** | **+1.06%** | `MACRO_BEAR` | `60%` | `+39.1 bps` | Posição LONG ativa há 6.2h (PnL: -0.11% · Stop ATR: $70.09 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 18:45:49 UTC` | Patrimônio: **$974.46 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,824.84 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `51%` | `-15.5 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,691.75 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `57%` | `-22.4 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.83 | 🟡 **HOLD LONG** | **+1.02%** | `MACRO_BEAR` | `60%` | `+26.5 bps` | Posição LONG ativa há 6.0h (PnL: -0.03% · Stop ATR: $70.08 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 18:30:58 UTC` | Patrimônio: **$973.85 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,520.08 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `51%` | `-15.5 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,682.83 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `57%` | `-22.4 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.20 | 🟡 **HOLD LONG** | **+0.99%** | `MACRO_BEAR` | `60%` | `+26.5 bps` | Posição LONG ativa há 5.8h (PnL: -0.88% · Stop ATR: $70.14 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 18:15:42 UTC` | Patrimônio: **$973.72 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,420.01 | ⚪ **CASH** | **-0.15%** | `MACRO_BEAR` | `51%` | `-15.5 bps` | Tendência neutra (-0.15% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,680.83 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `57%` | `-22.4 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.07 | 🟡 **HOLD LONG** | **+0.99%** | `MACRO_BEAR` | `60%` | `+26.5 bps` | Posição LONG ativa há 5.5h (PnL: -1.06% · Stop ATR: $70.14 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 18:00:55 UTC` | Patrimônio: **$973.75 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,520.31 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `51%` | `-15.5 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,681.60 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `57%` | `-22.4 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.10 | 🟡 **HOLD LONG** | **+0.99%** | `MACRO_BEAR` | `60%` | `+26.5 bps` | Posição LONG ativa há 5.3h (PnL: -1.02% · Stop ATR: $70.16 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 17:45:43 UTC` | Patrimônio: **$974.00 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,697.96 | ⚪ **CASH** | **-0.15%** | `MACRO_BEAR` | `51%` | `+7.6 bps` | Tendência neutra (-0.15% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,689.16 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `57%` | `-17.0 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.35 | 🟡 **HOLD LONG** | **+0.98%** | `MACRO_BEAR` | `60%` | `+22.3 bps` | Posição LONG ativa há 5.0h (PnL: -0.68% · Stop ATR: $70.14 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 17:30:45 UTC` | Patrimônio: **$973.95 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,678.97 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `51%` | `+7.6 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,688.07 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `57%` | `-17.0 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.30 | 🟡 **HOLD LONG** | **+0.98%** | `MACRO_BEAR` | `60%` | `+22.3 bps` | Posição LONG ativa há 4.7h (PnL: -0.74% · Stop ATR: $70.14 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 17:15:55 UTC` | Patrimônio: **$973.97 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,782.00 | ⚪ **CASH** | **-0.15%** | `MACRO_BEAR` | `51%` | `+7.6 bps` | Tendência neutra (-0.15% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,689.62 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `57%` | `-17.0 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.32 | 🟡 **HOLD LONG** | **+0.98%** | `MACRO_BEAR` | `60%` | `+22.3 bps` | Posição LONG ativa há 4.5h (PnL: -0.72% · Stop ATR: $70.15 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 17:01:07 UTC` | Patrimônio: **$973.90 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,660.01 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `51%` | `+7.6 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,685.63 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `57%` | `-17.0 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.25 | 🟡 **HOLD LONG** | **+0.98%** | `MACRO_BEAR` | `60%` | `+22.3 bps` | Posição LONG ativa há 4.3h (PnL: -0.81% · Stop ATR: $70.16 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 16:45:50 UTC` | Patrimônio: **$974.05 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,759.66 | ⚪ **CASH** | **-0.18%** | `MACRO_BEAR` | `52%` | `-3.0 bps` | Tendência neutra (-0.18% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,686.93 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `57%` | `-27.4 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.41 | 🟡 **HOLD LONG** | **+0.96%** | `MACRO_BEAR` | `60%` | `+32.3 bps` | Posição LONG ativa há 4.0h (PnL: -0.60% · Stop ATR: $70.11 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 16:31:00 UTC` | Patrimônio: **$973.90 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,681.03 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `52%` | `-3.0 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,688.10 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `57%` | `-27.4 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.25 | 🟡 **HOLD LONG** | **+0.95%** | `MACRO_BEAR` | `60%` | `+32.3 bps` | Posição LONG ativa há 3.8h (PnL: -0.81% · Stop ATR: $70.11 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 16:15:45 UTC` | Patrimônio: **$973.97 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,956.16 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `52%` | `-3.0 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,695.43 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `57%` | `-27.4 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.32 | 🟡 **HOLD LONG** | **+0.95%** | `MACRO_BEAR` | `60%` | `+32.3 bps` | Posição LONG ativa há 3.5h (PnL: -0.72% · Stop ATR: $70.12 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 16:00:52 UTC` | Patrimônio: **$974.11 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $61,044.50 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `52%` | `-3.0 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,700.06 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `57%` | `-27.4 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.47 | 🟡 **HOLD LONG** | **+0.96%** | `MACRO_BEAR` | `60%` | `+32.3 bps` | Posição LONG ativa há 3.3h (PnL: -0.51% · Stop ATR: $70.15 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 15:45:44 UTC` | Patrimônio: **$974.02 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,937.04 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `52%` | `+22.2 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,699.32 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `57%` | `-25.8 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.37 | 🟡 **HOLD LONG** | **+0.92%** | `MACRO_BEAR` | `60%` | `+19.4 bps` | Posição LONG ativa há 3.0h (PnL: -0.65% · Stop ATR: $70.12 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 15:30:54 UTC` | Patrimônio: **$973.84 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,888.01 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `52%` | `+22.2 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,697.16 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `57%` | `-25.8 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.19 | 🟡 **HOLD LONG** | **+0.91%** | `MACRO_BEAR` | `60%` | `+19.4 bps` | Posição LONG ativa há 2.8h (PnL: -0.89% · Stop ATR: $70.12 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 15:15:55 UTC` | Patrimônio: **$973.64 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,598.83 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `52%` | `+22.2 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,694.73 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `57%` | `-25.8 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.98 | 🟡 **HOLD LONG** | **+0.91%** | `MACRO_BEAR` | `60%` | `+19.4 bps` | Posição LONG ativa há 2.5h (PnL: -1.18% · Stop ATR: $70.13 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 15:01:02 UTC` | Patrimônio: **$974.02 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,854.25 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `52%` | `+22.2 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,700.27 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `57%` | `-25.8 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.37 | 🟡 **HOLD LONG** | **+0.92%** | `MACRO_BEAR` | `60%` | `+19.4 bps` | Posição LONG ativa há 2.3h (PnL: -0.65% · Stop ATR: $70.16 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 14:45:53 UTC` | Patrimônio: **$973.94 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,690.01 | ⚪ **CASH** | **-0.29%** | `MACRO_BEAR` | `52%` | `+22.1 bps` | Tendência neutra (-0.29% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,700.91 | ⚪ **CASH** | **-0.29%** | `MACRO_BEAR` | `57%` | `-28.9 bps` | Tendência neutra (-0.29% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.29 | 🟡 **HOLD LONG** | **+0.87%** | `MACRO_BEAR` | `61%` | `+13.2 bps` | Posição LONG ativa há 2.0h (PnL: -0.76% · Stop ATR: $70.18 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 14:30:58 UTC` | Patrimônio: **$973.49 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,325.58 | ⚪ **CASH** | **-0.31%** | `MACRO_BEAR` | `52%` | `+22.1 bps` | Tendência neutra (-0.31% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,689.60 | ⚪ **CASH** | **-0.31%** | `MACRO_BEAR` | `58%` | `-28.9 bps` | Tendência neutra (-0.31% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.83 | 🟡 **HOLD LONG** | **+0.85%** | `MACRO_BEAR` | `61%` | `+13.2 bps` | Posição LONG ativa há 1.8h (PnL: -1.38% · Stop ATR: $70.20 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 14:15:48 UTC` | Patrimônio: **$973.67 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,475.90 | ⚪ **CASH** | **-0.30%** | `MACRO_BEAR` | `52%` | `+22.1 bps` | Tendência neutra (-0.30% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,695.53 | ⚪ **CASH** | **-0.30%** | `MACRO_BEAR` | `57%` | `-28.9 bps` | Tendência neutra (-0.30% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.02 | 🟡 **HOLD LONG** | **+0.86%** | `MACRO_BEAR` | `61%` | `+13.2 bps` | Posição LONG ativa há 1.5h (PnL: -1.12% · Stop ATR: $70.21 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 14:01:00 UTC` | Patrimônio: **$973.68 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,543.35 | ⚪ **CASH** | **-0.30%** | `MACRO_BEAR` | `52%` | `+22.1 bps` | Tendência neutra (-0.30% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,697.81 | ⚪ **CASH** | **-0.30%** | `MACRO_BEAR` | `57%` | `-28.9 bps` | Tendência neutra (-0.30% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.03 | 🟡 **HOLD LONG** | **+0.86%** | `MACRO_BEAR` | `61%` | `+13.2 bps` | Posição LONG ativa há 1.3h (PnL: -1.11% · Stop ATR: $70.23 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 13:45:50 UTC` | Patrimônio: **$974.03 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,711.88 | ⚪ **CASH** | **-0.33%** | `MACRO_BEAR` | `52%` | `-0.4 bps` | Tendência neutra (-0.33% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,703.83 | ⚪ **CASH** | **-0.34%** | `MACRO_BEAR` | `57%` | `-32.7 bps` | Tendência neutra (-0.34% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.38 | 🟡 **HOLD LONG** | **+0.84%** | `MACRO_BEAR` | `60%` | `+16.4 bps` | Posição LONG ativa há 1.0h (PnL: -0.64% · Stop ATR: $70.21 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 13:30:57 UTC` | Patrimônio: **$974.13 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,938.71 | ⚪ **CASH** | **-0.31%** | `MACRO_BEAR` | `52%` | `-0.4 bps` | Tendência neutra (-0.31% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,709.92 | ⚪ **CASH** | **-0.33%** | `MACRO_BEAR` | `57%` | `-32.7 bps` | Tendência neutra (-0.33% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.49 | 🟡 **HOLD LONG** | **+0.85%** | `MACRO_BEAR` | `60%` | `+16.4 bps` | Posição LONG ativa há 0.8h (PnL: -0.49% · Stop ATR: $70.21 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 13:15:38 UTC` | Patrimônio: **$974.49 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $61,079.94 | ⚪ **CASH** | **-0.31%** | `MACRO_BEAR` | `52%` | `-0.4 bps` | Tendência neutra (-0.31% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,716.10 | ⚪ **CASH** | **-0.32%** | `MACRO_BEAR` | `57%` | `-32.7 bps` | Tendência neutra (-0.32% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.86 | 🟡 **HOLD LONG** | **+0.86%** | `MACRO_BEAR` | `60%` | `+16.4 bps` | Posição LONG ativa há 0.5h (PnL: +0.01% · Stop ATR: $70.24 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 13:00:55 UTC` | Patrimônio: **$974.56 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $61,173.86 | ⚪ **CASH** | **-0.30%** | `MACRO_BEAR` | `52%` | `-0.4 bps` | Tendência neutra (-0.30% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,716.13 | ⚪ **CASH** | **-0.32%** | `MACRO_BEAR` | `57%` | `-32.7 bps` | Tendência neutra (-0.32% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.93 | 🟡 **HOLD LONG** | **+0.87%** | `MACRO_BEAR` | `60%` | `+16.4 bps` | Posição LONG ativa há 0.3h (PnL: +0.11% · Stop ATR: $70.26 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-01 12:45:50 UTC` | Patrimônio: **$974.48 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $61,217.93 | ⚪ **CASH** | **-0.37%** | `MACRO_BEAR` | `52%` | `+11.6 bps` | Tendência neutra (-0.37% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,714.13 | ⚪ **CASH** | **-0.41%** | `MACRO_BEAR` | `57%` | `-36.4 bps` | Tendência neutra (-0.41% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.85 | 🟢 **LONG** | **+0.80%** | `MACRO_BEAR` | `61%` | `+5.8 bps` | Entrada CTA LONG 1x [Contra-Macro (45%)] · Spread EMA48/168: +0.80% · Peso: 7.4% · Stop ATR: $70.14 |
