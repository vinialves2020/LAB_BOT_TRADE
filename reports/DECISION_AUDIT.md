# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-23 14:45:42 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-23 14:45:42 UTC` | Patrimônio: **$974.20 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,546.38 | ⚪ **CASH** | **+0.63%** | `MACRO_BEAR` | `67%` | `+11.4 bps` | Tendência neutra (+0.63% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,493.08 | 🟡 **HOLD LONG** | **+0.88%** | `MACRO_BEAR` | `77%` | `-14.1 bps` | Posição LONG ativa há 8.7h (PnL: -1.95% · Stop ATR: $1,437.39 · MACRO_BEAR) |
| **SOLUSDT** | $58.41 | ⚪ **CASH** | **+0.54%** | `MACRO_BEAR` | `77%` | `+39.1 bps` | Tendência neutra (+0.54% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 14:30:49 UTC` | Patrimônio: **$974.50 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,658.97 | ⚪ **CASH** | **+0.64%** | `MACRO_BEAR` | `67%` | `+11.4 bps` | Tendência neutra (+0.64% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,500.30 | 🟡 **HOLD LONG** | **+0.90%** | `MACRO_BEAR` | `77%` | `-14.1 bps` | Posição LONG ativa há 8.5h (PnL: -1.48% · Stop ATR: $1,438.24 · MACRO_BEAR) |
| **SOLUSDT** | $58.58 | ⚪ **CASH** | **+0.55%** | `MACRO_BEAR` | `77%` | `+39.1 bps` | Tendência neutra (+0.55% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 14:15:56 UTC` | Patrimônio: **$974.92 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,932.42 | ⚪ **CASH** | **+0.66%** | `MACRO_BEAR` | `67%` | `+11.4 bps` | Tendência neutra (+0.66% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,510.24 | 🟡 **HOLD LONG** | **+0.92%** | `MACRO_BEAR` | `77%` | `-14.1 bps` | Posição LONG ativa há 8.2h (PnL: -0.82% · Stop ATR: $1,438.98 · MACRO_BEAR) |
| **SOLUSDT** | $58.75 | ⚪ **CASH** | **+0.56%** | `MACRO_BEAR` | `77%` | `+39.1 bps` | Tendência neutra (+0.56% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 14:01:01 UTC` | Patrimônio: **$974.83 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,921.56 | ⚪ **CASH** | **+0.66%** | `MACRO_BEAR` | `67%` | `+11.4 bps` | Tendência neutra (+0.66% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,508.24 | 🟡 **HOLD LONG** | **+0.91%** | `MACRO_BEAR` | `77%` | `-14.1 bps` | Posição LONG ativa há 8.0h (PnL: -0.96% · Stop ATR: $1,439.34 · MACRO_BEAR) |
| **SOLUSDT** | $58.62 | ⚪ **CASH** | **+0.55%** | `MACRO_BEAR` | `77%` | `+39.1 bps` | Tendência neutra (+0.55% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 13:45:57 UTC` | Patrimônio: **$974.79 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,870.05 | ⚪ **CASH** | **+0.64%** | `MACRO_BEAR` | `68%` | `-11.3 bps` | Tendência neutra (+0.64% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,507.16 | 🟡 **HOLD LONG** | **+0.92%** | `MACRO_BEAR` | `79%` | `-23.0 bps` | Posição LONG ativa há 7.7h (PnL: -1.03% · Stop ATR: $1,435.86 · MACRO_BEAR) |
| **SOLUSDT** | $58.53 | ⚪ **CASH** | **+0.55%** | `MACRO_BEAR` | `77%` | `+20.8 bps` | Tendência neutra (+0.55% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 13:30:54 UTC` | Patrimônio: **$975.29 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,271.61 | ⚪ **CASH** | **+0.66%** | `MACRO_BEAR` | `67%` | `-11.3 bps` | Tendência neutra (+0.66% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,519.03 | 🟡 **HOLD LONG** | **+0.94%** | `MACRO_BEAR` | `78%` | `-23.0 bps` | Posição LONG ativa há 7.5h (PnL: -0.25% · Stop ATR: $1,436.40 · MACRO_BEAR) |
| **SOLUSDT** | $59.01 | ⚪ **CASH** | **+0.58%** | `MACRO_BEAR` | `77%` | `+20.8 bps` | Tendência neutra (+0.58% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 13:16:16 UTC` | Patrimônio: **$975.37 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,243.58 | ⚪ **CASH** | **+0.66%** | `MACRO_BEAR` | `67%` | `-11.3 bps` | Tendência neutra (+0.66% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,520.94 | 🟡 **HOLD LONG** | **+0.95%** | `MACRO_BEAR` | `78%` | `-23.0 bps` | Posição LONG ativa há 7.3h (PnL: -0.12% · Stop ATR: $1,437.00 · MACRO_BEAR) |
| **SOLUSDT** | $59.03 | ⚪ **CASH** | **+0.58%** | `MACRO_BEAR` | `77%` | `+20.8 bps` | Tendência neutra (+0.58% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 13:00:58 UTC` | Patrimônio: **$975.48 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,293.86 | ⚪ **CASH** | **+0.66%** | `MACRO_BEAR` | `67%` | `-11.3 bps` | Tendência neutra (+0.66% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,523.73 | 🟡 **HOLD LONG** | **+0.95%** | `MACRO_BEAR` | `78%` | `-23.0 bps` | Posição LONG ativa há 7.0h (PnL: +0.06% · Stop ATR: $1,437.26 · MACRO_BEAR) |
| **SOLUSDT** | $59.17 | ⚪ **CASH** | **+0.58%** | `MACRO_BEAR` | `77%` | `+20.8 bps` | Tendência neutra (+0.58% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 12:45:48 UTC` | Patrimônio: **$975.56 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,412.21 | ⚪ **CASH** | **+0.63%** | `MACRO_BEAR` | `67%` | `-3.0 bps` | Tendência neutra (+0.63% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,525.56 | 🟡 **HOLD LONG** | **+0.94%** | `MACRO_BEAR` | `78%` | `-29.5 bps` | Posição LONG ativa há 6.7h (PnL: +0.18% · Stop ATR: $1,435.10 · MACRO_BEAR) |
| **SOLUSDT** | $59.40 | ⚪ **CASH** | **+0.58%** | `MACRO_BEAR` | `77%` | `+3.5 bps` | Tendência neutra (+0.58% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 12:31:08 UTC` | Patrimônio: **$975.57 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,375.56 | ⚪ **CASH** | **+0.63%** | `MACRO_BEAR` | `67%` | `-3.0 bps` | Tendência neutra (+0.63% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,525.69 | 🟡 **HOLD LONG** | **+0.94%** | `MACRO_BEAR` | `78%` | `-29.5 bps` | Posição LONG ativa há 6.5h (PnL: +0.19% · Stop ATR: $1,435.10 · MACRO_BEAR) |
| **SOLUSDT** | $59.39 | ⚪ **CASH** | **+0.58%** | `MACRO_BEAR` | `77%` | `+3.5 bps` | Tendência neutra (+0.58% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 12:15:54 UTC` | Patrimônio: **$975.51 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,361.59 | ⚪ **CASH** | **+0.62%** | `MACRO_BEAR` | `67%` | `-3.0 bps` | Tendência neutra (+0.62% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,524.28 | 🟡 **HOLD LONG** | **+0.94%** | `MACRO_BEAR` | `78%` | `-29.5 bps` | Posição LONG ativa há 6.2h (PnL: +0.10% · Stop ATR: $1,435.34 · MACRO_BEAR) |
| **SOLUSDT** | $59.19 | ⚪ **CASH** | **+0.57%** | `MACRO_BEAR` | `77%` | `+3.5 bps` | Tendência neutra (+0.57% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 12:01:02 UTC` | Patrimônio: **$975.30 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,220.69 | ⚪ **CASH** | **+0.62%** | `MACRO_BEAR` | `67%` | `-3.0 bps` | Tendência neutra (+0.62% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,519.43 | 🟡 **HOLD LONG** | **+0.93%** | `MACRO_BEAR` | `78%` | `-29.5 bps` | Posição LONG ativa há 6.0h (PnL: -0.22% · Stop ATR: $1,435.72 · MACRO_BEAR) |
| **SOLUSDT** | $59.07 | ⚪ **CASH** | **+0.56%** | `MACRO_BEAR` | `77%` | `+3.5 bps` | Tendência neutra (+0.56% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 11:45:49 UTC` | Patrimônio: **$975.24 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,188.29 | ⚪ **CASH** | **+0.57%** | `MACRO_BEAR` | `67%` | `-2.5 bps` | Tendência neutra (+0.57% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,517.85 | 🟡 **HOLD LONG** | **+0.91%** | `MACRO_BEAR` | `78%` | `-26.9 bps` | Posição LONG ativa há 5.7h (PnL: -0.33% · Stop ATR: $1,435.21 · MACRO_BEAR) |
| **SOLUSDT** | $59.08 | ⚪ **CASH** | **+0.54%** | `MACRO_BEAR` | `77%` | `+19.0 bps` | Tendência neutra (+0.54% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 11:30:55 UTC` | Patrimônio: **$975.09 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,118.46 | ⚪ **CASH** | **+0.56%** | `MACRO_BEAR` | `67%` | `-2.5 bps` | Tendência neutra (+0.56% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,514.27 | 🟡 **HOLD LONG** | **+0.91%** | `MACRO_BEAR` | `78%` | `-26.9 bps` | Posição LONG ativa há 5.5h (PnL: -0.56% · Stop ATR: $1,435.24 · MACRO_BEAR) |
| **SOLUSDT** | $58.81 | ⚪ **CASH** | **+0.53%** | `MACRO_BEAR` | `77%` | `+19.0 bps` | Tendência neutra (+0.53% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 11:15:51 UTC` | Patrimônio: **$975.20 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,201.66 | ⚪ **CASH** | **+0.57%** | `MACRO_BEAR` | `67%` | `-2.5 bps` | Tendência neutra (+0.57% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,517.08 | 🟡 **HOLD LONG** | **+0.91%** | `MACRO_BEAR` | `78%` | `-26.9 bps` | Posição LONG ativa há 5.2h (PnL: -0.38% · Stop ATR: $1,435.38 · MACRO_BEAR) |
| **SOLUSDT** | $58.97 | ⚪ **CASH** | **+0.54%** | `MACRO_BEAR` | `77%` | `+19.0 bps` | Tendência neutra (+0.54% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 11:01:06 UTC` | Patrimônio: **$975.23 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,255.82 | ⚪ **CASH** | **+0.57%** | `MACRO_BEAR` | `67%` | `-2.5 bps` | Tendência neutra (+0.57% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,517.76 | 🟡 **HOLD LONG** | **+0.91%** | `MACRO_BEAR` | `78%` | `-26.9 bps` | Posição LONG ativa há 5.0h (PnL: -0.33% · Stop ATR: $1,435.65 · MACRO_BEAR) |
| **SOLUSDT** | $58.94 | ⚪ **CASH** | **+0.54%** | `MACRO_BEAR` | `77%` | `+19.0 bps` | Tendência neutra (+0.54% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 10:45:54 UTC` | Patrimônio: **$975.23 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,267.19 | ⚪ **CASH** | **+0.53%** | `MACRO_BEAR` | `68%` | `-6.5 bps` | Tendência neutra (+0.53% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,517.67 | 🟡 **HOLD LONG** | **+0.90%** | `MACRO_BEAR` | `78%` | `-29.5 bps` | Posição LONG ativa há 4.7h (PnL: -0.34% · Stop ATR: $1,435.07 · MACRO_BEAR) |
| **SOLUSDT** | $58.99 | ⚪ **CASH** | **+0.53%** | `MACRO_BEAR` | `77%` | `+5.9 bps` | Tendência neutra (+0.53% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 10:31:00 UTC` | Patrimônio: **$975.31 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,290.24 | ⚪ **CASH** | **+0.53%** | `MACRO_BEAR` | `68%` | `-6.5 bps` | Tendência neutra (+0.53% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,519.70 | 🟡 **HOLD LONG** | **+0.91%** | `MACRO_BEAR` | `78%` | `-29.5 bps` | Posição LONG ativa há 4.5h (PnL: -0.20% · Stop ATR: $1,435.07 · MACRO_BEAR) |
| **SOLUSDT** | $59.19 | ⚪ **CASH** | **+0.54%** | `MACRO_BEAR` | `77%` | `+5.9 bps` | Tendência neutra (+0.54% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 10:15:55 UTC` | Patrimônio: **$975.33 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,323.07 | ⚪ **CASH** | **+0.53%** | `MACRO_BEAR` | `68%` | `-6.5 bps` | Tendência neutra (+0.53% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,520.14 | 🟡 **HOLD LONG** | **+0.91%** | `MACRO_BEAR` | `78%` | `-29.5 bps` | Posição LONG ativa há 4.2h (PnL: -0.17% · Stop ATR: $1,435.07 · MACRO_BEAR) |
| **SOLUSDT** | $59.17 | ⚪ **CASH** | **+0.54%** | `MACRO_BEAR` | `77%` | `+5.9 bps` | Tendência neutra (+0.54% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 10:01:01 UTC` | Patrimônio: **$975.09 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,047.50 | ⚪ **CASH** | **+0.51%** | `MACRO_BEAR` | `68%` | `-6.5 bps` | Tendência neutra (+0.51% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,514.42 | 🟡 **HOLD LONG** | **+0.90%** | `MACRO_BEAR` | `78%` | `-29.5 bps` | Posição LONG ativa há 4.0h (PnL: -0.55% · Stop ATR: $1,435.23 · MACRO_BEAR) |
| **SOLUSDT** | $58.85 | ⚪ **CASH** | **+0.52%** | `MACRO_BEAR` | `77%` | `+5.9 bps` | Tendência neutra (+0.52% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 09:45:49 UTC` | Patrimônio: **$975.32 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,174.00 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `68%` | `+7.1 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,519.94 | 🟡 **HOLD LONG** | **+0.89%** | `MACRO_BEAR` | `78%` | `-26.9 bps` | Posição LONG ativa há 3.7h (PnL: -0.19% · Stop ATR: $1,435.31 · MACRO_BEAR) |
| **SOLUSDT** | $58.99 | ⚪ **CASH** | **+0.51%** | `MACRO_BEAR` | `77%` | `+8.5 bps` | Tendência neutra (+0.51% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 09:31:02 UTC` | Patrimônio: **$975.34 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,194.57 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `68%` | `+7.1 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,520.23 | 🟡 **HOLD LONG** | **+0.89%** | `MACRO_BEAR` | `78%` | `-26.9 bps` | Posição LONG ativa há 3.5h (PnL: -0.17% · Stop ATR: $1,435.37 · MACRO_BEAR) |
| **SOLUSDT** | $58.91 | ⚪ **CASH** | **+0.51%** | `MACRO_BEAR` | `77%` | `+8.5 bps` | Tendência neutra (+0.51% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 09:15:40 UTC` | Patrimônio: **$975.48 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,367.92 | ⚪ **CASH** | **+0.49%** | `MACRO_BEAR` | `68%` | `+7.1 bps` | Tendência neutra (+0.49% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,523.75 | 🟡 **HOLD LONG** | **+0.90%** | `MACRO_BEAR` | `78%` | `-26.9 bps` | Posição LONG ativa há 3.2h (PnL: +0.06% · Stop ATR: $1,435.49 · MACRO_BEAR) |
| **SOLUSDT** | $59.11 | ⚪ **CASH** | **+0.52%** | `MACRO_BEAR` | `77%` | `+8.5 bps` | Tendência neutra (+0.52% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 09:00:58 UTC` | Patrimônio: **$975.42 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,305.99 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `68%` | `+7.1 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,522.23 | 🟡 **HOLD LONG** | **+0.90%** | `MACRO_BEAR` | `78%` | `-26.9 bps` | Posição LONG ativa há 3.0h (PnL: -0.04% · Stop ATR: $1,435.72 · MACRO_BEAR) |
| **SOLUSDT** | $59.07 | ⚪ **CASH** | **+0.51%** | `MACRO_BEAR` | `77%` | `+8.5 bps` | Tendência neutra (+0.51% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 08:45:54 UTC` | Patrimônio: **$975.36 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,242.85 | ⚪ **CASH** | **+0.42%** | `MACRO_BEAR` | `68%` | `+12.8 bps` | Tendência neutra (+0.42% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,520.78 | 🟡 **HOLD LONG** | **+0.88%** | `MACRO_BEAR` | `79%` | `+17.0 bps` | Posição LONG ativa há 2.7h (PnL: -0.13% · Stop ATR: $1,434.90 · MACRO_BEAR) |
| **SOLUSDT** | $59.04 | ⚪ **CASH** | **+0.49%** | `MACRO_BEAR` | `77%` | `+18.8 bps` | Tendência neutra (+0.49% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 08:30:51 UTC` | Patrimônio: **$975.39 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,265.71 | ⚪ **CASH** | **+0.42%** | `MACRO_BEAR` | `68%` | `+12.8 bps` | Tendência neutra (+0.42% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,521.48 | 🟡 **HOLD LONG** | **+0.88%** | `MACRO_BEAR` | `79%` | `+17.0 bps` | Posição LONG ativa há 2.5h (PnL: -0.09% · Stop ATR: $1,435.04 · MACRO_BEAR) |
| **SOLUSDT** | $59.12 | ⚪ **CASH** | **+0.50%** | `MACRO_BEAR` | `77%` | `+18.8 bps` | Tendência neutra (+0.50% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 08:15:53 UTC` | Patrimônio: **$975.49 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,296.46 | ⚪ **CASH** | **+0.43%** | `MACRO_BEAR` | `68%` | `+12.8 bps` | Tendência neutra (+0.43% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,523.88 | 🟡 **HOLD LONG** | **+0.88%** | `MACRO_BEAR` | `79%` | `+17.0 bps` | Posição LONG ativa há 2.2h (PnL: +0.07% · Stop ATR: $1,435.27 · MACRO_BEAR) |
| **SOLUSDT** | $59.10 | ⚪ **CASH** | **+0.49%** | `MACRO_BEAR` | `77%` | `+18.8 bps` | Tendência neutra (+0.49% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 08:00:55 UTC` | Patrimônio: **$975.68 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,432.33 | ⚪ **CASH** | **+0.44%** | `MACRO_BEAR` | `68%` | `+12.8 bps` | Tendência neutra (+0.44% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,528.51 | 🟡 **HOLD LONG** | **+0.89%** | `MACRO_BEAR` | `79%` | `+17.0 bps` | Posição LONG ativa há 2.0h (PnL: +0.37% · Stop ATR: $1,435.64 · MACRO_BEAR) |
| **SOLUSDT** | $59.24 | ⚪ **CASH** | **+0.50%** | `MACRO_BEAR` | `77%` | `+18.8 bps` | Tendência neutra (+0.50% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 07:45:51 UTC` | Patrimônio: **$975.62 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,380.07 | ⚪ **CASH** | **+0.36%** | `MACRO_BEAR` | `68%` | `+8.9 bps` | Tendência neutra (+0.36% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,526.93 | 🟡 **HOLD LONG** | **+0.85%** | `MACRO_BEAR` | `79%` | `+18.8 bps` | Posição LONG ativa há 1.7h (PnL: +0.27% · Stop ATR: $1,435.15 · MACRO_BEAR) |
| **SOLUSDT** | $59.07 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `77%` | `+20.4 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 07:31:00 UTC` | Patrimônio: **$975.68 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,399.23 | ⚪ **CASH** | **+0.36%** | `MACRO_BEAR` | `68%` | `+8.9 bps` | Tendência neutra (+0.36% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,528.43 | 🟡 **HOLD LONG** | **+0.86%** | `MACRO_BEAR` | `79%` | `+18.8 bps` | Posição LONG ativa há 1.5h (PnL: +0.37% · Stop ATR: $1,435.15 · MACRO_BEAR) |
| **SOLUSDT** | $59.01 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `77%` | `+20.4 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 07:15:51 UTC` | Patrimônio: **$975.50 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,380.04 | ⚪ **CASH** | **+0.36%** | `MACRO_BEAR` | `68%` | `+8.9 bps` | Tendência neutra (+0.36% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,524.05 | 🟡 **HOLD LONG** | **+0.85%** | `MACRO_BEAR` | `79%` | `+18.8 bps` | Posição LONG ativa há 1.2h (PnL: +0.08% · Stop ATR: $1,433.44 · MACRO_BEAR) |
| **SOLUSDT** | $58.74 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `77%` | `+20.4 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 07:01:12 UTC` | Patrimônio: **$975.60 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,342.52 | ⚪ **CASH** | **+0.36%** | `MACRO_BEAR` | `68%` | `+8.9 bps` | Tendência neutra (+0.36% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,526.42 | 🟡 **HOLD LONG** | **+0.85%** | `MACRO_BEAR` | `79%` | `+18.8 bps` | Posição LONG ativa há 1.0h (PnL: +0.24% · Stop ATR: $1,433.55 · MACRO_BEAR) |
| **SOLUSDT** | $58.72 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `77%` | `+20.4 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 06:46:11 UTC` | Patrimônio: **$975.34 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,144.25 | ⚪ **CASH** | **+0.28%** | `MACRO_BEAR` | `68%` | `+6.1 bps` | Tendência neutra (+0.28% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,520.25 | 🟡 **HOLD LONG** | **+0.82%** | `MACRO_BEAR` | `79%` | `+24.1 bps` | Posição LONG ativa há 0.8h (PnL: -0.17% · Stop ATR: $1,431.09 · MACRO_BEAR) |
| **SOLUSDT** | $58.43 | ⚪ **CASH** | **+0.43%** | `MACRO_BEAR` | `77%` | `+24.3 bps` | Tendência neutra (+0.43% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 06:30:58 UTC` | Patrimônio: **$975.52 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,180.16 | ⚪ **CASH** | **+0.29%** | `MACRO_BEAR` | `68%` | `+6.1 bps` | Tendência neutra (+0.29% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,524.50 | 🟡 **HOLD LONG** | **+0.82%** | `MACRO_BEAR` | `79%` | `+24.1 bps` | Posição LONG ativa há 0.5h (PnL: +0.11% · Stop ATR: $1,431.26 · MACRO_BEAR) |
| **SOLUSDT** | $58.53 | ⚪ **CASH** | **+0.44%** | `MACRO_BEAR` | `77%` | `+24.3 bps` | Tendência neutra (+0.44% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 06:16:04 UTC` | Patrimônio: **$975.37 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,132.22 | ⚪ **CASH** | **+0.28%** | `MACRO_BEAR` | `68%` | `+6.1 bps` | Tendência neutra (+0.28% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,521.12 | 🟡 **HOLD LONG** | **+0.82%** | `MACRO_BEAR` | `79%` | `+24.1 bps` | Posição LONG ativa há 0.3h (PnL: -0.11% · Stop ATR: $1,429.86 · MACRO_BEAR) |
| **SOLUSDT** | $58.40 | ⚪ **CASH** | **+0.43%** | `MACRO_BEAR` | `77%` | `+24.3 bps` | Tendência neutra (+0.43% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-23 06:00:57 UTC` | Patrimônio: **$975.44 USDT** (Caixa: `$911.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,126.02 | ⚪ **CASH** | **+0.28%** | `MACRO_BEAR` | `68%` | `+6.1 bps` | Tendência neutra (+0.28% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,522.80 | 🟢 **LONG** | **+0.82%** | `MACRO_BEAR` | `79%` | `+24.1 bps` | Entrada CTA LONG 1x [Contra-Macro (45%)] · Spread EMA48/168: +0.82% · Peso: 6.5% · Stop ATR: $1,429.92 |
| **SOLUSDT** | $58.42 | ⚪ **CASH** | **+0.43%** | `MACRO_BEAR` | `77%` | `+24.3 bps` | Tendência neutra (+0.43% dentro do buffer ±0.80%) |
