# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-21 00:15:53 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-21 00:15:53 UTC` | Patrimônio: **$987.12 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,268.03 | ⚪ **CASH** | **+0.43%** | `MACRO_BEAR` | `65%` | `+48.9 bps` | Tendência neutra (+0.43% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,534.32 | 🟡 **HOLD LONG** | **+3.20%** | `MACRO_BEAR` | `77%` | `+5.6 bps` | Posição LONG ativa há 50.2h (PnL: +0.21% · Stop ATR: $1,492.36 · MACRO_BEAR) |
| **SOLUSDT** | $59.23 | 🟡 **HOLD LONG** | **+2.05%** | `MACRO_BEAR` | `70%` | `+43.6 bps` | Posição LONG ativa há 37.2h (PnL: -1.35% · Stop ATR: $57.92 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-21 00:01:01 UTC` | Patrimônio: **$987.77 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,443.90 | ⚪ **CASH** | **+0.44%** | `MACRO_BEAR` | `65%` | `+48.9 bps` | Tendência neutra (+0.44% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,541.47 | 🟡 **HOLD LONG** | **+3.21%** | `MACRO_BEAR` | `77%` | `+5.6 bps` | Posição LONG ativa há 50.0h (PnL: +0.68% · Stop ATR: $1,492.95 · MACRO_BEAR) |
| **SOLUSDT** | $59.47 | 🟡 **HOLD LONG** | **+2.07%** | `MACRO_BEAR` | `70%` | `+43.6 bps` | Posição LONG ativa há 37.0h (PnL: -0.95% · Stop ATR: $57.95 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 23:45:47 UTC` | Patrimônio: **$987.60 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,377.98 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `64%` | `+53.5 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,540.24 | 🟡 **HOLD LONG** | **+3.24%** | `MACRO_BEAR` | `77%` | `+4.4 bps` | Posição LONG ativa há 49.7h (PnL: +0.60% · Stop ATR: $1,491.55 · MACRO_BEAR) |
| **SOLUSDT** | $59.39 | 🟡 **HOLD LONG** | **+2.08%** | `MACRO_BEAR` | `70%` | `+54.6 bps` | Posição LONG ativa há 36.7h (PnL: -1.08% · Stop ATR: $57.90 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 23:30:41 UTC` | Patrimônio: **$987.38 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,364.12 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `64%` | `+53.5 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,537.61 | 🟡 **HOLD LONG** | **+3.24%** | `MACRO_BEAR` | `77%` | `+4.4 bps` | Posição LONG ativa há 49.5h (PnL: +0.43% · Stop ATR: $1,491.56 · MACRO_BEAR) |
| **SOLUSDT** | $59.31 | 🟡 **HOLD LONG** | **+2.08%** | `MACRO_BEAR` | `69%` | `+54.6 bps` | Posição LONG ativa há 36.5h (PnL: -1.22% · Stop ATR: $57.90 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 23:15:50 UTC` | Patrimônio: **$987.09 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,206.80 | ⚪ **CASH** | **+0.44%** | `MACRO_BEAR` | `64%` | `+53.5 bps` | Tendência neutra (+0.44% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,534.81 | 🟡 **HOLD LONG** | **+3.23%** | `MACRO_BEAR` | `77%` | `+4.4 bps` | Posição LONG ativa há 49.2h (PnL: +0.24% · Stop ATR: $1,491.56 · MACRO_BEAR) |
| **SOLUSDT** | $59.19 | 🟡 **HOLD LONG** | **+2.07%** | `MACRO_BEAR` | `69%` | `+54.6 bps` | Posição LONG ativa há 36.2h (PnL: -1.42% · Stop ATR: $57.90 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 23:01:06 UTC` | Patrimônio: **$986.32 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,054.73 | ⚪ **CASH** | **+0.43%** | `MACRO_BEAR` | `64%` | `+53.5 bps` | Tendência neutra (+0.43% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,528.95 | 🟡 **HOLD LONG** | **+3.22%** | `MACRO_BEAR` | `76%` | `+4.4 bps` | Posição LONG ativa há 49.0h (PnL: -0.14% · Stop ATR: $1,492.39 · MACRO_BEAR) |
| **SOLUSDT** | $58.82 | 🟡 **HOLD LONG** | **+2.05%** | `MACRO_BEAR` | `69%` | `+54.6 bps` | Posição LONG ativa há 36.0h (PnL: -2.03% · Stop ATR: $57.95 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 22:45:55 UTC` | Patrimônio: **$986.35 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,144.77 | ⚪ **CASH** | **+0.47%** | `MACRO_BEAR` | `64%` | `+49.8 bps` | Tendência neutra (+0.47% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,527.76 | 🟡 **HOLD LONG** | **+3.28%** | `MACRO_BEAR` | `76%` | `+4.5 bps` | Posição LONG ativa há 48.7h (PnL: -0.22% · Stop ATR: $1,489.39 · MACRO_BEAR) |
| **SOLUSDT** | $58.88 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `69%` | `+36.7 bps` | Posição LONG ativa há 35.7h (PnL: -1.93% · Stop ATR: $57.84 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 22:30:58 UTC` | Patrimônio: **$986.87 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,229.92 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `64%` | `+49.8 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,530.99 | 🟡 **HOLD LONG** | **+3.28%** | `MACRO_BEAR` | `76%` | `+4.5 bps` | Posição LONG ativa há 48.5h (PnL: -0.01% · Stop ATR: $1,490.27 · MACRO_BEAR) |
| **SOLUSDT** | $59.16 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `69%` | `+36.7 bps` | Posição LONG ativa há 35.5h (PnL: -1.47% · Stop ATR: $57.88 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 22:15:59 UTC` | Patrimônio: **$987.81 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,410.40 | ⚪ **CASH** | **+0.49%** | `MACRO_BEAR` | `64%` | `+49.8 bps` | Tendência neutra (+0.49% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,539.53 | 🟡 **HOLD LONG** | **+3.30%** | `MACRO_BEAR` | `76%` | `+4.5 bps` | Posição LONG ativa há 48.3h (PnL: +0.55% · Stop ATR: $1,490.94 · MACRO_BEAR) |
| **SOLUSDT** | $59.57 | 🟡 **HOLD LONG** | **+2.15%** | `MACRO_BEAR` | `68%` | `+36.7 bps` | Posição LONG ativa há 35.3h (PnL: -0.78% · Stop ATR: $57.91 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 22:01:06 UTC` | Patrimônio: **$987.77 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,451.26 | ⚪ **CASH** | **+0.49%** | `MACRO_BEAR` | `64%` | `+49.8 bps` | Tendência neutra (+0.49% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,538.70 | 🟡 **HOLD LONG** | **+3.30%** | `MACRO_BEAR` | `76%` | `+4.5 bps` | Posição LONG ativa há 48.0h (PnL: +0.50% · Stop ATR: $1,491.14 · MACRO_BEAR) |
| **SOLUSDT** | $59.57 | 🟡 **HOLD LONG** | **+2.15%** | `MACRO_BEAR` | `68%` | `+36.7 bps` | Posição LONG ativa há 35.0h (PnL: -0.78% · Stop ATR: $57.92 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 21:45:53 UTC` | Patrimônio: **$987.49 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,305.90 | ⚪ **CASH** | **+0.49%** | `MACRO_BEAR` | `64%` | `+48.7 bps` | Tendência neutra (+0.49% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,536.18 | 🟡 **HOLD LONG** | **+3.34%** | `MACRO_BEAR` | `76%` | `-0.2 bps` | Posição LONG ativa há 47.7h (PnL: +0.33% · Stop ATR: $1,489.69 · MACRO_BEAR) |
| **SOLUSDT** | $59.45 | 🟡 **HOLD LONG** | **+2.17%** | `MACRO_BEAR` | `68%` | `+57.5 bps` | Posição LONG ativa há 34.7h (PnL: -0.98% · Stop ATR: $57.86 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 21:30:58 UTC` | Patrimônio: **$988.83 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,645.54 | ⚪ **CASH** | **+0.51%** | `MACRO_BEAR` | `64%` | `+48.7 bps` | Tendência neutra (+0.51% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,548.17 | 🟡 **HOLD LONG** | **+3.36%** | `MACRO_BEAR` | `76%` | `-0.2 bps` | Posição LONG ativa há 47.5h (PnL: +1.12% · Stop ATR: $1,490.98 · MACRO_BEAR) |
| **SOLUSDT** | $60.04 | 🟡 **HOLD LONG** | **+2.20%** | `MACRO_BEAR` | `68%` | `+57.5 bps` | Posição LONG ativa há 34.5h (PnL: +0.00% · Stop ATR: $57.92 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 21:15:48 UTC` | Patrimônio: **$988.88 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,667.28 | ⚪ **CASH** | **+0.52%** | `MACRO_BEAR` | `64%` | `+48.7 bps` | Tendência neutra (+0.52% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,547.50 | 🟡 **HOLD LONG** | **+3.36%** | `MACRO_BEAR` | `76%` | `-0.2 bps` | Posição LONG ativa há 47.2h (PnL: +1.07% · Stop ATR: $1,491.01 · MACRO_BEAR) |
| **SOLUSDT** | $60.10 | 🟡 **HOLD LONG** | **+2.20%** | `MACRO_BEAR` | `68%` | `+57.5 bps` | Posição LONG ativa há 34.2h (PnL: +0.10% · Stop ATR: $57.92 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 21:00:52 UTC` | Patrimônio: **$988.61 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,587.55 | ⚪ **CASH** | **+0.51%** | `MACRO_BEAR` | `64%` | `+48.7 bps` | Tendência neutra (+0.51% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,545.61 | 🟡 **HOLD LONG** | **+3.35%** | `MACRO_BEAR` | `76%` | `-0.2 bps` | Posição LONG ativa há 47.0h (PnL: +0.95% · Stop ATR: $1,491.33 · MACRO_BEAR) |
| **SOLUSDT** | $59.96 | 🟡 **HOLD LONG** | **+2.20%** | `MACRO_BEAR` | `68%` | `+57.5 bps` | Posição LONG ativa há 34.0h (PnL: -0.13% · Stop ATR: $57.93 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 20:45:55 UTC` | Patrimônio: **$989.34 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,758.12 | ⚪ **CASH** | **+0.52%** | `MACRO_BEAR` | `64%` | `+39.3 bps` | Tendência neutra (+0.52% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,549.93 | 🟡 **HOLD LONG** | **+3.39%** | `MACRO_BEAR` | `76%` | `-4.5 bps` | Posição LONG ativa há 46.7h (PnL: +1.23% · Stop ATR: $1,491.16 · MACRO_BEAR) |
| **SOLUSDT** | $60.36 | 🟡 **HOLD LONG** | **+2.22%** | `MACRO_BEAR` | `68%` | `+46.9 bps` | Posição LONG ativa há 33.8h (PnL: +0.53% · Stop ATR: $57.93 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 20:30:54 UTC` | Patrimônio: **$989.43 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,796.70 | ⚪ **CASH** | **+0.53%** | `MACRO_BEAR` | `64%` | `+39.3 bps` | Tendência neutra (+0.53% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,551.68 | 🟡 **HOLD LONG** | **+3.39%** | `MACRO_BEAR` | `76%` | `-4.5 bps` | Posição LONG ativa há 46.5h (PnL: +1.35% · Stop ATR: $1,491.40 · MACRO_BEAR) |
| **SOLUSDT** | $60.37 | 🟡 **HOLD LONG** | **+2.22%** | `MACRO_BEAR` | `68%` | `+46.9 bps` | Posição LONG ativa há 33.5h (PnL: +0.55% · Stop ATR: $57.93 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 20:15:55 UTC` | Patrimônio: **$989.86 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,914.03 | ⚪ **CASH** | **+0.53%** | `MACRO_BEAR` | `64%` | `+39.3 bps` | Tendência neutra (+0.53% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,555.57 | 🟡 **HOLD LONG** | **+3.40%** | `MACRO_BEAR` | `76%` | `-4.5 bps` | Posição LONG ativa há 46.2h (PnL: +1.60% · Stop ATR: $1,491.66 · MACRO_BEAR) |
| **SOLUSDT** | $60.56 | 🟡 **HOLD LONG** | **+2.23%** | `MACRO_BEAR` | `68%` | `+46.9 bps` | Posição LONG ativa há 33.3h (PnL: +0.87% · Stop ATR: $57.93 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 20:14:56 UTC` | Patrimônio: **$989.76 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,888.30 | ⚪ **CASH** | **+0.53%** | `MACRO_BEAR` | `64%` | `+39.3 bps` | Tendência neutra (+0.53% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,555.00 | 🟡 **HOLD LONG** | **+3.40%** | `MACRO_BEAR` | `76%` | `-4.5 bps` | Posição LONG ativa há 46.2h (PnL: +1.56% · Stop ATR: $1,491.66 · MACRO_BEAR) |
| **SOLUSDT** | $60.50 | 🟡 **HOLD LONG** | **+2.22%** | `MACRO_BEAR` | `68%` | `+46.9 bps` | Posição LONG ativa há 33.2h (PnL: +0.77% · Stop ATR: $57.93 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 19:30:58 UTC` | Patrimônio: **$989.45 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,879.19 | ⚪ **CASH** | **+0.51%** | `MACRO_BEAR` | `64%` | `+34.6 bps` | Tendência neutra (+0.51% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,552.61 | 🟡 **HOLD LONG** | **+3.40%** | `MACRO_BEAR` | `76%` | `-5.8 bps` | Posição LONG ativa há 45.5h (PnL: +1.41% · Stop ATR: $1,491.41 · MACRO_BEAR) |
| **SOLUSDT** | $60.35 | 🟡 **HOLD LONG** | **+2.20%** | `MACRO_BEAR` | `68%` | `+48.1 bps` | Posição LONG ativa há 32.5h (PnL: +0.52% · Stop ATR: $57.92 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 19:15:40 UTC` | Patrimônio: **$989.40 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,872.39 | ⚪ **CASH** | **+0.51%** | `MACRO_BEAR` | `64%` | `+34.6 bps` | Tendência neutra (+0.51% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,552.20 | 🟡 **HOLD LONG** | **+3.40%** | `MACRO_BEAR` | `76%` | `-5.8 bps` | Posição LONG ativa há 45.2h (PnL: +1.38% · Stop ATR: $1,491.62 · MACRO_BEAR) |
| **SOLUSDT** | $60.33 | 🟡 **HOLD LONG** | **+2.20%** | `MACRO_BEAR` | `68%` | `+48.1 bps` | Posição LONG ativa há 32.2h (PnL: +0.48% · Stop ATR: $57.92 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 19:01:00 UTC` | Patrimônio: **$989.57 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,869.29 | ⚪ **CASH** | **+0.51%** | `MACRO_BEAR` | `64%` | `+34.6 bps` | Tendência neutra (+0.51% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,552.06 | 🟡 **HOLD LONG** | **+3.40%** | `MACRO_BEAR` | `76%` | `-5.8 bps` | Posição LONG ativa há 45.0h (PnL: +1.37% · Stop ATR: $1,491.77 · MACRO_BEAR) |
| **SOLUSDT** | $60.46 | 🟡 **HOLD LONG** | **+2.20%** | `MACRO_BEAR` | `68%` | `+48.1 bps` | Posição LONG ativa há 32.0h (PnL: +0.70% · Stop ATR: $57.93 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 18:56:42 UTC` | Patrimônio: **$989.59 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,891.38 | ⚪ **CASH** | **+0.50%** | `MACRO_BEAR` | `64%` | `+31.8 bps` | Tendência neutra (+0.50% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,552.99 | 🟡 **HOLD LONG** | **+3.41%** | `MACRO_BEAR` | `76%` | `-1.3 bps` | Posição LONG ativa há 44.9h (PnL: +1.43% · Stop ATR: $1,491.10 · MACRO_BEAR) |
| **SOLUSDT** | $60.44 | 🟡 **HOLD LONG** | **+2.18%** | `MACRO_BEAR` | `68%` | `+46.3 bps` | Posição LONG ativa há 31.9h (PnL: +0.67% · Stop ATR: $57.90 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 18:15:48 UTC` | Patrimônio: **$988.65 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,759.02 | ⚪ **CASH** | **+0.49%** | `MACRO_BEAR` | `64%` | `+31.8 bps` | Tendência neutra (+0.49% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,545.12 | 🟡 **HOLD LONG** | **+3.39%** | `MACRO_BEAR` | `76%` | `-1.3 bps` | Posição LONG ativa há 44.2h (PnL: +0.92% · Stop ATR: $1,491.87 · MACRO_BEAR) |
| **SOLUSDT** | $60.01 | 🟡 **HOLD LONG** | **+2.16%** | `MACRO_BEAR` | `68%` | `+46.3 bps` | Posição LONG ativa há 31.2h (PnL: -0.05% · Stop ATR: $57.93 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 18:01:02 UTC` | Patrimônio: **$988.84 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,713.00 | ⚪ **CASH** | **+0.49%** | `MACRO_BEAR` | `64%` | `+31.8 bps` | Tendência neutra (+0.49% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,547.70 | 🟡 **HOLD LONG** | **+3.40%** | `MACRO_BEAR` | `76%` | `-1.3 bps` | Posição LONG ativa há 44.0h (PnL: +1.09% · Stop ATR: $1,492.18 · MACRO_BEAR) |
| **SOLUSDT** | $60.06 | 🟡 **HOLD LONG** | **+2.16%** | `MACRO_BEAR` | `68%` | `+46.3 bps` | Posição LONG ativa há 31.0h (PnL: +0.03% · Stop ATR: $57.94 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 17:45:58 UTC` | Patrimônio: **$989.46 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,800.01 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `64%` | `+46.8 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,550.25 | 🟡 **HOLD LONG** | **+3.42%** | `MACRO_BEAR` | `76%` | `+0.4 bps` | Posição LONG ativa há 43.8h (PnL: +1.25% · Stop ATR: $1,491.35 · MACRO_BEAR) |
| **SOLUSDT** | $60.44 | 🟡 **HOLD LONG** | **+2.16%** | `MACRO_BEAR` | `68%` | `+42.0 bps` | Posição LONG ativa há 30.8h (PnL: +0.67% · Stop ATR: $57.90 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 17:30:54 UTC` | Patrimônio: **$989.35 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,809.85 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `64%` | `+46.8 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,550.09 | 🟡 **HOLD LONG** | **+3.42%** | `MACRO_BEAR` | `76%` | `+0.4 bps` | Posição LONG ativa há 43.5h (PnL: +1.24% · Stop ATR: $1,491.35 · MACRO_BEAR) |
| **SOLUSDT** | $60.36 | 🟡 **HOLD LONG** | **+2.16%** | `MACRO_BEAR` | `68%` | `+42.0 bps` | Posição LONG ativa há 30.5h (PnL: +0.53% · Stop ATR: $57.90 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 17:15:42 UTC` | Patrimônio: **$989.24 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,860.99 | ⚪ **CASH** | **+0.49%** | `MACRO_BEAR` | `64%` | `+46.8 bps` | Tendência neutra (+0.49% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,549.17 | 🟡 **HOLD LONG** | **+3.42%** | `MACRO_BEAR` | `76%` | `+0.4 bps` | Posição LONG ativa há 43.2h (PnL: +1.18% · Stop ATR: $1,491.55 · MACRO_BEAR) |
| **SOLUSDT** | $60.31 | 🟡 **HOLD LONG** | **+2.16%** | `MACRO_BEAR` | `68%` | `+42.0 bps` | Posição LONG ativa há 30.2h (PnL: +0.45% · Stop ATR: $57.91 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 17:00:59 UTC` | Patrimônio: **$988.89 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,797.43 | ⚪ **CASH** | **+0.48%** | `MACRO_BEAR` | `64%` | `+46.8 bps` | Tendência neutra (+0.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,545.13 | 🟡 **HOLD LONG** | **+3.41%** | `MACRO_BEAR` | `76%` | `+0.4 bps` | Posição LONG ativa há 43.0h (PnL: +0.92% · Stop ATR: $1,491.80 · MACRO_BEAR) |
| **SOLUSDT** | $60.19 | 🟡 **HOLD LONG** | **+2.15%** | `MACRO_BEAR` | `68%` | `+42.0 bps` | Posição LONG ativa há 30.0h (PnL: +0.25% · Stop ATR: $57.92 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 16:45:56 UTC` | Patrimônio: **$988.50 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,593.92 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `64%` | `+50.4 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,541.89 | 🟡 **HOLD LONG** | **+3.43%** | `MACRO_BEAR` | `76%` | `+2.1 bps` | Posição LONG ativa há 42.7h (PnL: +0.71% · Stop ATR: $1,490.40 · MACRO_BEAR) |
| **SOLUSDT** | $60.01 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `68%` | `+47.5 bps` | Posição LONG ativa há 29.8h (PnL: -0.05% · Stop ATR: $57.85 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 16:30:54 UTC` | Patrimônio: **$988.13 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,485.44 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `64%` | `+50.4 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,537.62 | 🟡 **HOLD LONG** | **+3.42%** | `MACRO_BEAR` | `76%` | `+2.1 bps` | Posição LONG ativa há 42.5h (PnL: +0.43% · Stop ATR: $1,490.40 · MACRO_BEAR) |
| **SOLUSDT** | $59.88 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `68%` | `+47.5 bps` | Posição LONG ativa há 29.5h (PnL: -0.27% · Stop ATR: $57.86 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 16:15:47 UTC` | Patrimônio: **$988.17 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,514.91 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `64%` | `+50.4 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,537.86 | 🟡 **HOLD LONG** | **+3.42%** | `MACRO_BEAR` | `76%` | `+2.1 bps` | Posição LONG ativa há 42.2h (PnL: +0.44% · Stop ATR: $1,490.61 · MACRO_BEAR) |
| **SOLUSDT** | $59.90 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `68%` | `+47.5 bps` | Posição LONG ativa há 29.2h (PnL: -0.23% · Stop ATR: $57.86 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 16:01:01 UTC` | Patrimônio: **$987.97 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,353.14 | ⚪ **CASH** | **+0.44%** | `MACRO_BEAR` | `64%` | `+50.4 bps` | Tendência neutra (+0.44% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,532.28 | 🟡 **HOLD LONG** | **+3.41%** | `MACRO_BEAR` | `76%` | `+2.1 bps` | Posição LONG ativa há 42.0h (PnL: +0.08% · Stop ATR: $1,491.04 · MACRO_BEAR) |
| **SOLUSDT** | $59.95 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `68%` | `+47.5 bps` | Posição LONG ativa há 29.0h (PnL: -0.15% · Stop ATR: $57.87 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 15:45:48 UTC` | Patrimônio: **$987.75 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,360.04 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `64%` | `+44.4 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,531.23 | 🟡 **HOLD LONG** | **+3.45%** | `MACRO_BEAR` | `76%` | `+3.5 bps` | Posição LONG ativa há 41.7h (PnL: +0.01% · Stop ATR: $1,489.70 · MACRO_BEAR) |
| **SOLUSDT** | $59.82 | 🟡 **HOLD LONG** | **+2.11%** | `MACRO_BEAR` | `68%` | `+34.2 bps` | Posição LONG ativa há 28.7h (PnL: -0.37% · Stop ATR: $57.82 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 15:30:58 UTC` | Patrimônio: **$988.04 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,373.53 | ⚪ **CASH** | **+0.46%** | `MACRO_BEAR` | `64%` | `+44.4 bps` | Tendência neutra (+0.46% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,532.03 | 🟡 **HOLD LONG** | **+3.45%** | `MACRO_BEAR` | `76%` | `+3.5 bps` | Posição LONG ativa há 41.5h (PnL: +0.06% · Stop ATR: $1,489.82 · MACRO_BEAR) |
| **SOLUSDT** | $60.01 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `68%` | `+34.2 bps` | Posição LONG ativa há 28.5h (PnL: -0.05% · Stop ATR: $57.83 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 15:15:42 UTC` | Patrimônio: **$988.01 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,282.14 | ⚪ **CASH** | **+0.45%** | `MACRO_BEAR` | `64%` | `+44.4 bps` | Tendência neutra (+0.45% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,528.26 | 🟡 **HOLD LONG** | **+3.45%** | `MACRO_BEAR` | `76%` | `+3.5 bps` | Posição LONG ativa há 41.2h (PnL: -0.18% · Stop ATR: $1,490.10 · MACRO_BEAR) |
| **SOLUSDT** | $60.12 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `68%` | `+34.2 bps` | Posição LONG ativa há 28.2h (PnL: +0.13% · Stop ATR: $57.83 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-20 15:00:49 UTC` | Patrimônio: **$987.70 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,183.06 | ⚪ **CASH** | **+0.44%** | `MACRO_BEAR` | `64%` | `+44.4 bps` | Tendência neutra (+0.44% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,525.16 | 🟡 **HOLD LONG** | **+3.44%** | `MACRO_BEAR` | `76%` | `+3.5 bps` | Posição LONG ativa há 41.0h (PnL: -0.39% · Stop ATR: $1,490.55 · MACRO_BEAR) |
| **SOLUSDT** | $59.99 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `68%` | `+34.2 bps` | Posição LONG ativa há 28.0h (PnL: -0.08% · Stop ATR: $57.85 · MACRO_BEAR) |
