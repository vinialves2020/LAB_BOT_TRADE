# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-02 15:16:02 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-02 15:16:02 UTC` | Patrimônio: **$972.65 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,414.00 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `50%` | `+0.4 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,663.97 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `56%` | `+79.5 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $71.97 | 🟡 **HOLD LONG** | **+0.84%** | `MACRO_BEAR` | `57%` | `+35.1 bps` | Posição LONG ativa há 26.5h (PnL: -2.55% · Stop ATR: $70.14 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 15:01:05 UTC` | Patrimônio: **$972.86 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,576.00 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `50%` | `+0.4 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,668.75 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `56%` | `+79.5 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.18 | 🟡 **HOLD LONG** | **+0.85%** | `MACRO_BEAR` | `57%` | `+35.1 bps` | Posição LONG ativa há 26.3h (PnL: -2.26% · Stop ATR: $70.17 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 14:45:51 UTC` | Patrimônio: **$972.66 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,518.01 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `50%` | `+25.1 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,666.00 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `56%` | `+34.0 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $71.98 | 🟡 **HOLD LONG** | **+0.86%** | `MACRO_BEAR` | `57%` | `+32.0 bps` | Posição LONG ativa há 26.0h (PnL: -2.53% · Stop ATR: $70.15 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 14:30:57 UTC` | Patrimônio: **$972.90 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,570.01 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `50%` | `+25.1 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,668.87 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `56%` | `+34.0 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.22 | 🟡 **HOLD LONG** | **+0.87%** | `MACRO_BEAR` | `57%` | `+32.0 bps` | Posição LONG ativa há 25.8h (PnL: -2.21% · Stop ATR: $70.15 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 14:15:54 UTC` | Patrimônio: **$972.68 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,416.72 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `50%` | `+25.1 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,664.20 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `56%` | `+34.0 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.00 | 🟡 **HOLD LONG** | **+0.86%** | `MACRO_BEAR` | `57%` | `+32.0 bps` | Posição LONG ativa há 25.5h (PnL: -2.51% · Stop ATR: $70.15 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 14:00:53 UTC` | Patrimônio: **$973.20 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,866.51 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `50%` | `+25.1 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,680.10 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `55%` | `+34.0 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.53 | 🟡 **HOLD LONG** | **+0.88%** | `MACRO_BEAR` | `57%` | `+32.0 bps` | Posição LONG ativa há 25.3h (PnL: -1.79% · Stop ATR: $70.20 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 13:45:40 UTC` | Patrimônio: **$973.15 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,895.74 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `50%` | `+47.9 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,680.15 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `56%` | `+25.8 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.48 | 🟡 **HOLD LONG** | **+0.89%** | `MACRO_BEAR` | `57%` | `+32.1 bps` | Posição LONG ativa há 25.0h (PnL: -1.86% · Stop ATR: $70.14 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 13:30:58 UTC` | Patrimônio: **$973.04 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,880.04 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `50%` | `+47.9 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,680.11 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `56%` | `+25.8 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.37 | 🟡 **HOLD LONG** | **+0.89%** | `MACRO_BEAR` | `57%` | `+32.1 bps` | Posição LONG ativa há 24.8h (PnL: -2.00% · Stop ATR: $70.15 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 13:15:57 UTC` | Patrimônio: **$972.96 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,963.92 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `50%` | `+47.9 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,683.68 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `56%` | `+25.8 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.29 | 🟡 **HOLD LONG** | **+0.89%** | `MACRO_BEAR` | `57%` | `+32.1 bps` | Posição LONG ativa há 24.5h (PnL: -2.11% · Stop ATR: $70.15 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 13:00:55 UTC` | Patrimônio: **$972.90 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,870.23 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `50%` | `+47.9 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,679.50 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `56%` | `+25.8 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.22 | 🟡 **HOLD LONG** | **+0.88%** | `MACRO_BEAR` | `57%` | `+32.1 bps` | Posição LONG ativa há 24.3h (PnL: -2.21% · Stop ATR: $70.16 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 12:45:49 UTC` | Patrimônio: **$973.03 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,001.75 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `51%` | `+53.5 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,684.03 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `56%` | `+18.7 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.36 | 🟡 **HOLD LONG** | **+0.91%** | `MACRO_BEAR` | `58%` | `+28.0 bps` | Posição LONG ativa há 24.0h (PnL: -2.02% · Stop ATR: $70.05 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 12:30:58 UTC` | Patrimônio: **$973.18 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,019.41 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `51%` | `+53.5 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,682.04 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `56%` | `+18.7 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.51 | 🟡 **HOLD LONG** | **+0.91%** | `MACRO_BEAR` | `58%` | `+28.0 bps` | Posição LONG ativa há 23.8h (PnL: -1.81% · Stop ATR: $70.06 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 12:15:45 UTC` | Patrimônio: **$973.31 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,063.92 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `51%` | `+53.5 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,684.19 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `56%` | `+18.7 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.65 | 🟡 **HOLD LONG** | **+0.92%** | `MACRO_BEAR` | `58%` | `+28.0 bps` | Posição LONG ativa há 23.5h (PnL: -1.62% · Stop ATR: $70.08 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 12:01:01 UTC` | Patrimônio: **$973.20 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,025.31 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `51%` | `+53.5 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,681.44 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `56%` | `+18.7 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.53 | 🟡 **HOLD LONG** | **+0.91%** | `MACRO_BEAR` | `58%` | `+28.0 bps` | Posição LONG ativa há 23.3h (PnL: -1.79% · Stop ATR: $70.08 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 11:45:45 UTC` | Patrimônio: **$973.09 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,971.60 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `51%` | `+60.0 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,679.29 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `56%` | `+8.3 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.42 | 🟡 **HOLD LONG** | **+0.92%** | `MACRO_BEAR` | `58%` | `+29.5 bps` | Posição LONG ativa há 23.0h (PnL: -1.94% · Stop ATR: $70.06 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 11:30:55 UTC` | Patrimônio: **$973.00 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,841.00 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `51%` | `+60.0 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,674.78 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `56%` | `+8.3 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.33 | 🟡 **HOLD LONG** | **+0.91%** | `MACRO_BEAR` | `58%` | `+29.5 bps` | Posição LONG ativa há 22.8h (PnL: -2.06% · Stop ATR: $70.07 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 11:15:48 UTC` | Patrimônio: **$973.04 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,767.23 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `50%` | `+60.0 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,670.86 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `56%` | `+8.3 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.37 | 🟡 **HOLD LONG** | **+0.92%** | `MACRO_BEAR` | `58%` | `+29.5 bps` | Posição LONG ativa há 22.5h (PnL: -2.00% · Stop ATR: $70.07 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 11:01:00 UTC` | Patrimônio: **$972.93 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,649.96 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `50%` | `+60.0 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,665.45 | ⚪ **CASH** | **-0.27%** | `MACRO_BEAR` | `56%` | `+8.3 bps` | Tendência neutra (-0.27% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.26 | 🟡 **HOLD LONG** | **+0.91%** | `MACRO_BEAR` | `58%` | `+29.5 bps` | Posição LONG ativa há 22.3h (PnL: -2.15% · Stop ATR: $70.08 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 10:45:49 UTC` | Patrimônio: **$972.98 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,606.84 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `51%` | `+67.1 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,665.14 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `56%` | `-8.4 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.31 | 🟡 **HOLD LONG** | **+0.93%** | `MACRO_BEAR` | `59%` | `+29.8 bps` | Posição LONG ativa há 22.0h (PnL: -2.09% · Stop ATR: $69.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 10:30:51 UTC` | Patrimônio: **$973.03 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,659.57 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `51%` | `+67.1 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,667.96 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `56%` | `-8.4 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.36 | 🟡 **HOLD LONG** | **+0.94%** | `MACRO_BEAR` | `59%` | `+29.8 bps` | Posição LONG ativa há 21.8h (PnL: -2.02% · Stop ATR: $69.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 10:15:50 UTC` | Patrimônio: **$973.14 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,673.05 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `51%` | `+67.1 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,668.19 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `56%` | `-8.4 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.47 | 🟡 **HOLD LONG** | **+0.94%** | `MACRO_BEAR` | `59%` | `+29.8 bps` | Posição LONG ativa há 21.5h (PnL: -1.87% · Stop ATR: $69.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 10:00:51 UTC` | Patrimônio: **$973.00 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,671.10 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `51%` | `+67.1 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,666.80 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `56%` | `-8.4 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.33 | 🟡 **HOLD LONG** | **+0.93%** | `MACRO_BEAR` | `59%` | `+29.8 bps` | Posição LONG ativa há 21.3h (PnL: -2.06% · Stop ATR: $70.01 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 09:45:43 UTC` | Patrimônio: **$972.98 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,685.66 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `51%` | `+69.8 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,667.77 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `56%` | `+5.8 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.31 | 🟡 **HOLD LONG** | **+0.95%** | `MACRO_BEAR` | `59%` | `+33.2 bps` | Posição LONG ativa há 21.0h (PnL: -2.09% · Stop ATR: $69.97 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 09:31:00 UTC` | Patrimônio: **$973.27 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,855.29 | ⚪ **CASH** | **-0.18%** | `MACRO_BEAR` | `50%` | `+69.8 bps` | Tendência neutra (-0.18% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,673.22 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `56%` | `+5.8 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.60 | 🟡 **HOLD LONG** | **+0.96%** | `MACRO_BEAR` | `58%` | `+33.2 bps` | Posição LONG ativa há 20.8h (PnL: -1.69% · Stop ATR: $70.00 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 09:15:51 UTC` | Patrimônio: **$973.53 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,989.57 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `50%` | `+69.8 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,678.94 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `56%` | `+5.8 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.87 | 🟡 **HOLD LONG** | **+0.97%** | `MACRO_BEAR` | `58%` | `+33.2 bps` | Posição LONG ativa há 20.5h (PnL: -1.33% · Stop ATR: $70.01 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 09:00:59 UTC` | Patrimônio: **$973.52 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,056.01 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `50%` | `+69.8 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,678.58 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `56%` | `+5.8 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.86 | 🟡 **HOLD LONG** | **+0.97%** | `MACRO_BEAR` | `58%` | `+33.2 bps` | Posição LONG ativa há 20.3h (PnL: -1.34% · Stop ATR: $70.02 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 08:45:47 UTC` | Patrimônio: **$973.72 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,217.22 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `51%` | `+58.1 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,684.57 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `56%` | `-7.1 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.07 | 🟡 **HOLD LONG** | **+0.98%** | `MACRO_BEAR` | `58%` | `+33.9 bps` | Posição LONG ativa há 20.0h (PnL: -1.06% · Stop ATR: $69.97 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 08:30:51 UTC` | Patrimônio: **$974.01 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,364.57 | ⚪ **CASH** | **-0.16%** | `MACRO_BEAR` | `51%` | `+58.1 bps` | Tendência neutra (-0.16% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,689.71 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `56%` | `-7.1 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.36 | 🟡 **HOLD LONG** | **+0.99%** | `MACRO_BEAR` | `59%` | `+33.9 bps` | Posição LONG ativa há 19.8h (PnL: -0.66% · Stop ATR: $69.97 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 08:15:49 UTC` | Patrimônio: **$974.07 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,419.93 | ⚪ **CASH** | **-0.15%** | `MACRO_BEAR` | `51%` | `+58.1 bps` | Tendência neutra (-0.15% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,689.25 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `56%` | `-7.1 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.43 | 🟡 **HOLD LONG** | **+0.99%** | `MACRO_BEAR` | `59%` | `+33.9 bps` | Posição LONG ativa há 19.5h (PnL: -0.57% · Stop ATR: $69.97 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 08:01:04 UTC` | Patrimônio: **$973.97 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,444.02 | ⚪ **CASH** | **-0.15%** | `MACRO_BEAR` | `51%` | `+58.1 bps` | Tendência neutra (-0.15% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,685.54 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `56%` | `-7.1 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $73.32 | 🟡 **HOLD LONG** | **+0.99%** | `MACRO_BEAR` | `59%` | `+33.9 bps` | Posição LONG ativa há 19.3h (PnL: -0.72% · Stop ATR: $70.00 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 07:45:53 UTC` | Patrimônio: **$973.37 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $60,049.16 | ⚪ **CASH** | **-0.18%** | `MACRO_BEAR` | `51%` | `+64.1 bps` | Tendência neutra (-0.18% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,673.38 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `56%` | `+1.0 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.71 | 🟡 **HOLD LONG** | **+0.96%** | `MACRO_BEAR` | `58%` | `+34.1 bps` | Posição LONG ativa há 19.0h (PnL: -1.54% · Stop ATR: $69.94 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 07:30:57 UTC` | Patrimônio: **$973.08 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,817.80 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `51%` | `+64.1 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,665.11 | ⚪ **CASH** | **-0.27%** | `MACRO_BEAR` | `56%` | `+1.0 bps` | Tendência neutra (-0.27% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.41 | 🟡 **HOLD LONG** | **+0.95%** | `MACRO_BEAR` | `58%` | `+34.1 bps` | Posição LONG ativa há 18.8h (PnL: -1.95% · Stop ATR: $69.95 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 07:15:47 UTC` | Patrimônio: **$973.11 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,815.76 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `51%` | `+64.1 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,666.18 | ⚪ **CASH** | **-0.27%** | `MACRO_BEAR` | `56%` | `+1.0 bps` | Tendência neutra (-0.27% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.44 | 🟡 **HOLD LONG** | **+0.95%** | `MACRO_BEAR` | `58%` | `+34.1 bps` | Posição LONG ativa há 18.5h (PnL: -1.91% · Stop ATR: $69.95 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 07:00:58 UTC` | Patrimônio: **$973.10 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,869.66 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `51%` | `+64.1 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,667.72 | ⚪ **CASH** | **-0.27%** | `MACRO_BEAR` | `56%` | `+1.0 bps` | Tendência neutra (-0.27% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.43 | 🟡 **HOLD LONG** | **+0.95%** | `MACRO_BEAR` | `58%` | `+34.1 bps` | Posição LONG ativa há 18.3h (PnL: -1.92% · Stop ATR: $69.96 · MACRO_BEAR) |

---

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
