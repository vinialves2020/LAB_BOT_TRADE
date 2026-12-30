# 📋 BOT_TRADE V6.1 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.1 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x` em candle 1h fechado + Hard Stop `-10%` ao vivo), filtro assimétrico contra `LONG` em `MACRO_BEAR` e Ensemble 5x XGBoost com circuit breaker OOS.

**Última Atualização**: `2026-12-30 18:31:02 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-30 18:31:02 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,430.16 | ⚪ **CASH** | **+0.27%** | `MACRO_BEAR` | `41%` | `+46.7 bps` | Tendência neutra (+0.27% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,562.44 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `44%` | `+50.2 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **SOLUSDT** | $58.88 | ⚪ **CASH** | **+0.11%** | `MACRO_BEAR` | `44%` | `+54.8 bps` | Tendência neutra (+0.11% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 18:15:59 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,238.17 | ⚪ **CASH** | **+0.27%** | `MACRO_BEAR` | `41%` | `+46.7 bps` | Tendência neutra (+0.27% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,551.70 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `44%` | `+50.2 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **SOLUSDT** | $58.60 | ⚪ **CASH** | **+0.11%** | `MACRO_BEAR` | `44%` | `+54.8 bps` | Tendência neutra (+0.11% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 18:00:58 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,444.03 | ⚪ **CASH** | **+0.27%** | `MACRO_BEAR` | `41%` | `+46.7 bps` | Tendência neutra (+0.27% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,557.26 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `44%` | `+50.2 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **SOLUSDT** | $58.82 | ⚪ **CASH** | **+0.11%** | `MACRO_BEAR` | `44%` | `+54.8 bps` | Tendência neutra (+0.11% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 17:45:52 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,567.43 | ⚪ **CASH** | **+0.28%** | `MACRO_BEAR` | `41%` | `+45.3 bps` | Tendência neutra (+0.28% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,565.15 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `44%` | `+58.2 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.16 | ⚪ **CASH** | **+0.16%** | `MACRO_BEAR` | `44%` | `+54.3 bps` | Tendência neutra (+0.16% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 17:31:03 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,677.80 | ⚪ **CASH** | **+0.28%** | `MACRO_BEAR` | `41%` | `+45.3 bps` | Tendência neutra (+0.28% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,568.41 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `44%` | `+58.2 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.44 | ⚪ **CASH** | **+0.16%** | `MACRO_BEAR` | `44%` | `+54.3 bps` | Tendência neutra (+0.16% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 17:15:48 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,736.84 | ⚪ **CASH** | **+0.28%** | `MACRO_BEAR` | `41%` | `+45.3 bps` | Tendência neutra (+0.28% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,570.78 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `44%` | `+58.2 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.49 | ⚪ **CASH** | **+0.16%** | `MACRO_BEAR` | `44%` | `+54.3 bps` | Tendência neutra (+0.16% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 17:01:04 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,656.30 | ⚪ **CASH** | **+0.28%** | `MACRO_BEAR` | `41%` | `+45.3 bps` | Tendência neutra (+0.28% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,568.73 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `44%` | `+58.2 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.45 | ⚪ **CASH** | **+0.16%** | `MACRO_BEAR` | `44%` | `+54.3 bps` | Tendência neutra (+0.16% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 16:46:02 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,685.96 | ⚪ **CASH** | **+0.28%** | `MACRO_BEAR` | `41%` | `+40.7 bps` | Tendência neutra (+0.28% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,571.26 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `44%` | `+64.0 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.54 | ⚪ **CASH** | **+0.17%** | `MACRO_BEAR` | `44%` | `+69.2 bps` | Tendência neutra (+0.17% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 16:30:54 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,809.75 | ⚪ **CASH** | **+0.28%** | `MACRO_BEAR` | `41%` | `+40.7 bps` | Tendência neutra (+0.28% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,575.96 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `44%` | `+64.0 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.67 | ⚪ **CASH** | **+0.17%** | `MACRO_BEAR` | `44%` | `+69.2 bps` | Tendência neutra (+0.17% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 16:15:50 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,771.30 | ⚪ **CASH** | **+0.28%** | `MACRO_BEAR` | `41%` | `+40.7 bps` | Tendência neutra (+0.28% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,572.30 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `44%` | `+64.0 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.62 | ⚪ **CASH** | **+0.17%** | `MACRO_BEAR` | `44%` | `+69.2 bps` | Tendência neutra (+0.17% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 16:01:04 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,866.20 | ⚪ **CASH** | **+0.28%** | `MACRO_BEAR` | `41%` | `+40.7 bps` | Tendência neutra (+0.28% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,577.03 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `44%` | `+64.0 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.95 | ⚪ **CASH** | **+0.17%** | `MACRO_BEAR` | `44%` | `+69.2 bps` | Tendência neutra (+0.17% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 15:46:02 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,761.01 | ⚪ **CASH** | **+0.26%** | `MACRO_BEAR` | `41%` | `+36.8 bps` | Tendência neutra (+0.26% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,574.26 | ⚪ **CASH** | **+0.42%** | `MACRO_BEAR` | `44%` | `+86.5 bps` | Tendência neutra (+0.42% dentro do buffer ±0.80%) |
| **SOLUSDT** | $59.85 | ⚪ **CASH** | **+0.17%** | `MACRO_BEAR` | `43%` | `+67.1 bps` | Tendência neutra (+0.17% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 15:31:01 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,893.08 | ⚪ **CASH** | **+0.26%** | `MACRO_BEAR` | `41%` | `+36.8 bps` | Tendência neutra (+0.26% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,582.12 | ⚪ **CASH** | **+0.42%** | `MACRO_BEAR` | `44%` | `+86.5 bps` | Tendência neutra (+0.42% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.11 | ⚪ **CASH** | **+0.17%** | `MACRO_BEAR` | `43%` | `+67.1 bps` | Tendência neutra (+0.17% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 15:16:04 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,880.00 | ⚪ **CASH** | **+0.26%** | `MACRO_BEAR` | `41%` | `+36.8 bps` | Tendência neutra (+0.26% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,582.27 | ⚪ **CASH** | **+0.42%** | `MACRO_BEAR` | `44%` | `+86.5 bps` | Tendência neutra (+0.42% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.13 | ⚪ **CASH** | **+0.17%** | `MACRO_BEAR` | `43%` | `+67.1 bps` | Tendência neutra (+0.17% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 15:00:54 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,118.71 | ⚪ **CASH** | **+0.26%** | `MACRO_BEAR` | `41%` | `+36.8 bps` | Tendência neutra (+0.26% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,586.73 | ⚪ **CASH** | **+0.42%** | `MACRO_BEAR` | `44%` | `+86.5 bps` | Tendência neutra (+0.42% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.50 | ⚪ **CASH** | **+0.17%** | `MACRO_BEAR` | `43%` | `+67.1 bps` | Tendência neutra (+0.17% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 14:45:58 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,957.38 | ⚪ **CASH** | **+0.23%** | `MACRO_BEAR` | `41%` | `+40.9 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,585.52 | ⚪ **CASH** | **+0.38%** | `MACRO_BEAR` | `44%` | `+51.6 bps` | Tendência neutra (+0.38% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.55 | ⚪ **CASH** | **+0.13%** | `MACRO_BEAR` | `43%` | `+57.0 bps` | Tendência neutra (+0.13% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 14:30:48 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,078.13 | ⚪ **CASH** | **+0.23%** | `MACRO_BEAR` | `41%` | `+40.9 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,591.22 | ⚪ **CASH** | **+0.38%** | `MACRO_BEAR` | `44%` | `+51.6 bps` | Tendência neutra (+0.38% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.67 | ⚪ **CASH** | **+0.13%** | `MACRO_BEAR` | `43%` | `+57.0 bps` | Tendência neutra (+0.13% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 14:15:59 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,902.50 | ⚪ **CASH** | **+0.23%** | `MACRO_BEAR` | `41%` | `+40.9 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,585.12 | ⚪ **CASH** | **+0.38%** | `MACRO_BEAR` | `44%` | `+51.6 bps` | Tendência neutra (+0.38% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.57 | ⚪ **CASH** | **+0.13%** | `MACRO_BEAR` | `43%` | `+57.0 bps` | Tendência neutra (+0.13% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 14:00:55 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,830.00 | ⚪ **CASH** | **+0.23%** | `MACRO_BEAR` | `41%` | `+40.9 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,581.16 | ⚪ **CASH** | **+0.38%** | `MACRO_BEAR` | `44%` | `+51.6 bps` | Tendência neutra (+0.38% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.48 | ⚪ **CASH** | **+0.13%** | `MACRO_BEAR` | `43%` | `+57.0 bps` | Tendência neutra (+0.13% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 13:45:45 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,716.73 | ⚪ **CASH** | **+0.22%** | `MACRO_BEAR` | `41%` | `+47.2 bps` | Tendência neutra (+0.22% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,577.78 | ⚪ **CASH** | **+0.34%** | `MACRO_BEAR` | `45%` | `+50.1 bps` | Tendência neutra (+0.34% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.35 | ⚪ **CASH** | **+0.10%** | `MACRO_BEAR` | `44%` | `+62.4 bps` | Tendência neutra (+0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 13:30:54 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,601.28 | ⚪ **CASH** | **+0.22%** | `MACRO_BEAR` | `41%` | `+47.2 bps` | Tendência neutra (+0.22% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,574.12 | ⚪ **CASH** | **+0.34%** | `MACRO_BEAR` | `45%` | `+50.1 bps` | Tendência neutra (+0.34% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.21 | ⚪ **CASH** | **+0.10%** | `MACRO_BEAR` | `44%` | `+62.4 bps` | Tendência neutra (+0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 13:15:50 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,625.71 | ⚪ **CASH** | **+0.22%** | `MACRO_BEAR` | `41%` | `+47.2 bps` | Tendência neutra (+0.22% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,576.05 | ⚪ **CASH** | **+0.34%** | `MACRO_BEAR` | `45%` | `+50.1 bps` | Tendência neutra (+0.34% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.31 | ⚪ **CASH** | **+0.10%** | `MACRO_BEAR` | `44%` | `+62.4 bps` | Tendência neutra (+0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 13:01:07 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,644.64 | ⚪ **CASH** | **+0.22%** | `MACRO_BEAR` | `41%` | `+47.2 bps` | Tendência neutra (+0.22% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,576.91 | ⚪ **CASH** | **+0.34%** | `MACRO_BEAR` | `45%` | `+50.1 bps` | Tendência neutra (+0.34% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.28 | ⚪ **CASH** | **+0.10%** | `MACRO_BEAR` | `44%` | `+62.4 bps` | Tendência neutra (+0.10% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 12:45:54 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,713.83 | ⚪ **CASH** | **+0.21%** | `MACRO_BEAR` | `41%` | `+48.9 bps` | Tendência neutra (+0.21% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,579.05 | ⚪ **CASH** | **+0.31%** | `MACRO_BEAR` | `45%` | `+52.0 bps` | Tendência neutra (+0.31% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.36 | ⚪ **CASH** | **+0.07%** | `MACRO_BEAR` | `44%` | `+55.7 bps` | Tendência neutra (+0.07% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 12:31:02 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,636.23 | ⚪ **CASH** | **+0.21%** | `MACRO_BEAR` | `41%` | `+48.9 bps` | Tendência neutra (+0.21% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,575.48 | ⚪ **CASH** | **+0.31%** | `MACRO_BEAR` | `45%` | `+52.0 bps` | Tendência neutra (+0.31% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.26 | ⚪ **CASH** | **+0.07%** | `MACRO_BEAR` | `44%` | `+55.7 bps` | Tendência neutra (+0.07% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 12:15:57 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,697.53 | ⚪ **CASH** | **+0.21%** | `MACRO_BEAR` | `41%` | `+48.9 bps` | Tendência neutra (+0.21% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,574.24 | ⚪ **CASH** | **+0.31%** | `MACRO_BEAR` | `45%` | `+52.0 bps` | Tendência neutra (+0.31% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.34 | ⚪ **CASH** | **+0.07%** | `MACRO_BEAR` | `44%` | `+55.7 bps` | Tendência neutra (+0.07% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 12:01:19 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,632.57 | ⚪ **CASH** | **+0.21%** | `MACRO_BEAR` | `41%` | `+48.9 bps` | Tendência neutra (+0.21% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,578.16 | ⚪ **CASH** | **+0.31%** | `MACRO_BEAR` | `45%` | `+52.0 bps` | Tendência neutra (+0.31% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.32 | ⚪ **CASH** | **+0.07%** | `MACRO_BEAR` | `44%` | `+55.7 bps` | Tendência neutra (+0.07% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 11:46:00 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,869.16 | ⚪ **CASH** | **+0.21%** | `MACRO_BEAR` | `41%` | `+39.7 bps` | Tendência neutra (+0.21% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,584.83 | ⚪ **CASH** | **+0.27%** | `MACRO_BEAR` | `45%` | `+57.1 bps` | Tendência neutra (+0.27% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.59 | ⚪ **CASH** | **+0.04%** | `MACRO_BEAR` | `44%` | `+48.4 bps` | Tendência neutra (+0.04% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 11:30:46 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,929.99 | ⚪ **CASH** | **+0.21%** | `MACRO_BEAR` | `41%` | `+39.7 bps` | Tendência neutra (+0.21% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,586.42 | ⚪ **CASH** | **+0.27%** | `MACRO_BEAR` | `45%` | `+57.1 bps` | Tendência neutra (+0.27% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.60 | ⚪ **CASH** | **+0.04%** | `MACRO_BEAR` | `44%` | `+48.4 bps` | Tendência neutra (+0.04% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 11:15:58 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,766.88 | ⚪ **CASH** | **+0.21%** | `MACRO_BEAR` | `41%` | `+39.7 bps` | Tendência neutra (+0.21% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,579.76 | ⚪ **CASH** | **+0.27%** | `MACRO_BEAR` | `45%` | `+57.1 bps` | Tendência neutra (+0.27% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.36 | ⚪ **CASH** | **+0.04%** | `MACRO_BEAR` | `44%` | `+48.4 bps` | Tendência neutra (+0.04% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 11:01:05 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,897.86 | ⚪ **CASH** | **+0.21%** | `MACRO_BEAR` | `41%` | `+39.7 bps` | Tendência neutra (+0.21% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,583.14 | ⚪ **CASH** | **+0.27%** | `MACRO_BEAR` | `45%` | `+57.1 bps` | Tendência neutra (+0.27% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.56 | ⚪ **CASH** | **+0.04%** | `MACRO_BEAR` | `44%` | `+48.4 bps` | Tendência neutra (+0.04% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 10:45:50 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,756.82 | ⚪ **CASH** | **+0.19%** | `MACRO_BEAR` | `41%` | `+47.8 bps` | Tendência neutra (+0.19% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,576.22 | ⚪ **CASH** | **+0.23%** | `MACRO_BEAR` | `45%` | `+51.0 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.29 | ⚪ **CASH** | **+0.00%** | `MACRO_BEAR` | `44%` | `+42.0 bps` | Tendência neutra (+0.00% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 10:31:03 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,623.08 | ⚪ **CASH** | **+0.19%** | `MACRO_BEAR` | `41%` | `+47.8 bps` | Tendência neutra (+0.19% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,573.75 | ⚪ **CASH** | **+0.23%** | `MACRO_BEAR` | `45%` | `+51.0 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.22 | ⚪ **CASH** | **+0.00%** | `MACRO_BEAR` | `44%` | `+42.0 bps` | Tendência neutra (+0.00% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 10:15:59 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,673.83 | ⚪ **CASH** | **+0.19%** | `MACRO_BEAR` | `41%` | `+47.8 bps` | Tendência neutra (+0.19% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,575.60 | ⚪ **CASH** | **+0.23%** | `MACRO_BEAR` | `45%` | `+51.0 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.31 | ⚪ **CASH** | **+0.00%** | `MACRO_BEAR` | `44%` | `+42.0 bps` | Tendência neutra (+0.00% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 10:00:53 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,664.62 | ⚪ **CASH** | **+0.19%** | `MACRO_BEAR` | `41%` | `+47.8 bps` | Tendência neutra (+0.19% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,573.29 | ⚪ **CASH** | **+0.23%** | `MACRO_BEAR` | `45%` | `+51.0 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.22 | ⚪ **CASH** | **+0.00%** | `MACRO_BEAR` | `44%` | `+42.0 bps` | Tendência neutra (+0.00% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-30 09:45:51 UTC` | Patrimônio: **$976.53 USDT** (Caixa: `$976.53`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,683.54 | ⚪ **CASH** | **+0.18%** | `MACRO_BEAR` | `41%` | `+46.5 bps` | Tendência neutra (+0.18% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,575.71 | ⚪ **CASH** | **+0.20%** | `MACRO_BEAR` | `45%` | `+58.1 bps` | Tendência neutra (+0.20% dentro do buffer ±0.80%) |
| **SOLUSDT** | $60.42 | ⚪ **CASH** | **-0.03%** | `MACRO_BEAR` | `43%` | `+57.1 bps` | Tendência neutra (-0.03% dentro do buffer ±0.80%) |
