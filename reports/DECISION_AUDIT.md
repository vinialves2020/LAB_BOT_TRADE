# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-02 02:45:48 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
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

---

### 🕒 Ciclo `2026-12-01 21:45:53 UTC` | Patrimônio: **$973.89 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,343.59 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `51%` | `-46.5 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,679.91 | ⚪ **CASH** | **-0.13%** | `MACRO_BEAR` | `57%` | `-34.6 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.24 | 🟡 **HOLD LONG** | **+1.10%** | `MACRO_BEAR` | `60%` | `+30.3 bps` | Posição LONG ativa há 9.0h (PnL: -0.83% · Stop ATR: $70.05 · MACRO_BEAR) |

---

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
