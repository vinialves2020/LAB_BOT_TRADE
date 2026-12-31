# 📋 BOT_TRADE V6.1 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.1 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x` em candle 1h fechado + Hard Stop `-10%` ao vivo), filtro assimétrico contra `LONG` em `MACRO_BEAR` e Ensemble 5x XGBoost com circuit breaker OOS.

**Última Atualização**: `2026-12-31 15:46:07 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-31 15:46:07 UTC` | Patrimônio: **$974.38 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,239.94 | ⚪ **CASH** | **+1.76%** | `MACRO_BEAR` | `46%` | `-25.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.76%) |
| **ETHUSDT** | $1,623.03 | 🟡 **HOLD LONG** | **+1.91%** | `MACRO_BULL` | `48%` | `-0.2 bps` | Posição LONG ativa há 3.7h (PnL: -0.98% · Stop ATR 1h: $1,565.51 · MACRO_BULL) |
| **SOLUSDT** | $60.28 | ⚪ **CASH** | **+0.88%** | `MACRO_BEAR` | `51%` | `+92.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +0.88%) |

---

### 🕒 Ciclo `2026-12-31 15:30:49 UTC` | Patrimônio: **$975.25 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,435.07 | ⚪ **CASH** | **+1.76%** | `MACRO_BEAR` | `46%` | `-25.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.76%) |
| **ETHUSDT** | $1,630.01 | 🟡 **HOLD LONG** | **+1.91%** | `MACRO_BULL` | `48%` | `-0.2 bps` | Posição LONG ativa há 3.5h (PnL: -0.55% · Stop ATR 1h: $1,565.51 · MACRO_BULL) |
| **SOLUSDT** | $60.83 | ⚪ **CASH** | **+0.88%** | `MACRO_BEAR` | `51%` | `+92.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +0.88%) |

---

### 🕒 Ciclo `2026-12-31 15:16:07 UTC` | Patrimônio: **$975.19 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,487.43 | ⚪ **CASH** | **+1.76%** | `MACRO_BEAR` | `46%` | `-25.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.76%) |
| **ETHUSDT** | $1,629.55 | 🟡 **HOLD LONG** | **+1.91%** | `MACRO_BULL` | `48%` | `-0.2 bps` | Posição LONG ativa há 3.2h (PnL: -0.58% · Stop ATR 1h: $1,565.51 · MACRO_BULL) |
| **SOLUSDT** | $60.85 | ⚪ **CASH** | **+0.88%** | `MACRO_BEAR` | `51%` | `+92.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +0.88%) |

---

### 🕒 Ciclo `2026-12-31 15:01:08 UTC` | Patrimônio: **$975.77 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,732.34 | ⚪ **CASH** | **+1.76%** | `MACRO_BEAR` | `46%` | `-25.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.76%) |
| **ETHUSDT** | $1,634.18 | 🟡 **HOLD LONG** | **+1.91%** | `MACRO_BULL` | `48%` | `-0.2 bps` | Posição LONG ativa há 3.0h (PnL: -0.30% · Stop ATR 1h: $1,565.51 · MACRO_BULL) |
| **SOLUSDT** | $61.51 | ⚪ **CASH** | **+0.88%** | `MACRO_BEAR` | `51%` | `+92.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +0.88%) |

---

### 🕒 Ciclo `2026-12-31 14:46:06 UTC` | Patrimônio: **$976.76 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,952.20 | ⚪ **CASH** | **+1.72%** | `MACRO_BEAR` | `46%` | `-34.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.72%) |
| **ETHUSDT** | $1,642.18 | 🟡 **HOLD LONG** | **+1.86%** | `MACRO_BULL` | `48%` | `-8.6 bps` | Posição LONG ativa há 2.7h (PnL: +0.19% · Stop ATR 1h: $1,566.63 · MACRO_BULL) |
| **SOLUSDT** | $62.34 | ⚪ **CASH** | **+0.83%** | `MACRO_BEAR` | `49%` | `+92.5 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +0.83%) |

---

### 🕒 Ciclo `2026-12-31 14:30:57 UTC` | Patrimônio: **$977.67 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,014.40 | ⚪ **CASH** | **+1.72%** | `MACRO_BEAR` | `46%` | `-34.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.72%) |
| **ETHUSDT** | $1,649.56 | 🟡 **HOLD LONG** | **+1.86%** | `MACRO_BULL` | `48%` | `-8.6 bps` | Posição LONG ativa há 2.5h (PnL: +0.64% · Stop ATR 1h: $1,566.63 · MACRO_BULL) |
| **SOLUSDT** | $62.95 | ⚪ **CASH** | **+0.83%** | `MACRO_BEAR` | `49%` | `+92.5 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +0.83%) |

---

### 🕒 Ciclo `2026-12-31 14:16:06 UTC` | Patrimônio: **$977.14 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,009.71 | ⚪ **CASH** | **+1.72%** | `MACRO_BEAR` | `46%` | `-34.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.72%) |
| **ETHUSDT** | $1,645.29 | 🟡 **HOLD LONG** | **+1.86%** | `MACRO_BULL` | `48%` | `-8.6 bps` | Posição LONG ativa há 2.2h (PnL: +0.38% · Stop ATR 1h: $1,566.63 · MACRO_BULL) |
| **SOLUSDT** | $62.70 | ⚪ **CASH** | **+0.83%** | `MACRO_BEAR` | `49%` | `+92.5 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +0.83%) |

---

### 🕒 Ciclo `2026-12-31 14:00:53 UTC` | Patrimônio: **$976.72 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,977.28 | ⚪ **CASH** | **+1.72%** | `MACRO_BEAR` | `46%` | `-34.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.72%) |
| **ETHUSDT** | $1,641.84 | 🟡 **HOLD LONG** | **+1.86%** | `MACRO_BULL` | `48%` | `-8.6 bps` | Posição LONG ativa há 2.0h (PnL: +0.17% · Stop ATR 1h: $1,566.63 · MACRO_BULL) |
| **SOLUSDT** | $62.80 | ⚪ **CASH** | **+0.83%** | `MACRO_BEAR` | `49%` | `+92.5 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +0.83%) |

---

### 🕒 Ciclo `2026-12-31 13:46:04 UTC` | Patrimônio: **$976.17 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,900.15 | ⚪ **CASH** | **+1.67%** | `MACRO_BEAR` | `46%` | `-38.6 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.67%) |
| **ETHUSDT** | $1,637.44 | 🟡 **HOLD LONG** | **+1.80%** | `MACRO_BULL` | `48%` | `-8.4 bps` | Posição LONG ativa há 1.7h (PnL: -0.10% · Stop ATR 1h: $1,565.79 · MACRO_BULL) |
| **SOLUSDT** | $62.51 | ⚪ **CASH** | **+0.73%** | `MACRO_BEAR` | `49%` | `+119.9 bps` | Tendência neutra (+0.73% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 13:30:50 UTC` | Patrimônio: **$976.03 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,912.31 | ⚪ **CASH** | **+1.67%** | `MACRO_BEAR` | `46%` | `-38.6 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.67%) |
| **ETHUSDT** | $1,636.28 | 🟡 **HOLD LONG** | **+1.80%** | `MACRO_BULL` | `48%` | `-8.4 bps` | Posição LONG ativa há 1.5h (PnL: -0.17% · Stop ATR 1h: $1,565.79 · MACRO_BULL) |
| **SOLUSDT** | $62.55 | ⚪ **CASH** | **+0.73%** | `MACRO_BEAR` | `49%` | `+119.9 bps` | Tendência neutra (+0.73% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 13:15:55 UTC` | Patrimônio: **$976.47 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,051.07 | ⚪ **CASH** | **+1.67%** | `MACRO_BEAR` | `46%` | `-38.6 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.67%) |
| **ETHUSDT** | $1,639.84 | 🟡 **HOLD LONG** | **+1.80%** | `MACRO_BULL` | `48%` | `-8.4 bps` | Posição LONG ativa há 1.2h (PnL: +0.05% · Stop ATR 1h: $1,565.79 · MACRO_BULL) |
| **SOLUSDT** | $62.71 | ⚪ **CASH** | **+0.73%** | `MACRO_BEAR` | `49%` | `+119.9 bps` | Tendência neutra (+0.73% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 13:00:56 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,044.29 | ⚪ **CASH** | **+1.67%** | `MACRO_BEAR` | `46%` | `-38.6 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.67%) |
| **ETHUSDT** | $1,640.31 | 🟡 **HOLD LONG** | **+1.80%** | `MACRO_BULL` | `48%` | `-8.4 bps` | Posição LONG ativa há 1.0h (PnL: +0.08% · Stop ATR 1h: $1,565.79 · MACRO_BULL) |
| **SOLUSDT** | $62.59 | ⚪ **CASH** | **+0.73%** | `MACRO_BEAR` | `49%` | `+119.9 bps` | Tendência neutra (+0.73% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 12:45:52 UTC` | Patrimônio: **$976.54 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,025.12 | ⚪ **CASH** | **+1.60%** | `MACRO_BEAR` | `46%` | `-20.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.60%) |
| **ETHUSDT** | $1,640.46 | 🟡 **HOLD LONG** | **+1.74%** | `MACRO_BULL` | `48%` | `-17.1 bps` | Posição LONG ativa há 0.7h (PnL: +0.09% · Stop ATR 1h: $1,565.75 · MACRO_BULL) |
| **SOLUSDT** | $62.22 | ⚪ **CASH** | **+0.63%** | `MACRO_BEAR` | `48%` | `+132.0 bps` | Tendência neutra (+0.63% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 12:15:55 UTC` | Patrimônio: **$976.31 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,008.73 | ⚪ **CASH** | **+1.60%** | `MACRO_BEAR` | `46%` | `-20.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.60%) |
| **ETHUSDT** | $1,638.57 | 🟡 **HOLD LONG** | **+1.74%** | `MACRO_BULL` | `48%` | `-17.1 bps` | Posição LONG ativa há 0.2h (PnL: -0.03% · Stop ATR 1h: $1,565.75 · MACRO_BULL) |
| **SOLUSDT** | $61.49 | ⚪ **CASH** | **+0.63%** | `MACRO_BEAR` | `48%` | `+132.0 bps` | Tendência neutra (+0.63% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 12:01:16 UTC` | Patrimônio: **$976.37 USDT** (Caixa: `$772.98`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,009.71 | ⚪ **CASH** | **+1.60%** | `MACRO_BEAR` | `46%` | `-20.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.60%) |
| **ETHUSDT** | $1,639.03 | 🟢 **LONG** | **+1.74%** | `MACRO_BULL` | `48%` | `-17.1 bps` | Entrada CTA LONG 1x [A Favor do Macro] · Spread EMA48/168: +1.74% · Peso: 20.8% · Stop ATR 1h: $1,565.75 |
| **SOLUSDT** | $61.34 | ⚪ **CASH** | **+0.63%** | `MACRO_BEAR` | `48%` | `+132.0 bps` | Tendência neutra (+0.63% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 11:46:00 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,090.97 | ⚪ **CASH** | **+1.53%** | `MACRO_BEAR` | `46%` | `-22.3 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.53%) |
| **ETHUSDT** | $1,641.60 | ⚪ **CASH** | **+1.67%** | `MACRO_BEAR` | `48%` | `-11.9 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.67%) |
| **SOLUSDT** | $61.36 | ⚪ **CASH** | **+0.57%** | `MACRO_BEAR` | `47%` | `+117.2 bps` | Tendência neutra (+0.57% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 11:30:59 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,059.37 | ⚪ **CASH** | **+1.53%** | `MACRO_BEAR` | `46%` | `-22.3 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.53%) |
| **ETHUSDT** | $1,640.06 | ⚪ **CASH** | **+1.67%** | `MACRO_BEAR` | `48%` | `-11.9 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.67%) |
| **SOLUSDT** | $61.07 | ⚪ **CASH** | **+0.57%** | `MACRO_BEAR` | `47%` | `+117.2 bps` | Tendência neutra (+0.57% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 11:15:58 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,064.68 | ⚪ **CASH** | **+1.53%** | `MACRO_BEAR` | `46%` | `-22.3 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.53%) |
| **ETHUSDT** | $1,637.17 | ⚪ **CASH** | **+1.67%** | `MACRO_BEAR` | `48%` | `-11.9 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.67%) |
| **SOLUSDT** | $60.98 | ⚪ **CASH** | **+0.57%** | `MACRO_BEAR` | `47%` | `+117.2 bps` | Tendência neutra (+0.57% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 11:01:05 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,868.01 | ⚪ **CASH** | **+1.53%** | `MACRO_BEAR` | `46%` | `-22.3 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.53%) |
| **ETHUSDT** | $1,632.59 | ⚪ **CASH** | **+1.67%** | `MACRO_BEAR` | `48%` | `-11.9 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.67%) |
| **SOLUSDT** | $60.77 | ⚪ **CASH** | **+0.57%** | `MACRO_BEAR` | `47%` | `+117.2 bps` | Tendência neutra (+0.57% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 10:45:53 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,011.75 | ⚪ **CASH** | **+1.47%** | `MACRO_BEAR` | `46%` | `-14.8 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.47%) |
| **ETHUSDT** | $1,635.82 | ⚪ **CASH** | **+1.61%** | `MACRO_BEAR` | `48%` | `-14.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.61%) |
| **SOLUSDT** | $60.89 | ⚪ **CASH** | **+0.55%** | `MACRO_BEAR` | `47%` | `+89.4 bps` | Tendência neutra (+0.55% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 10:30:58 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,825.36 | ⚪ **CASH** | **+1.47%** | `MACRO_BEAR` | `46%` | `-14.8 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.47%) |
| **ETHUSDT** | $1,633.07 | ⚪ **CASH** | **+1.61%** | `MACRO_BEAR` | `48%` | `-14.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.61%) |
| **SOLUSDT** | $60.68 | ⚪ **CASH** | **+0.55%** | `MACRO_BEAR` | `47%` | `+89.4 bps` | Tendência neutra (+0.55% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 10:15:59 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,005.64 | ⚪ **CASH** | **+1.47%** | `MACRO_BEAR` | `46%` | `-14.8 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.47%) |
| **ETHUSDT** | $1,637.46 | ⚪ **CASH** | **+1.61%** | `MACRO_BEAR` | `48%` | `-14.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.61%) |
| **SOLUSDT** | $60.80 | ⚪ **CASH** | **+0.55%** | `MACRO_BEAR` | `47%` | `+89.4 bps` | Tendência neutra (+0.55% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 10:01:12 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,888.88 | ⚪ **CASH** | **+1.47%** | `MACRO_BEAR` | `46%` | `-14.8 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.47%) |
| **ETHUSDT** | $1,635.30 | ⚪ **CASH** | **+1.61%** | `MACRO_BEAR` | `48%` | `-14.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.61%) |
| **SOLUSDT** | $60.70 | ⚪ **CASH** | **+0.55%** | `MACRO_BEAR` | `47%` | `+89.4 bps` | Tendência neutra (+0.55% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 09:30:59 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,713.00 | ⚪ **CASH** | **+1.40%** | `MACRO_BEAR` | `46%` | `-16.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.40%) |
| **ETHUSDT** | $1,628.96 | ⚪ **CASH** | **+1.55%** | `MACRO_BEAR` | `48%` | `-14.2 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.55%) |
| **SOLUSDT** | $60.36 | ⚪ **CASH** | **+0.53%** | `MACRO_BEAR` | `47%` | `+91.3 bps` | Tendência neutra (+0.53% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 09:16:12 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,101.37 | ⚪ **CASH** | **+1.40%** | `MACRO_BEAR` | `46%` | `-16.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.40%) |
| **ETHUSDT** | $1,639.88 | ⚪ **CASH** | **+1.55%** | `MACRO_BEAR` | `48%` | `-14.2 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.55%) |
| **SOLUSDT** | $60.89 | ⚪ **CASH** | **+0.53%** | `MACRO_BEAR` | `47%` | `+91.3 bps` | Tendência neutra (+0.53% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 09:01:14 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,997.04 | ⚪ **CASH** | **+1.40%** | `MACRO_BEAR` | `46%` | `-16.1 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.40%) |
| **ETHUSDT** | $1,636.22 | ⚪ **CASH** | **+1.55%** | `MACRO_BEAR` | `48%` | `-14.2 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.55%) |
| **SOLUSDT** | $60.75 | ⚪ **CASH** | **+0.53%** | `MACRO_BEAR` | `47%` | `+91.3 bps` | Tendência neutra (+0.53% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 08:46:02 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,065.64 | ⚪ **CASH** | **+1.32%** | `MACRO_BEAR` | `46%` | `-14.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.32%) |
| **ETHUSDT** | $1,638.64 | ⚪ **CASH** | **+1.47%** | `MACRO_BEAR` | `48%` | `-0.0 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.47%) |
| **SOLUSDT** | $60.95 | ⚪ **CASH** | **+0.50%** | `MACRO_BEAR` | `47%` | `+84.8 bps` | Tendência neutra (+0.50% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 08:30:59 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,148.78 | ⚪ **CASH** | **+1.32%** | `MACRO_BEAR` | `46%` | `-14.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.32%) |
| **ETHUSDT** | $1,641.82 | ⚪ **CASH** | **+1.47%** | `MACRO_BEAR` | `48%` | `-0.0 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.47%) |
| **SOLUSDT** | $60.98 | ⚪ **CASH** | **+0.50%** | `MACRO_BEAR` | `47%` | `+84.8 bps` | Tendência neutra (+0.50% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 08:15:55 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,081.79 | ⚪ **CASH** | **+1.32%** | `MACRO_BEAR` | `46%` | `-14.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.32%) |
| **ETHUSDT** | $1,638.46 | ⚪ **CASH** | **+1.47%** | `MACRO_BEAR` | `48%` | `-0.0 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.47%) |
| **SOLUSDT** | $60.85 | ⚪ **CASH** | **+0.50%** | `MACRO_BEAR` | `47%` | `+84.8 bps` | Tendência neutra (+0.50% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 08:01:03 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,266.35 | ⚪ **CASH** | **+1.32%** | `MACRO_BEAR` | `46%` | `-14.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.32%) |
| **ETHUSDT** | $1,646.17 | ⚪ **CASH** | **+1.47%** | `MACRO_BEAR` | `48%` | `-0.0 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.47%) |
| **SOLUSDT** | $61.03 | ⚪ **CASH** | **+0.50%** | `MACRO_BEAR` | `47%` | `+84.8 bps` | Tendência neutra (+0.50% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 07:46:04 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,317.70 | ⚪ **CASH** | **+1.22%** | `MACRO_BEAR` | `46%` | `-1.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.22%) |
| **ETHUSDT** | $1,650.58 | ⚪ **CASH** | **+1.38%** | `MACRO_BEAR` | `49%` | `-0.2 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.38%) |
| **SOLUSDT** | $61.27 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `47%` | `+81.3 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 07:31:02 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,153.81 | ⚪ **CASH** | **+1.22%** | `MACRO_BEAR` | `46%` | `-1.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.22%) |
| **ETHUSDT** | $1,646.89 | ⚪ **CASH** | **+1.38%** | `MACRO_BEAR` | `49%` | `-0.2 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.38%) |
| **SOLUSDT** | $61.17 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `47%` | `+81.3 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 07:15:51 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,957.17 | ⚪ **CASH** | **+1.22%** | `MACRO_BEAR` | `46%` | `-1.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.22%) |
| **ETHUSDT** | $1,641.21 | ⚪ **CASH** | **+1.38%** | `MACRO_BEAR` | `49%` | `-0.2 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.38%) |
| **SOLUSDT** | $60.95 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `47%` | `+81.3 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 07:01:04 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,949.40 | ⚪ **CASH** | **+1.22%** | `MACRO_BEAR` | `46%` | `-1.4 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.22%) |
| **ETHUSDT** | $1,641.93 | ⚪ **CASH** | **+1.38%** | `MACRO_BEAR` | `49%` | `-0.2 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.38%) |
| **SOLUSDT** | $61.03 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `47%` | `+81.3 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 06:45:57 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,194.44 | ⚪ **CASH** | **+1.12%** | `MACRO_BEAR` | `46%` | `-9.3 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.12%) |
| **ETHUSDT** | $1,648.31 | ⚪ **CASH** | **+1.28%** | `MACRO_BEAR` | `48%` | `+28.9 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.28%) |
| **SOLUSDT** | $61.37 | ⚪ **CASH** | **+0.42%** | `MACRO_BEAR` | `47%` | `+117.5 bps` | Tendência neutra (+0.42% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-31 06:31:03 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,216.40 | ⚪ **CASH** | **+1.12%** | `MACRO_BEAR` | `46%` | `-9.3 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.12%) |
| **ETHUSDT** | $1,649.51 | ⚪ **CASH** | **+1.28%** | `MACRO_BEAR` | `48%` | `+28.9 bps` | Sinal LONG bloqueado em MACRO_BEAR (V6.1 aguarda confirmação EMA168 >= EMA720 · Spread: +1.28%) |
| **SOLUSDT** | $61.30 | ⚪ **CASH** | **+0.42%** | `MACRO_BEAR` | `47%` | `+117.5 bps` | Tendência neutra (+0.42% dentro do buffer ±0.80%) |
