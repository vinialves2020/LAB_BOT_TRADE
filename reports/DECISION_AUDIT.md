# 📋 BOT_TRADE V6.1 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.1 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x` em candle 1h fechado + Hard Stop `-10%` ao vivo), filtro assimétrico contra `LONG` em `MACRO_BEAR` e Ensemble 5x XGBoost com circuit breaker OOS.

**Última Atualização**: `2027-01-02 16:45:49 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2027-01-02 16:45:49 UTC` | Patrimônio: **$968.14 USDT** (Caixa: `$587.74`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,793.65 | 🟠 **HOLD SHORT** | **-1.05%** | `MACRO_BEAR` | `47%` | `+31.0 bps` | Posição SHORT ativa há 3.7h (PnL: +0.44% · Stop ATR 1h: $48,989.66 · MACRO_BEAR) |
| **ETHUSDT** | $1,492.70 | ⚪ **CASH** | **-0.45%** | `MACRO_BULL` | `51%` | `-89.2 bps` | Tendência neutra (-0.45% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.75 | 🟠 **HOLD SHORT** | **-1.11%** | `MACRO_BEAR` | `56%` | `-21.6 bps` | Posição SHORT ativa há 4.7h (PnL: +1.53% · Stop ATR 1h: $60.42 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 16:30:48 UTC` | Patrimônio: **$967.26 USDT** (Caixa: `$587.74`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,873.78 | 🟠 **HOLD SHORT** | **-1.05%** | `MACRO_BEAR` | `47%` | `+31.0 bps` | Posição SHORT ativa há 3.5h (PnL: +0.27% · Stop ATR 1h: $48,989.66 · MACRO_BEAR) |
| **ETHUSDT** | $1,493.91 | ⚪ **CASH** | **-0.45%** | `MACRO_BULL` | `51%` | `-89.2 bps` | Tendência neutra (-0.45% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.93 | 🟠 **HOLD SHORT** | **-1.11%** | `MACRO_BEAR` | `56%` | `-21.6 bps` | Posição SHORT ativa há 4.5h (PnL: +1.21% · Stop ATR 1h: $60.42 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 16:15:35 UTC` | Patrimônio: **$966.23 USDT** (Caixa: `$587.74`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,958.71 | 🟠 **HOLD SHORT** | **-1.05%** | `MACRO_BEAR` | `47%` | `+31.0 bps` | Posição SHORT ativa há 3.2h (PnL: +0.09% · Stop ATR 1h: $48,989.66 · MACRO_BEAR) |
| **ETHUSDT** | $1,500.50 | ⚪ **CASH** | **-0.45%** | `MACRO_BULL` | `51%` | `-89.2 bps` | Tendência neutra (-0.45% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.15 | 🟠 **HOLD SHORT** | **-1.11%** | `MACRO_BEAR` | `56%` | `-21.6 bps` | Posição SHORT ativa há 4.2h (PnL: +0.83% · Stop ATR 1h: $60.42 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 16:00:57 UTC` | Patrimônio: **$966.35 USDT** (Caixa: `$587.74`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,945.34 | 🟠 **HOLD SHORT** | **-1.05%** | `MACRO_BEAR` | `47%` | `+31.0 bps` | Posição SHORT ativa há 3.0h (PnL: +0.12% · Stop ATR 1h: $48,989.66 · MACRO_BEAR) |
| **ETHUSDT** | $1,496.65 | ⚪ **CASH** | **-0.45%** | `MACRO_BULL` | `51%` | `-89.2 bps` | Tendência neutra (-0.45% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.13 | 🟠 **HOLD SHORT** | **-1.11%** | `MACRO_BEAR` | `56%` | `-21.6 bps` | Posição SHORT ativa há 4.0h (PnL: +0.87% · Stop ATR 1h: $60.42 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 15:45:51 UTC` | Patrimônio: **$971.06 USDT** (Caixa: `$587.74`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,323.19 | 🟠 **HOLD SHORT** | **-0.98%** | `MACRO_BEAR` | `47%` | `-5.5 bps` | Posição SHORT ativa há 2.7h (PnL: +1.44% · Stop ATR 1h: $48,944.10 · MACRO_BEAR) |
| **ETHUSDT** | $1,477.12 | ⚪ **CASH** | **-0.33%** | `MACRO_BULL` | `51%` | `-107.3 bps` | Tendência neutra (-0.33% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.46 | 🟠 **HOLD SHORT** | **-1.04%** | `MACRO_BEAR` | `56%` | `-22.1 bps` | Posição SHORT ativa há 3.7h (PnL: +2.03% · Stop ATR 1h: $60.40 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 15:30:54 UTC` | Patrimônio: **$969.84 USDT** (Caixa: `$587.74`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,488.14 | 🟠 **HOLD SHORT** | **-0.98%** | `MACRO_BEAR` | `47%` | `-5.5 bps` | Posição SHORT ativa há 2.5h (PnL: +1.09% · Stop ATR 1h: $48,944.10 · MACRO_BEAR) |
| **ETHUSDT** | $1,491.48 | ⚪ **CASH** | **-0.33%** | `MACRO_BULL` | `51%` | `-107.3 bps` | Tendência neutra (-0.33% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.63 | 🟠 **HOLD SHORT** | **-1.04%** | `MACRO_BEAR` | `56%` | `-22.1 bps` | Posição SHORT ativa há 3.5h (PnL: +1.74% · Stop ATR 1h: $60.40 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 15:15:43 UTC` | Patrimônio: **$967.78 USDT** (Caixa: `$587.74`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,727.44 | 🟠 **HOLD SHORT** | **-0.98%** | `MACRO_BEAR` | `47%` | `-5.5 bps` | Posição SHORT ativa há 2.2h (PnL: +0.58% · Stop ATR 1h: $48,944.10 · MACRO_BEAR) |
| **ETHUSDT** | $1,503.78 | ⚪ **CASH** | **-0.33%** | `MACRO_BULL` | `51%` | `-107.3 bps` | Tendência neutra (-0.33% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.97 | 🟠 **HOLD SHORT** | **-1.04%** | `MACRO_BEAR` | `56%` | `-22.1 bps` | Posição SHORT ativa há 3.2h (PnL: +1.15% · Stop ATR 1h: $60.40 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 15:00:59 UTC` | Patrimônio: **$967.63 USDT** (Caixa: `$587.74`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,692.58 | 🟠 **HOLD SHORT** | **-0.98%** | `MACRO_BEAR` | `47%` | `-5.5 bps` | Posição SHORT ativa há 2.0h (PnL: +0.65% · Stop ATR 1h: $48,944.10 · MACRO_BEAR) |
| **ETHUSDT** | $1,505.72 | ⚪ **CASH** | **-0.33%** | `MACRO_BULL` | `51%` | `-107.3 bps` | Tendência neutra (-0.33% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.07 | 🟠 **HOLD SHORT** | **-1.04%** | `MACRO_BEAR` | `56%` | `-22.1 bps` | Posição SHORT ativa há 3.0h (PnL: +0.97% · Stop ATR 1h: $60.40 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 14:45:40 UTC` | Patrimônio: **$966.72 USDT** (Caixa: `$587.74`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,820.58 | 🟠 **HOLD SHORT** | **-0.90%** | `MACRO_BEAR` | `47%` | `-8.9 bps` | Posição SHORT ativa há 1.7h (PnL: +0.38% · Stop ATR 1h: $49,170.13 · MACRO_BEAR) |
| **ETHUSDT** | $1,510.69 | ⚪ **CASH** | **-0.22%** | `MACRO_BULL` | `50%` | `-125.7 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.19 | 🟠 **HOLD SHORT** | **-0.95%** | `MACRO_BEAR` | `56%` | `-62.2 bps` | Posição SHORT ativa há 2.7h (PnL: +0.76% · Stop ATR 1h: $60.86 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 14:31:06 UTC` | Patrimônio: **$966.96 USDT** (Caixa: `$587.74`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,778.67 | 🟠 **HOLD SHORT** | **-0.90%** | `MACRO_BEAR` | `47%` | `-8.9 bps` | Posição SHORT ativa há 1.5h (PnL: +0.47% · Stop ATR 1h: $49,170.13 · MACRO_BEAR) |
| **ETHUSDT** | $1,513.04 | ⚪ **CASH** | **-0.22%** | `MACRO_BULL` | `50%` | `-125.7 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.17 | 🟠 **HOLD SHORT** | **-0.95%** | `MACRO_BEAR` | `56%` | `-62.2 bps` | Posição SHORT ativa há 2.5h (PnL: +0.80% · Stop ATR 1h: $60.86 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 14:15:40 UTC` | Patrimônio: **$967.61 USDT** (Caixa: `$587.74`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,711.32 | 🟠 **HOLD SHORT** | **-0.90%** | `MACRO_BEAR` | `47%` | `-8.9 bps` | Posição SHORT ativa há 1.2h (PnL: +0.61% · Stop ATR 1h: $49,170.13 · MACRO_BEAR) |
| **ETHUSDT** | $1,509.80 | ⚪ **CASH** | **-0.22%** | `MACRO_BULL` | `50%` | `-125.7 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.05 | 🟠 **HOLD SHORT** | **-0.95%** | `MACRO_BEAR` | `56%` | `-62.2 bps` | Posição SHORT ativa há 2.2h (PnL: +1.01% · Stop ATR 1h: $60.86 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 14:00:48 UTC` | Patrimônio: **$965.35 USDT** (Caixa: `$587.74`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,914.52 | 🟠 **HOLD SHORT** | **-0.90%** | `MACRO_BEAR` | `47%` | `-8.9 bps` | Posição SHORT ativa há 1.0h (PnL: +0.18% · Stop ATR 1h: $49,170.13 · MACRO_BEAR) |
| **ETHUSDT** | $1,524.57 | ⚪ **CASH** | **-0.22%** | `MACRO_BULL` | `50%` | `-125.7 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.51 | 🟠 **HOLD SHORT** | **-0.95%** | `MACRO_BEAR` | `56%` | `-62.2 bps` | Posição SHORT ativa há 2.0h (PnL: +0.21% · Stop ATR 1h: $60.86 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 13:45:49 UTC` | Patrimônio: **$963.89 USDT** (Caixa: `$587.74`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,091.85 | 🟠 **HOLD SHORT** | **-0.83%** | `MACRO_BEAR` | `47%` | `-12.6 bps` | Posição SHORT ativa há 0.7h (PnL: -0.20% · Stop ATR 1h: $49,274.87 · MACRO_BEAR) |
| **ETHUSDT** | $1,531.40 | ⚪ **CASH** | **-0.13%** | `MACRO_BULL` | `50%` | `-131.7 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.74 | 🟠 **HOLD SHORT** | **-0.88%** | `MACRO_BEAR` | `56%` | `-57.6 bps` | Posição SHORT ativa há 1.7h (PnL: -0.19% · Stop ATR 1h: $60.86 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 13:30:57 UTC` | Patrimônio: **$964.63 USDT** (Caixa: `$587.74`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,078.91 | 🟠 **HOLD SHORT** | **-0.83%** | `MACRO_BEAR` | `47%` | `-12.6 bps` | Posição SHORT ativa há 0.5h (PnL: -0.17% · Stop ATR 1h: $49,274.87 · MACRO_BEAR) |
| **ETHUSDT** | $1,530.39 | ⚪ **CASH** | **-0.13%** | `MACRO_BULL` | `50%` | `-131.7 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.51 | 🟠 **HOLD SHORT** | **-0.88%** | `MACRO_BEAR` | `56%` | `-57.6 bps` | Posição SHORT ativa há 1.5h (PnL: +0.21% · Stop ATR 1h: $60.86 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 13:15:46 UTC` | Patrimônio: **$965.39 USDT** (Caixa: `$587.74`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,953.17 | 🟠 **HOLD SHORT** | **-0.83%** | `MACRO_BEAR` | `47%` | `-12.6 bps` | Posição SHORT ativa há 0.2h (PnL: +0.10% · Stop ATR 1h: $49,274.87 · MACRO_BEAR) |
| **ETHUSDT** | $1,525.34 | ⚪ **CASH** | **-0.13%** | `MACRO_BULL` | `50%` | `-131.7 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.44 | 🟠 **HOLD SHORT** | **-0.88%** | `MACRO_BEAR` | `56%` | `-57.6 bps` | Posição SHORT ativa há 1.2h (PnL: +0.33% · Stop ATR 1h: $60.86 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 13:01:16 UTC` | Patrimônio: **$965.04 USDT** (Caixa: `$587.74`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,000.00 | 🔴 **SHORT** | **-0.83%** | `MACRO_BEAR` | `47%` | `-12.6 bps` | Entrada CTA SHORT 1x [A Favor do Macro] · Spread EMA48/168: -0.83% · Peso: 21.3% · Stop ATR 1h: $49,274.87 |
| **ETHUSDT** | $1,526.20 | ⚪ **CASH** | **-0.13%** | `MACRO_BULL` | `50%` | `-131.7 bps` | Tendência neutra (-0.13% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.49 | 🟠 **HOLD SHORT** | **-0.88%** | `MACRO_BEAR` | `56%` | `-57.6 bps` | Posição SHORT ativa há 1.0h (PnL: +0.24% · Stop ATR 1h: $60.86 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 12:45:41 UTC` | Patrimônio: **$965.32 USDT** (Caixa: `$793.03`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,994.56 | ⚪ **CASH** | **-0.76%** | `MACRO_BEAR` | `47%` | `-36.2 bps` | Tendência neutra (-0.76% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,525.81 | ⚪ **CASH** | **-0.05%** | `MACRO_BULL` | `50%` | `-82.2 bps` | Tendência neutra (-0.05% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.45 | 🟠 **HOLD SHORT** | **-0.81%** | `MACRO_BEAR` | `56%` | `-64.9 bps` | Posição SHORT ativa há 0.7h (PnL: +0.31% · Stop ATR 1h: $61.03 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 12:30:56 UTC` | Patrimônio: **$964.96 USDT** (Caixa: `$793.03`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,044.57 | ⚪ **CASH** | **-0.76%** | `MACRO_BEAR` | `47%` | `-36.2 bps` | Tendência neutra (-0.76% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,531.18 | ⚪ **CASH** | **-0.05%** | `MACRO_BULL` | `50%` | `-82.2 bps` | Tendência neutra (-0.05% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.57 | 🟠 **HOLD SHORT** | **-0.81%** | `MACRO_BEAR` | `56%` | `-64.9 bps` | Posição SHORT ativa há 0.5h (PnL: +0.10% · Stop ATR 1h: $61.03 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 12:16:05 UTC` | Patrimônio: **$964.43 USDT** (Caixa: `$793.03`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,189.67 | ⚪ **CASH** | **-0.76%** | `MACRO_BEAR` | `47%` | `-36.2 bps` | Tendência neutra (-0.76% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,534.54 | ⚪ **CASH** | **-0.05%** | `MACRO_BULL` | `50%` | `-82.2 bps` | Tendência neutra (-0.05% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.75 | 🟠 **HOLD SHORT** | **-0.81%** | `MACRO_BEAR` | `56%` | `-64.9 bps` | Posição SHORT ativa há 0.3h (PnL: -0.21% · Stop ATR 1h: $61.03 · MACRO_BEAR) |

---

### 🕒 Ciclo `2027-01-02 12:00:57 UTC` | Patrimônio: **$964.78 USDT** (Caixa: `$793.03`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,144.84 | ⚪ **CASH** | **-0.76%** | `MACRO_BEAR` | `47%` | `-36.2 bps` | Tendência neutra (-0.76% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,531.40 | ⚪ **CASH** | **-0.05%** | `MACRO_BULL` | `50%` | `-82.2 bps` | Tendência neutra (-0.05% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.63 | 🔴 **SHORT** | **-0.81%** | `MACRO_BEAR` | `56%` | `-64.9 bps` | Entrada CTA SHORT 1x [A Favor do Macro] · Spread EMA48/168: -0.81% · Peso: 17.8% · Stop ATR 1h: $61.03 |

---

### 🕒 Ciclo `2027-01-02 11:45:56 UTC` | Patrimônio: **$964.92 USDT** (Caixa: `$964.92`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,141.07 | ⚪ **CASH** | **-0.69%** | `MACRO_BEAR` | `47%` | `-27.4 bps` | Tendência neutra (-0.69% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,529.61 | ⚪ **CASH** | **+0.03%** | `MACRO_BULL` | `50%` | `-145.7 bps` | Tendência neutra (+0.03% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.61 | ⚪ **CASH** | **-0.74%** | `MACRO_BEAR` | `56%` | `-68.3 bps` | Tendência neutra (-0.74% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-02 11:30:43 UTC` | Patrimônio: **$964.92 USDT** (Caixa: `$964.92`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,237.62 | ⚪ **CASH** | **-0.69%** | `MACRO_BEAR` | `47%` | `-27.4 bps` | Tendência neutra (-0.69% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,532.97 | ⚪ **CASH** | **+0.03%** | `MACRO_BULL` | `50%` | `-145.7 bps` | Tendência neutra (+0.03% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.81 | ⚪ **CASH** | **-0.74%** | `MACRO_BEAR` | `56%` | `-68.3 bps` | Tendência neutra (-0.74% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-02 11:15:50 UTC` | Patrimônio: **$964.92 USDT** (Caixa: `$964.92`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,152.71 | ⚪ **CASH** | **-0.69%** | `MACRO_BEAR` | `47%` | `-27.4 bps` | Tendência neutra (-0.69% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,527.79 | ⚪ **CASH** | **+0.03%** | `MACRO_BULL` | `50%` | `-145.7 bps` | Tendência neutra (+0.03% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.70 | ⚪ **CASH** | **-0.74%** | `MACRO_BEAR` | `56%` | `-68.3 bps` | Tendência neutra (-0.74% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-02 11:01:02 UTC` | Patrimônio: **$964.92 USDT** (Caixa: `$964.92`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,199.75 | ⚪ **CASH** | **-0.69%** | `MACRO_BEAR` | `47%` | `-27.4 bps` | Tendência neutra (-0.69% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,528.20 | ⚪ **CASH** | **+0.03%** | `MACRO_BULL` | `50%` | `-145.7 bps` | Tendência neutra (+0.03% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.72 | ⚪ **CASH** | **-0.74%** | `MACRO_BEAR` | `56%` | `-68.3 bps` | Tendência neutra (-0.74% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-02 10:45:50 UTC` | Patrimônio: **$964.92 USDT** (Caixa: `$964.92`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,150.00 | ⚪ **CASH** | **-0.63%** | `MACRO_BEAR` | `48%` | `-58.4 bps` | Tendência neutra (-0.63% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,526.51 | ⚪ **CASH** | **+0.12%** | `MACRO_BULL` | `50%` | `-131.1 bps` | Tendência neutra (+0.12% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.62 | ⚪ **CASH** | **-0.67%** | `MACRO_BEAR` | `56%` | `-51.0 bps` | Tendência neutra (-0.67% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-02 10:30:57 UTC` | Patrimônio: **$964.92 USDT** (Caixa: `$964.92`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,231.83 | ⚪ **CASH** | **-0.63%** | `MACRO_BEAR` | `48%` | `-58.4 bps` | Tendência neutra (-0.63% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,528.40 | ⚪ **CASH** | **+0.12%** | `MACRO_BULL` | `50%` | `-131.1 bps` | Tendência neutra (+0.12% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.71 | ⚪ **CASH** | **-0.67%** | `MACRO_BEAR` | `56%` | `-51.0 bps` | Tendência neutra (-0.67% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-02 10:15:55 UTC` | Patrimônio: **$964.92 USDT** (Caixa: `$964.92`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,057.78 | ⚪ **CASH** | **-0.63%** | `MACRO_BEAR` | `48%` | `-58.4 bps` | Tendência neutra (-0.63% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,524.91 | ⚪ **CASH** | **+0.12%** | `MACRO_BULL` | `50%` | `-131.1 bps` | Tendência neutra (+0.12% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.54 | ⚪ **CASH** | **-0.67%** | `MACRO_BEAR` | `56%` | `-51.0 bps` | Tendência neutra (-0.67% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-02 10:01:14 UTC` | Patrimônio: **$964.92 USDT** (Caixa: `$964.92`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,938.18 | ⚪ **CASH** | **-0.63%** | `MACRO_BEAR` | `48%` | `-58.4 bps` | Tendência neutra (-0.63% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,521.10 | ⚪ **CASH** | **+0.12%** | `MACRO_BULL` | `50%` | `-131.1 bps` | Tendência neutra (+0.12% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.42 | ⚪ **CASH** | **-0.67%** | `MACRO_BEAR` | `56%` | `-51.0 bps` | Tendência neutra (-0.67% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-02 09:45:54 UTC` | Patrimônio: **$964.92 USDT** (Caixa: `$964.92`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,039.51 | ⚪ **CASH** | **-0.54%** | `MACRO_BEAR` | `48%` | `-45.8 bps` | Tendência neutra (-0.54% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,526.06 | ⚪ **CASH** | **+0.23%** | `MACRO_BULL` | `50%` | `-127.0 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.55 | ⚪ **CASH** | **-0.58%** | `MACRO_BEAR` | `57%` | `-68.1 bps` | Tendência neutra (-0.58% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-02 09:30:42 UTC` | Patrimônio: **$964.92 USDT** (Caixa: `$964.92`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,003.85 | ⚪ **CASH** | **-0.54%** | `MACRO_BEAR` | `48%` | `-45.8 bps` | Tendência neutra (-0.54% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,526.02 | ⚪ **CASH** | **+0.23%** | `MACRO_BULL` | `50%` | `-127.0 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.56 | ⚪ **CASH** | **-0.58%** | `MACRO_BEAR` | `57%` | `-68.1 bps` | Tendência neutra (-0.58% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-02 09:15:48 UTC` | Patrimônio: **$964.92 USDT** (Caixa: `$964.92`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,000.01 | ⚪ **CASH** | **-0.54%** | `MACRO_BEAR` | `48%` | `-45.8 bps` | Tendência neutra (-0.54% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,526.42 | ⚪ **CASH** | **+0.23%** | `MACRO_BULL` | `50%` | `-127.0 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.62 | ⚪ **CASH** | **-0.58%** | `MACRO_BEAR` | `57%` | `-68.1 bps` | Tendência neutra (-0.58% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-02 09:01:08 UTC` | Patrimônio: **$964.92 USDT** (Caixa: `$964.92`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,935.60 | ⚪ **CASH** | **-0.54%** | `MACRO_BEAR` | `48%` | `-45.8 bps` | Tendência neutra (-0.54% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,523.49 | ⚪ **CASH** | **+0.23%** | `MACRO_BULL` | `50%` | `-127.0 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.45 | ⚪ **CASH** | **-0.58%** | `MACRO_BEAR` | `57%` | `-68.1 bps` | Tendência neutra (-0.58% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-02 08:45:56 UTC` | Patrimônio: **$964.92 USDT** (Caixa: `$964.92`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,843.40 | ⚪ **CASH** | **-0.45%** | `MACRO_BEAR` | `48%` | `-60.2 bps` | Tendência neutra (-0.45% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,521.51 | ⚪ **CASH** | **+0.34%** | `MACRO_BULL` | `50%` | `-116.3 bps` | Tendência neutra (+0.34% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.38 | ⚪ **CASH** | **-0.49%** | `MACRO_BEAR` | `56%` | `-70.8 bps` | Tendência neutra (-0.49% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-02 08:30:53 UTC` | Patrimônio: **$964.92 USDT** (Caixa: `$964.92`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,906.22 | ⚪ **CASH** | **-0.45%** | `MACRO_BEAR` | `48%` | `-60.2 bps` | Tendência neutra (-0.45% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,523.77 | ⚪ **CASH** | **+0.34%** | `MACRO_BULL` | `50%` | `-116.3 bps` | Tendência neutra (+0.34% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.46 | ⚪ **CASH** | **-0.49%** | `MACRO_BEAR` | `56%` | `-70.8 bps` | Tendência neutra (-0.49% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-02 08:16:04 UTC` | Patrimônio: **$964.92 USDT** (Caixa: `$964.92`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,871.47 | ⚪ **CASH** | **-0.45%** | `MACRO_BEAR` | `48%` | `-60.2 bps` | Tendência neutra (-0.45% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,521.04 | ⚪ **CASH** | **+0.34%** | `MACRO_BULL` | `50%` | `-116.3 bps` | Tendência neutra (+0.34% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.36 | ⚪ **CASH** | **-0.49%** | `MACRO_BEAR` | `56%` | `-70.8 bps` | Tendência neutra (-0.49% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2027-01-02 08:01:14 UTC` | Patrimônio: **$964.92 USDT** (Caixa: `$964.92`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,776.15 | ⚪ **CASH** | **-0.45%** | `MACRO_BEAR` | `48%` | `-60.2 bps` | Tendência neutra (-0.45% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,519.52 | ⚪ **CASH** | **+0.34%** | `MACRO_BULL` | `50%` | `-116.3 bps` | Tendência neutra (+0.34% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.18 | ⚪ **CASH** | **-0.49%** | `MACRO_BEAR` | `56%` | `-70.8 bps` | Tendência neutra (-0.49% dentro do buffer ±0.80%) |
