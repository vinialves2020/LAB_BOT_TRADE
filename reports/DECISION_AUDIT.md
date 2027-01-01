# 📋 BOT_TRADE V6.1 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.1 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x` em candle 1h fechado + Hard Stop `-10%` ao vivo), filtro assimétrico contra `LONG` em `MACRO_BEAR` e Ensemble 5x XGBoost com circuit breaker OOS.

**Última Atualização**: `2027-01-01 14:45:47 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2027-01-01 14:45:47 UTC` | Patrimônio: **$972.65 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,948.87 | ⚪ **CASH** | **+1.04%** | `MACRO_BEAR` | `45%` | `+14.7 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.04%) |
| **ETHUSDT** | $1,609.09 | 🟡 **HOLD LONG** | **+1.51%** | `MACRO_BULL` | `47%` | `-12.4 bps` | Posição LONG ativa há 26.7h (PnL: -1.83% · Stop ATR 1h: $1,566.50 · MACRO_BULL) |
| **SOLUSDT** | $60.50 | ⚪ **CASH** | **+0.51%** | `MACRO_BEAR` | `53%` | `-4.3 bps` | Tendência neutra (+0.51% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 14:31:07 UTC` | Patrimônio: **$973.45 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,177.99 | ⚪ **CASH** | **+1.04%** | `MACRO_BEAR` | `45%` | `+14.7 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.04%) |
| **ETHUSDT** | $1,615.51 | 🟡 **HOLD LONG** | **+1.51%** | `MACRO_BULL` | `47%` | `-12.4 bps` | Posição LONG ativa há 26.5h (PnL: -1.43% · Stop ATR 1h: $1,566.50 · MACRO_BULL) |
| **SOLUSDT** | $60.66 | ⚪ **CASH** | **+0.51%** | `MACRO_BEAR` | `53%` | `-4.3 bps` | Tendência neutra (+0.51% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 14:15:48 UTC` | Patrimônio: **$973.80 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,416.67 | ⚪ **CASH** | **+1.04%** | `MACRO_BEAR` | `45%` | `+14.7 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.04%) |
| **ETHUSDT** | $1,618.38 | 🟡 **HOLD LONG** | **+1.51%** | `MACRO_BULL` | `47%` | `-12.4 bps` | Posição LONG ativa há 26.2h (PnL: -1.26% · Stop ATR 1h: $1,566.50 · MACRO_BULL) |
| **SOLUSDT** | $61.00 | ⚪ **CASH** | **+0.51%** | `MACRO_BEAR` | `53%` | `-4.3 bps` | Tendência neutra (+0.51% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 14:01:11 UTC` | Patrimônio: **$974.39 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,571.43 | ⚪ **CASH** | **+1.04%** | `MACRO_BEAR` | `45%` | `+14.7 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.04%) |
| **ETHUSDT** | $1,623.12 | 🟡 **HOLD LONG** | **+1.51%** | `MACRO_BULL` | `47%` | `-12.4 bps` | Posição LONG ativa há 26.0h (PnL: -0.97% · Stop ATR 1h: $1,566.50 · MACRO_BULL) |
| **SOLUSDT** | $61.06 | ⚪ **CASH** | **+0.51%** | `MACRO_BEAR` | `53%` | `-4.3 bps` | Tendência neutra (+0.51% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 13:46:04 UTC` | Patrimônio: **$974.63 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,571.11 | ⚪ **CASH** | **+1.05%** | `MACRO_BEAR` | `45%` | `+16.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.05%) |
| **ETHUSDT** | $1,625.00 | 🟡 **HOLD LONG** | **+1.49%** | `MACRO_BULL` | `48%` | `-31.9 bps` | Posição LONG ativa há 25.7h (PnL: -0.86% · Stop ATR 1h: $1,566.63 · MACRO_BULL) |
| **SOLUSDT** | $61.17 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `53%` | `-43.3 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 13:30:52 UTC` | Patrimônio: **$974.57 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,516.56 | ⚪ **CASH** | **+1.05%** | `MACRO_BEAR` | `45%` | `+16.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.05%) |
| **ETHUSDT** | $1,624.52 | 🟡 **HOLD LONG** | **+1.49%** | `MACRO_BULL` | `48%` | `-31.9 bps` | Posição LONG ativa há 25.5h (PnL: -0.89% · Stop ATR 1h: $1,566.63 · MACRO_BULL) |
| **SOLUSDT** | $61.03 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `53%` | `-43.3 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 13:15:38 UTC` | Patrimônio: **$973.92 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,516.46 | ⚪ **CASH** | **+1.05%** | `MACRO_BEAR` | `45%` | `+16.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.05%) |
| **ETHUSDT** | $1,619.33 | 🟡 **HOLD LONG** | **+1.49%** | `MACRO_BULL` | `48%` | `-31.9 bps` | Posição LONG ativa há 25.2h (PnL: -1.20% · Stop ATR 1h: $1,566.63 · MACRO_BULL) |
| **SOLUSDT** | $60.98 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `53%` | `-43.3 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 13:00:48 UTC` | Patrimônio: **$973.56 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,399.41 | ⚪ **CASH** | **+1.05%** | `MACRO_BEAR` | `45%` | `+16.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.05%) |
| **ETHUSDT** | $1,616.42 | 🟡 **HOLD LONG** | **+1.49%** | `MACRO_BULL` | `48%` | `-31.9 bps` | Posição LONG ativa há 25.0h (PnL: -1.38% · Stop ATR 1h: $1,566.63 · MACRO_BULL) |
| **SOLUSDT** | $60.76 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `53%` | `-43.3 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 12:45:54 UTC` | Patrimônio: **$973.54 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,434.50 | ⚪ **CASH** | **+1.07%** | `MACRO_BEAR` | `45%` | `+19.2 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.07%) |
| **ETHUSDT** | $1,616.23 | 🟡 **HOLD LONG** | **+1.48%** | `MACRO_BULL` | `48%` | `-17.2 bps` | Posição LONG ativa há 24.7h (PnL: -1.39% · Stop ATR 1h: $1,566.71 · MACRO_BULL) |
| **SOLUSDT** | $60.73 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `53%` | `-90.3 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 12:30:52 UTC` | Patrimônio: **$973.55 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,471.26 | ⚪ **CASH** | **+1.07%** | `MACRO_BEAR` | `45%` | `+19.2 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.07%) |
| **ETHUSDT** | $1,616.32 | 🟡 **HOLD LONG** | **+1.48%** | `MACRO_BULL` | `48%` | `-17.2 bps` | Posição LONG ativa há 24.5h (PnL: -1.39% · Stop ATR 1h: $1,566.71 · MACRO_BULL) |
| **SOLUSDT** | $60.80 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `53%` | `-90.3 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 12:16:06 UTC` | Patrimônio: **$973.39 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,470.00 | ⚪ **CASH** | **+1.07%** | `MACRO_BEAR` | `45%` | `+19.2 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.07%) |
| **ETHUSDT** | $1,615.01 | 🟡 **HOLD LONG** | **+1.48%** | `MACRO_BULL` | `48%` | `-17.2 bps` | Posição LONG ativa há 24.2h (PnL: -1.47% · Stop ATR 1h: $1,566.71 · MACRO_BULL) |
| **SOLUSDT** | $60.79 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `53%` | `-90.3 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 12:00:59 UTC` | Patrimônio: **$973.32 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,477.87 | ⚪ **CASH** | **+1.07%** | `MACRO_BEAR` | `45%` | `+19.2 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.07%) |
| **ETHUSDT** | $1,614.44 | 🟡 **HOLD LONG** | **+1.48%** | `MACRO_BULL` | `48%` | `-17.2 bps` | Posição LONG ativa há 24.0h (PnL: -1.50% · Stop ATR 1h: $1,566.71 · MACRO_BULL) |
| **SOLUSDT** | $60.71 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `53%` | `-90.3 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 11:45:46 UTC` | Patrimônio: **$973.69 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,549.34 | ⚪ **CASH** | **+1.09%** | `MACRO_BEAR` | `45%` | `+18.3 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.09%) |
| **ETHUSDT** | $1,617.46 | 🟡 **HOLD LONG** | **+1.47%** | `MACRO_BULL` | `48%` | `-15.1 bps` | Posição LONG ativa há 23.7h (PnL: -1.32% · Stop ATR 1h: $1,566.74 · MACRO_BULL) |
| **SOLUSDT** | $60.77 | ⚪ **CASH** | **+0.44%** | `MACRO_BEAR` | `53%` | `-79.6 bps` | Tendência neutra (+0.44% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 11:30:55 UTC` | Patrimônio: **$973.47 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,529.78 | ⚪ **CASH** | **+1.09%** | `MACRO_BEAR` | `45%` | `+18.3 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.09%) |
| **ETHUSDT** | $1,615.70 | 🟡 **HOLD LONG** | **+1.47%** | `MACRO_BULL` | `48%` | `-15.1 bps` | Posição LONG ativa há 23.5h (PnL: -1.42% · Stop ATR 1h: $1,566.74 · MACRO_BULL) |
| **SOLUSDT** | $60.72 | ⚪ **CASH** | **+0.44%** | `MACRO_BEAR` | `53%` | `-79.6 bps` | Tendência neutra (+0.44% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 11:15:49 UTC` | Patrimônio: **$974.07 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,628.66 | ⚪ **CASH** | **+1.09%** | `MACRO_BEAR` | `45%` | `+18.3 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.09%) |
| **ETHUSDT** | $1,620.55 | 🟡 **HOLD LONG** | **+1.47%** | `MACRO_BULL` | `48%` | `-15.1 bps` | Posição LONG ativa há 23.2h (PnL: -1.13% · Stop ATR 1h: $1,566.74 · MACRO_BULL) |
| **SOLUSDT** | $61.03 | ⚪ **CASH** | **+0.44%** | `MACRO_BEAR` | `53%` | `-79.6 bps` | Tendência neutra (+0.44% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 11:01:00 UTC` | Patrimônio: **$974.10 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,602.25 | ⚪ **CASH** | **+1.09%** | `MACRO_BEAR` | `45%` | `+18.3 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.09%) |
| **ETHUSDT** | $1,620.77 | 🟡 **HOLD LONG** | **+1.47%** | `MACRO_BULL` | `48%` | `-15.1 bps` | Posição LONG ativa há 23.0h (PnL: -1.11% · Stop ATR 1h: $1,566.74 · MACRO_BULL) |
| **SOLUSDT** | $61.00 | ⚪ **CASH** | **+0.44%** | `MACRO_BEAR` | `53%` | `-79.6 bps` | Tendência neutra (+0.44% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 10:46:05 UTC` | Patrimônio: **$973.54 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,520.87 | ⚪ **CASH** | **+1.10%** | `MACRO_BEAR` | `45%` | `+17.8 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.10%) |
| **ETHUSDT** | $1,616.25 | 🟡 **HOLD LONG** | **+1.45%** | `MACRO_BULL` | `48%` | `-16.2 bps` | Posição LONG ativa há 22.7h (PnL: -1.39% · Stop ATR 1h: $1,566.34 · MACRO_BULL) |
| **SOLUSDT** | $60.83 | ⚪ **CASH** | **+0.41%** | `MACRO_BEAR` | `53%` | `-88.0 bps` | Tendência neutra (+0.41% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 10:30:41 UTC` | Patrimônio: **$973.34 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,486.96 | ⚪ **CASH** | **+1.10%** | `MACRO_BEAR` | `45%` | `+17.8 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.10%) |
| **ETHUSDT** | $1,614.61 | 🟡 **HOLD LONG** | **+1.45%** | `MACRO_BULL` | `48%` | `-16.2 bps` | Posição LONG ativa há 22.5h (PnL: -1.49% · Stop ATR 1h: $1,566.34 · MACRO_BULL) |
| **SOLUSDT** | $60.70 | ⚪ **CASH** | **+0.41%** | `MACRO_BEAR` | `53%` | `-88.0 bps` | Tendência neutra (+0.41% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 10:15:48 UTC` | Patrimônio: **$973.32 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,528.58 | ⚪ **CASH** | **+1.10%** | `MACRO_BEAR` | `45%` | `+17.8 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.10%) |
| **ETHUSDT** | $1,614.48 | 🟡 **HOLD LONG** | **+1.45%** | `MACRO_BULL` | `48%` | `-16.2 bps` | Posição LONG ativa há 22.2h (PnL: -1.50% · Stop ATR 1h: $1,566.34 · MACRO_BULL) |
| **SOLUSDT** | $60.72 | ⚪ **CASH** | **+0.41%** | `MACRO_BEAR` | `53%` | `-88.0 bps` | Tendência neutra (+0.41% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 10:00:52 UTC` | Patrimônio: **$973.03 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,513.27 | ⚪ **CASH** | **+1.10%** | `MACRO_BEAR` | `45%` | `+17.8 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.10%) |
| **ETHUSDT** | $1,612.16 | 🟡 **HOLD LONG** | **+1.45%** | `MACRO_BULL` | `48%` | `-16.2 bps` | Posição LONG ativa há 22.0h (PnL: -1.64% · Stop ATR 1h: $1,566.34 · MACRO_BULL) |
| **SOLUSDT** | $60.68 | ⚪ **CASH** | **+0.41%** | `MACRO_BEAR` | `53%` | `-88.0 bps` | Tendência neutra (+0.41% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 09:45:41 UTC` | Patrimônio: **$972.85 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,546.94 | ⚪ **CASH** | **+1.11%** | `MACRO_BEAR` | `45%` | `+19.6 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.11%) |
| **ETHUSDT** | $1,610.72 | 🟡 **HOLD LONG** | **+1.44%** | `MACRO_BULL` | `48%` | `-16.1 bps` | Posição LONG ativa há 21.7h (PnL: -1.73% · Stop ATR 1h: $1,567.11 · MACRO_BULL) |
| **SOLUSDT** | $60.56 | ⚪ **CASH** | **+0.39%** | `MACRO_BEAR` | `53%` | `-79.8 bps` | Tendência neutra (+0.39% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 09:30:45 UTC` | Patrimônio: **$972.65 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,546.54 | ⚪ **CASH** | **+1.11%** | `MACRO_BEAR` | `45%` | `+19.6 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.11%) |
| **ETHUSDT** | $1,609.09 | 🟡 **HOLD LONG** | **+1.44%** | `MACRO_BULL` | `48%` | `-16.1 bps` | Posição LONG ativa há 21.5h (PnL: -1.83% · Stop ATR 1h: $1,567.11 · MACRO_BULL) |
| **SOLUSDT** | $60.39 | ⚪ **CASH** | **+0.39%** | `MACRO_BEAR` | `53%` | `-79.8 bps` | Tendência neutra (+0.39% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 09:15:45 UTC` | Patrimônio: **$972.33 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,505.27 | ⚪ **CASH** | **+1.11%** | `MACRO_BEAR` | `45%` | `+19.6 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.11%) |
| **ETHUSDT** | $1,606.47 | 🟡 **HOLD LONG** | **+1.44%** | `MACRO_BULL` | `48%` | `-16.1 bps` | Posição LONG ativa há 21.2h (PnL: -1.99% · Stop ATR 1h: $1,567.11 · MACRO_BULL) |
| **SOLUSDT** | $60.34 | ⚪ **CASH** | **+0.39%** | `MACRO_BEAR` | `53%` | `-79.8 bps` | Tendência neutra (+0.39% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 09:01:02 UTC` | Patrimônio: **$971.70 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,398.33 | ⚪ **CASH** | **+1.11%** | `MACRO_BEAR` | `45%` | `+19.6 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.11%) |
| **ETHUSDT** | $1,601.41 | 🟡 **HOLD LONG** | **+1.44%** | `MACRO_BULL` | `48%` | `-16.1 bps` | Posição LONG ativa há 21.0h (PnL: -2.30% · Stop ATR 1h: $1,567.11 · MACRO_BULL) |
| **SOLUSDT** | $60.28 | ⚪ **CASH** | **+0.39%** | `MACRO_BEAR` | `53%` | `-79.8 bps` | Tendência neutra (+0.39% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 08:46:08 UTC` | Patrimônio: **$971.79 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,410.00 | ⚪ **CASH** | **+1.13%** | `MACRO_BEAR` | `45%` | `+25.9 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.13%) |
| **ETHUSDT** | $1,602.11 | 🟡 **HOLD LONG** | **+1.45%** | `MACRO_BULL` | `49%` | `-14.2 bps` | Posição LONG ativa há 20.7h (PnL: -2.25% · Stop ATR 1h: $1,565.80 · MACRO_BULL) |
| **SOLUSDT** | $60.27 | ⚪ **CASH** | **+0.39%** | `MACRO_BEAR` | `53%` | `-73.1 bps` | Tendência neutra (+0.39% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 08:31:09 UTC` | Patrimônio: **$971.87 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,407.05 | ⚪ **CASH** | **+1.13%** | `MACRO_BEAR` | `45%` | `+25.9 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.13%) |
| **ETHUSDT** | $1,602.75 | 🟡 **HOLD LONG** | **+1.45%** | `MACRO_BULL` | `49%` | `-14.2 bps` | Posição LONG ativa há 20.5h (PnL: -2.21% · Stop ATR 1h: $1,565.80 · MACRO_BULL) |
| **SOLUSDT** | $60.19 | ⚪ **CASH** | **+0.39%** | `MACRO_BEAR` | `53%` | `-73.1 bps` | Tendência neutra (+0.39% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 08:15:52 UTC` | Patrimônio: **$971.57 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,394.67 | ⚪ **CASH** | **+1.13%** | `MACRO_BEAR` | `45%` | `+25.9 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.13%) |
| **ETHUSDT** | $1,600.36 | 🟡 **HOLD LONG** | **+1.45%** | `MACRO_BULL` | `49%` | `-14.2 bps` | Posição LONG ativa há 20.2h (PnL: -2.36% · Stop ATR 1h: $1,565.80 · MACRO_BULL) |
| **SOLUSDT** | $60.13 | ⚪ **CASH** | **+0.39%** | `MACRO_BEAR` | `53%` | `-73.1 bps` | Tendência neutra (+0.39% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 08:01:01 UTC` | Patrimônio: **$971.71 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,423.30 | ⚪ **CASH** | **+1.13%** | `MACRO_BEAR` | `45%` | `+25.9 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.13%) |
| **ETHUSDT** | $1,601.54 | 🟡 **HOLD LONG** | **+1.45%** | `MACRO_BULL` | `49%` | `-14.2 bps` | Posição LONG ativa há 20.0h (PnL: -2.29% · Stop ATR 1h: $1,565.80 · MACRO_BULL) |
| **SOLUSDT** | $60.23 | ⚪ **CASH** | **+0.39%** | `MACRO_BEAR` | `53%` | `-73.1 bps` | Tendência neutra (+0.39% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 07:45:45 UTC` | Patrimônio: **$971.38 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,355.98 | ⚪ **CASH** | **+1.15%** | `MACRO_BEAR` | `45%` | `+18.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.15%) |
| **ETHUSDT** | $1,598.82 | 🟡 **HOLD LONG** | **+1.46%** | `MACRO_BULL` | `49%` | `-2.7 bps` | Posição LONG ativa há 19.7h (PnL: -2.45% · Stop ATR 1h: $1,564.76 · MACRO_BULL) |
| **SOLUSDT** | $60.13 | ⚪ **CASH** | **+0.39%** | `MACRO_BEAR` | `53%` | `-45.1 bps` | Tendência neutra (+0.39% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 07:30:53 UTC` | Patrimônio: **$971.37 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,326.84 | ⚪ **CASH** | **+1.15%** | `MACRO_BEAR` | `45%` | `+18.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.15%) |
| **ETHUSDT** | $1,598.77 | 🟡 **HOLD LONG** | **+1.46%** | `MACRO_BULL` | `49%` | `-2.7 bps` | Posição LONG ativa há 19.5h (PnL: -2.46% · Stop ATR 1h: $1,564.76 · MACRO_BULL) |
| **SOLUSDT** | $60.13 | ⚪ **CASH** | **+0.39%** | `MACRO_BEAR` | `53%` | `-45.1 bps` | Tendência neutra (+0.39% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 07:15:42 UTC` | Patrimônio: **$971.61 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,369.65 | ⚪ **CASH** | **+1.15%** | `MACRO_BEAR` | `45%` | `+18.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.15%) |
| **ETHUSDT** | $1,600.71 | 🟡 **HOLD LONG** | **+1.46%** | `MACRO_BULL` | `49%` | `-2.7 bps` | Posição LONG ativa há 19.2h (PnL: -2.34% · Stop ATR 1h: $1,564.76 · MACRO_BULL) |
| **SOLUSDT** | $60.19 | ⚪ **CASH** | **+0.39%** | `MACRO_BEAR` | `53%` | `-45.1 bps` | Tendência neutra (+0.39% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 07:00:48 UTC` | Patrimônio: **$971.82 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,383.13 | ⚪ **CASH** | **+1.15%** | `MACRO_BEAR` | `45%` | `+18.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.15%) |
| **ETHUSDT** | $1,602.37 | 🟡 **HOLD LONG** | **+1.46%** | `MACRO_BULL` | `49%` | `-2.7 bps` | Posição LONG ativa há 19.0h (PnL: -2.24% · Stop ATR 1h: $1,564.76 · MACRO_BULL) |
| **SOLUSDT** | $60.22 | ⚪ **CASH** | **+0.39%** | `MACRO_BEAR` | `53%` | `-45.1 bps` | Tendência neutra (+0.39% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 06:45:52 UTC` | Patrimônio: **$971.92 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,393.17 | ⚪ **CASH** | **+1.18%** | `MACRO_BEAR` | `45%` | `+7.6 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.18%) |
| **ETHUSDT** | $1,603.19 | 🟡 **HOLD LONG** | **+1.46%** | `MACRO_BULL` | `48%` | `+10.7 bps` | Posição LONG ativa há 18.7h (PnL: -2.19% · Stop ATR 1h: $1,565.09 · MACRO_BULL) |
| **SOLUSDT** | $60.14 | ⚪ **CASH** | **+0.39%** | `MACRO_BEAR` | `53%` | `-76.6 bps` | Tendência neutra (+0.39% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 06:30:53 UTC` | Patrimônio: **$971.86 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,389.10 | ⚪ **CASH** | **+1.18%** | `MACRO_BEAR` | `45%` | `+7.6 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.18%) |
| **ETHUSDT** | $1,602.67 | 🟡 **HOLD LONG** | **+1.46%** | `MACRO_BULL` | `48%` | `+10.7 bps` | Posição LONG ativa há 18.5h (PnL: -2.22% · Stop ATR 1h: $1,565.09 · MACRO_BULL) |
| **SOLUSDT** | $60.09 | ⚪ **CASH** | **+0.39%** | `MACRO_BEAR` | `53%` | `-76.6 bps` | Tendência neutra (+0.39% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 06:16:03 UTC` | Patrimônio: **$970.98 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,185.51 | ⚪ **CASH** | **+1.18%** | `MACRO_BEAR` | `45%` | `+7.6 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.18%) |
| **ETHUSDT** | $1,595.65 | 🟡 **HOLD LONG** | **+1.46%** | `MACRO_BULL` | `48%` | `+10.7 bps` | Posição LONG ativa há 18.2h (PnL: -2.65% · Stop ATR 1h: $1,565.09 · MACRO_BULL) |
| **SOLUSDT** | $59.92 | ⚪ **CASH** | **+0.39%** | `MACRO_BEAR` | `53%` | `-76.6 bps` | Tendência neutra (+0.39% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-01 06:00:58 UTC` | Patrimônio: **$970.76 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,180.21 | ⚪ **CASH** | **+1.18%** | `MACRO_BEAR` | `45%` | `+7.6 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.18%) |
| **ETHUSDT** | $1,593.81 | 🟡 **HOLD LONG** | **+1.46%** | `MACRO_BULL` | `48%` | `+10.7 bps` | Posição LONG ativa há 18.0h (PnL: -2.76% · Stop ATR 1h: $1,565.09 · MACRO_BULL) |
| **SOLUSDT** | $59.89 | ⚪ **CASH** | **+0.39%** | `MACRO_BEAR` | `53%` | `-76.6 bps` | Tendência neutra (+0.39% dentro do buffer ±0.80%) |
