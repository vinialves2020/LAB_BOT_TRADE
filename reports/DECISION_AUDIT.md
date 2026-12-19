# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-19 06:45:48 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-19 06:45:48 UTC` | Patrimônio: **$989.75 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,047.99 | ⚪ **CASH** | **-0.80%** | `MACRO_BEAR` | `63%` | `-9.2 bps` | Tendência neutra (-0.80% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,566.47 | 🟡 **HOLD LONG** | **+2.19%** | `MACRO_BEAR` | `74%` | `-38.2 bps` | Posição LONG ativa há 8.7h (PnL: +2.31% · Stop ATR: $1,468.83 · MACRO_BEAR) |
| **SOLUSDT** | $60.21 | ⚪ **CASH** | **+0.23%** | `MACRO_BEAR` | `64%` | `+77.0 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 06:30:50 UTC` | Patrimônio: **$989.68 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,975.28 | ⚪ **CASH** | **-0.80%** | `MACRO_BEAR` | `63%` | `-9.2 bps` | Tendência neutra (-0.80% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,564.88 | 🟡 **HOLD LONG** | **+2.18%** | `MACRO_BEAR` | `74%` | `-38.2 bps` | Posição LONG ativa há 8.5h (PnL: +2.21% · Stop ATR: $1,468.83 · MACRO_BEAR) |
| **SOLUSDT** | $60.18 | ⚪ **CASH** | **+0.23%** | `MACRO_BEAR` | `64%` | `+77.0 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 06:15:49 UTC` | Patrimônio: **$989.63 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,980.06 | ⚪ **CASH** | **-0.80%** | `MACRO_BEAR` | `63%` | `-9.2 bps` | Tendência neutra (-0.80% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,563.91 | 🟡 **HOLD LONG** | **+2.18%** | `MACRO_BEAR` | `74%` | `-38.2 bps` | Posição LONG ativa há 8.2h (PnL: +2.14% · Stop ATR: $1,468.86 · MACRO_BEAR) |
| **SOLUSDT** | $60.16 | ⚪ **CASH** | **+0.23%** | `MACRO_BEAR` | `64%` | `+77.0 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 06:00:55 UTC` | Patrimônio: **$989.75 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,066.48 | ⚪ **CASH** | **-0.79%** | `MACRO_BEAR` | `63%` | `-9.2 bps` | Tendência neutra (-0.79% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,566.35 | 🟡 **HOLD LONG** | **+2.19%** | `MACRO_BEAR` | `74%` | `-38.2 bps` | Posição LONG ativa há 8.0h (PnL: +2.30% · Stop ATR: $1,469.31 · MACRO_BEAR) |
| **SOLUSDT** | $60.15 | ⚪ **CASH** | **+0.23%** | `MACRO_BEAR` | `64%` | `+77.0 bps` | Tendência neutra (+0.23% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 05:45:50 UTC` | Patrimônio: **$990.12 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,185.90 | ⚪ **CASH** | **-0.89%** | `MACRO_BEAR` | `63%` | `-6.5 bps` | Tendência neutra (-0.89% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,574.47 | 🟡 **HOLD LONG** | **+2.05%** | `MACRO_BEAR` | `74%` | `-35.8 bps` | Posição LONG ativa há 7.7h (PnL: +2.83% · Stop ATR: $1,468.13 · MACRO_BEAR) |
| **SOLUSDT** | $60.34 | ⚪ **CASH** | **+0.09%** | `MACRO_BEAR` | `65%` | `+50.5 bps` | Tendência neutra (+0.09% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 05:30:56 UTC` | Patrimônio: **$989.33 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,998.75 | ⚪ **CASH** | **-0.90%** | `MACRO_BEAR` | `63%` | `-6.5 bps` | Tendência neutra (-0.90% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,557.44 | 🟡 **HOLD LONG** | **+2.01%** | `MACRO_BEAR` | `74%` | `-35.8 bps` | Posição LONG ativa há 7.5h (PnL: +1.72% · Stop ATR: $1,463.43 · MACRO_BEAR) |
| **SOLUSDT** | $60.07 | ⚪ **CASH** | **+0.07%** | `MACRO_BEAR` | `64%` | `+50.5 bps` | Tendência neutra (+0.07% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 05:15:54 UTC` | Patrimônio: **$989.23 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,931.49 | ⚪ **CASH** | **-0.91%** | `MACRO_BEAR` | `62%` | `-6.5 bps` | Tendência neutra (-0.91% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,555.35 | 🟡 **HOLD LONG** | **+2.01%** | `MACRO_BEAR` | `74%` | `-35.8 bps` | Posição LONG ativa há 7.2h (PnL: +1.59% · Stop ATR: $1,463.43 · MACRO_BEAR) |
| **SOLUSDT** | $59.79 | ⚪ **CASH** | **+0.06%** | `MACRO_BEAR` | `64%` | `+50.5 bps` | Tendência neutra (+0.06% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 05:00:57 UTC` | Patrimônio: **$989.25 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,867.81 | ⚪ **CASH** | **-0.91%** | `MACRO_BEAR` | `62%` | `-6.5 bps` | Tendência neutra (-0.91% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,555.79 | 🟡 **HOLD LONG** | **+2.01%** | `MACRO_BEAR` | `74%` | `-35.8 bps` | Posição LONG ativa há 7.0h (PnL: +1.61% · Stop ATR: $1,464.13 · MACRO_BEAR) |
| **SOLUSDT** | $59.69 | ⚪ **CASH** | **+0.05%** | `MACRO_BEAR` | `64%` | `+50.5 bps` | Tendência neutra (+0.05% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 04:45:53 UTC` | Patrimônio: **$989.31 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,936.97 | ⚪ **CASH** | **-1.01%** | `MACRO_BEAR` | `63%` | `-9.7 bps` | Tendência neutra (-1.01% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,556.94 | 🟡 **HOLD LONG** | **+1.87%** | `MACRO_BEAR` | `74%` | `-26.9 bps` | Posição LONG ativa há 6.7h (PnL: +1.69% · Stop ATR: $1,463.48 · MACRO_BEAR) |
| **SOLUSDT** | $59.70 | ⚪ **CASH** | **-0.09%** | `MACRO_BEAR` | `64%` | `+59.3 bps` | Tendência neutra (-0.09% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 04:30:44 UTC` | Patrimônio: **$989.34 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,003.75 | ⚪ **CASH** | **-1.01%** | `MACRO_BEAR` | `63%` | `-9.7 bps` | Tendência neutra (-1.01% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,557.68 | 🟡 **HOLD LONG** | **+1.87%** | `MACRO_BEAR` | `74%` | `-26.9 bps` | Posição LONG ativa há 6.5h (PnL: +1.74% · Stop ATR: $1,463.52 · MACRO_BEAR) |
| **SOLUSDT** | $59.86 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `64%` | `+59.3 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 04:15:38 UTC` | Patrimônio: **$989.40 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,019.96 | ⚪ **CASH** | **-1.00%** | `MACRO_BEAR` | `63%` | `-9.7 bps` | Tendência neutra (-1.00% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,558.92 | 🟡 **HOLD LONG** | **+1.87%** | `MACRO_BEAR` | `74%` | `-26.9 bps` | Posição LONG ativa há 6.2h (PnL: +1.82% · Stop ATR: $1,463.75 · MACRO_BEAR) |
| **SOLUSDT** | $59.78 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `64%` | `+59.3 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 04:00:59 UTC` | Patrimônio: **$989.43 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,979.28 | ⚪ **CASH** | **-1.01%** | `MACRO_BEAR` | `63%` | `-9.7 bps` | Tendência neutra (-1.01% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,559.51 | 🟡 **HOLD LONG** | **+1.87%** | `MACRO_BEAR` | `74%` | `-26.9 bps` | Posição LONG ativa há 6.0h (PnL: +1.86% · Stop ATR: $1,464.01 · MACRO_BEAR) |
| **SOLUSDT** | $59.92 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `64%` | `+59.3 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 03:46:03 UTC` | Patrimônio: **$989.46 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,835.73 | ⚪ **CASH** | **-1.13%** | `MACRO_BEAR` | `62%` | `-8.8 bps` | Tendência neutra (-1.13% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,560.22 | 🟡 **HOLD LONG** | **+1.72%** | `MACRO_BEAR` | `74%` | `-19.8 bps` | Posição LONG ativa há 5.8h (PnL: +1.90% · Stop ATR: $1,463.42 · MACRO_BEAR) |
| **SOLUSDT** | $59.49 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `64%` | `+104.5 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 03:30:57 UTC` | Patrimônio: **$989.34 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,918.83 | ⚪ **CASH** | **-1.12%** | `MACRO_BEAR` | `63%` | `-8.8 bps` | Tendência neutra (-1.12% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,557.69 | 🟡 **HOLD LONG** | **+1.71%** | `MACRO_BEAR` | `74%` | `-19.8 bps` | Posição LONG ativa há 5.5h (PnL: +1.74% · Stop ATR: $1,463.68 · MACRO_BEAR) |
| **SOLUSDT** | $59.50 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `64%` | `+104.5 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 03:15:53 UTC` | Patrimônio: **$989.30 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,802.95 | ⚪ **CASH** | **-1.13%** | `MACRO_BEAR` | `62%` | `-8.8 bps` | Tendência neutra (-1.13% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,556.87 | 🟡 **HOLD LONG** | **+1.71%** | `MACRO_BEAR` | `74%` | `-19.8 bps` | Posição LONG ativa há 5.2h (PnL: +1.69% · Stop ATR: $1,463.68 · MACRO_BEAR) |
| **SOLUSDT** | $59.42 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `64%` | `+104.5 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 03:00:55 UTC` | Patrimônio: **$989.35 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,745.04 | ⚪ **CASH** | **-1.13%** | `MACRO_BEAR` | `62%` | `-8.8 bps` | Tendência neutra (-1.13% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,557.85 | 🟡 **HOLD LONG** | **+1.71%** | `MACRO_BEAR` | `74%` | `-19.8 bps` | Posição LONG ativa há 5.0h (PnL: +1.75% · Stop ATR: $1,463.95 · MACRO_BEAR) |
| **SOLUSDT** | $59.29 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `64%` | `+104.5 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 02:45:50 UTC` | Patrimônio: **$989.80 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,940.59 | ⚪ **CASH** | **-1.22%** | `MACRO_BEAR` | `62%` | `-2.4 bps` | Tendência neutra (-1.22% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,567.55 | 🟡 **HOLD LONG** | **+1.57%** | `MACRO_BEAR` | `74%` | `+29.5 bps` | Posição LONG ativa há 4.7h (PnL: +2.38% · Stop ATR: $1,464.28 · MACRO_BEAR) |
| **SOLUSDT** | $59.46 | ⚪ **CASH** | **-0.39%** | `MACRO_BEAR` | `64%` | `+93.8 bps` | Tendência neutra (-0.39% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 02:30:56 UTC` | Patrimônio: **$989.66 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,943.21 | ⚪ **CASH** | **-1.22%** | `MACRO_BEAR` | `62%` | `-2.4 bps` | Tendência neutra (-1.22% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,564.44 | 🟡 **HOLD LONG** | **+1.57%** | `MACRO_BEAR` | `74%` | `+29.5 bps` | Posição LONG ativa há 4.5h (PnL: +2.18% · Stop ATR: $1,464.28 · MACRO_BEAR) |
| **SOLUSDT** | $59.47 | ⚪ **CASH** | **-0.39%** | `MACRO_BEAR` | `64%` | `+93.8 bps` | Tendência neutra (-0.39% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 02:15:52 UTC` | Patrimônio: **$989.73 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,164.12 | ⚪ **CASH** | **-1.21%** | `MACRO_BEAR` | `62%` | `-2.4 bps` | Tendência neutra (-1.21% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,566.11 | 🟡 **HOLD LONG** | **+1.57%** | `MACRO_BEAR` | `74%` | `+29.5 bps` | Posição LONG ativa há 4.2h (PnL: +2.29% · Stop ATR: $1,464.51 · MACRO_BEAR) |
| **SOLUSDT** | $59.82 | ⚪ **CASH** | **-0.37%** | `MACRO_BEAR` | `64%` | `+93.8 bps` | Tendência neutra (-0.37% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 02:00:52 UTC` | Patrimônio: **$989.58 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,993.48 | ⚪ **CASH** | **-1.22%** | `MACRO_BEAR` | `62%` | `-2.4 bps` | Tendência neutra (-1.22% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,562.72 | 🟡 **HOLD LONG** | **+1.56%** | `MACRO_BEAR` | `74%` | `+29.5 bps` | Posição LONG ativa há 4.0h (PnL: +2.07% · Stop ATR: $1,464.90 · MACRO_BEAR) |
| **SOLUSDT** | $59.57 | ⚪ **CASH** | **-0.38%** | `MACRO_BEAR` | `64%` | `+93.8 bps` | Tendência neutra (-0.38% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 01:45:50 UTC` | Patrimônio: **$989.84 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,152.72 | ⚪ **CASH** | **-1.33%** | `MACRO_BEAR` | `63%` | `-4.7 bps` | Tendência neutra (-1.33% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,568.30 | 🟡 **HOLD LONG** | **+1.39%** | `MACRO_BEAR` | `74%` | `+18.1 bps` | Posição LONG ativa há 3.7h (PnL: +2.43% · Stop ATR: $1,463.59 · MACRO_BEAR) |
| **SOLUSDT** | $59.63 | ⚪ **CASH** | **-0.53%** | `MACRO_BEAR` | `64%` | `+68.7 bps` | Tendência neutra (-0.53% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 01:30:53 UTC` | Patrimônio: **$989.10 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,690.93 | ⚪ **CASH** | **-1.36%** | `MACRO_BEAR` | `62%` | `-4.7 bps` | Tendência neutra (-1.36% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,552.52 | 🟡 **HOLD LONG** | **+1.36%** | `MACRO_BEAR` | `73%` | `+18.1 bps` | Posição LONG ativa há 3.5h (PnL: +1.40% · Stop ATR: $1,448.32 · MACRO_BEAR) |
| **SOLUSDT** | $59.33 | ⚪ **CASH** | **-0.55%** | `MACRO_BEAR` | `64%` | `+68.7 bps` | Tendência neutra (-0.55% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 01:15:47 UTC` | Patrimônio: **$988.80 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,312.38 | ⚪ **CASH** | **-1.39%** | `MACRO_BEAR` | `61%` | `-4.7 bps` | Tendência neutra (-1.39% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,546.00 | 🟡 **HOLD LONG** | **+1.34%** | `MACRO_BEAR` | `73%` | `+18.1 bps` | Posição LONG ativa há 3.2h (PnL: +0.98% · Stop ATR: $1,446.24 · MACRO_BEAR) |
| **SOLUSDT** | $59.02 | ⚪ **CASH** | **-0.56%** | `MACRO_BEAR` | `64%` | `+68.7 bps` | Tendência neutra (-0.56% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 01:01:05 UTC` | Patrimônio: **$988.95 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,411.44 | ⚪ **CASH** | **-1.38%** | `MACRO_BEAR` | `61%` | `-4.7 bps` | Tendência neutra (-1.38% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,549.19 | 🟡 **HOLD LONG** | **+1.35%** | `MACRO_BEAR` | `73%` | `+18.1 bps` | Posição LONG ativa há 3.0h (PnL: +1.18% · Stop ATR: $1,446.54 · MACRO_BEAR) |
| **SOLUSDT** | $59.12 | ⚪ **CASH** | **-0.56%** | `MACRO_BEAR` | `64%` | `+68.7 bps` | Tendência neutra (-0.56% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 00:45:51 UTC` | Patrimônio: **$988.61 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,187.76 | ⚪ **CASH** | **-1.48%** | `MACRO_BEAR` | `61%` | `-3.5 bps` | Tendência neutra (-1.48% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,541.97 | 🟡 **HOLD LONG** | **+1.18%** | `MACRO_BEAR` | `73%` | `+23.4 bps` | Posição LONG ativa há 2.7h (PnL: +0.71% · Stop ATR: $1,438.96 · MACRO_BEAR) |
| **SOLUSDT** | $59.16 | ⚪ **CASH** | **-0.69%** | `MACRO_BEAR` | `64%` | `+46.9 bps` | Tendência neutra (-0.69% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 00:30:59 UTC` | Patrimônio: **$987.72 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,813.12 | ⚪ **CASH** | **-1.50%** | `MACRO_BEAR` | `61%` | `-3.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,522.91 | 🟡 **HOLD LONG** | **+1.14%** | `MACRO_BEAR` | `72%` | `+23.4 bps` | Posição LONG ativa há 2.5h (PnL: -0.53% · Stop ATR: $1,431.03 · MACRO_BEAR) |
| **SOLUSDT** | $58.63 | ⚪ **CASH** | **-0.72%** | `MACRO_BEAR` | `62%` | `+46.9 bps` | Tendência neutra (-0.72% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 00:15:51 UTC` | Patrimônio: **$987.79 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,831.43 | ⚪ **CASH** | **-1.50%** | `MACRO_BEAR` | `61%` | `-3.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,524.29 | 🟡 **HOLD LONG** | **+1.14%** | `MACRO_BEAR` | `72%` | `+23.4 bps` | Posição LONG ativa há 2.2h (PnL: -0.44% · Stop ATR: $1,431.03 · MACRO_BEAR) |
| **SOLUSDT** | $58.10 | ⚪ **CASH** | **-0.75%** | `MACRO_BEAR` | `62%` | `+46.9 bps` | Tendência neutra (-0.75% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-19 00:01:01 UTC` | Patrimônio: **$987.51 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,808.70 | ⚪ **CASH** | **-1.50%** | `MACRO_BEAR` | `61%` | `-3.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,518.21 | 🟡 **HOLD LONG** | **+1.13%** | `MACRO_BEAR` | `72%` | `+23.4 bps` | Posição LONG ativa há 2.0h (PnL: -0.84% · Stop ATR: $1,431.52 · MACRO_BEAR) |
| **SOLUSDT** | $57.86 | ⚪ **CASH** | **-0.76%** | `MACRO_BEAR` | `61%` | `+46.9 bps` | Tendência neutra (-0.76% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-18 23:45:51 UTC` | Patrimônio: **$987.48 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,814.04 | ⚪ **CASH** | **-1.55%** | `MACRO_BEAR` | `61%` | `+6.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,517.54 | 🟡 **HOLD LONG** | **+1.02%** | `MACRO_BEAR` | `72%` | `+26.0 bps` | Posição LONG ativa há 1.7h (PnL: -0.88% · Stop ATR: $1,430.49 · MACRO_BEAR) |
| **SOLUSDT** | $57.83 | ⚪ **CASH** | **-0.84%** | `MACRO_BEAR` | `62%` | `+54.7 bps` | Tendência neutra (-0.84% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-18 23:30:46 UTC` | Patrimônio: **$987.44 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,695.01 | ⚪ **CASH** | **-1.56%** | `MACRO_BEAR` | `61%` | `+6.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,516.85 | 🟡 **HOLD LONG** | **+1.02%** | `MACRO_BEAR` | `72%` | `+26.0 bps` | Posição LONG ativa há 1.5h (PnL: -0.93% · Stop ATR: $1,430.52 · MACRO_BEAR) |
| **SOLUSDT** | $57.74 | ⚪ **CASH** | **-0.84%** | `MACRO_BEAR` | `62%` | `+54.7 bps` | Tendência neutra (-0.84% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-18 23:15:44 UTC` | Patrimônio: **$987.52 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,716.41 | ⚪ **CASH** | **-1.56%** | `MACRO_BEAR` | `61%` | `+6.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,518.56 | 🟡 **HOLD LONG** | **+1.02%** | `MACRO_BEAR` | `72%` | `+26.0 bps` | Posição LONG ativa há 1.2h (PnL: -0.82% · Stop ATR: $1,430.58 · MACRO_BEAR) |
| **SOLUSDT** | $57.63 | ⚪ **CASH** | **-0.85%** | `MACRO_BEAR` | `62%` | `+54.7 bps` | Tendência neutra (-0.85% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-18 23:01:11 UTC` | Patrimônio: **$987.38 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,644.78 | ⚪ **CASH** | **-1.57%** | `MACRO_BEAR` | `61%` | `+6.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,515.40 | 🟡 **HOLD LONG** | **+1.01%** | `MACRO_BEAR` | `72%` | `+26.0 bps` | Posição LONG ativa há 1.0h (PnL: -1.02% · Stop ATR: $1,430.66 · MACRO_BEAR) |
| **SOLUSDT** | $57.59 | ⚪ **CASH** | **-0.85%** | `MACRO_BEAR` | `62%` | `+54.7 bps` | Tendência neutra (-0.85% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-18 22:45:53 UTC` | Patrimônio: **$987.82 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,874.48 | ⚪ **CASH** | **-1.61%** | `MACRO_BEAR` | `61%` | `-4.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,524.88 | 🟡 **HOLD LONG** | **+0.90%** | `MACRO_BEAR` | `72%` | `+37.0 bps` | Posição LONG ativa há 0.7h (PnL: -0.40% · Stop ATR: $1,429.13 · MACRO_BEAR) |
| **SOLUSDT** | $57.98 | ⚪ **CASH** | **-0.91%** | `MACRO_BEAR` | `61%` | `+73.2 bps` | Tendência neutra (-0.91% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-18 22:30:49 UTC` | Patrimônio: **$987.33 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,700.00 | ⚪ **CASH** | **-1.62%** | `MACRO_BEAR` | `61%` | `-4.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,514.32 | 🟡 **HOLD LONG** | **+0.88%** | `MACRO_BEAR` | `72%` | `+37.0 bps` | Posição LONG ativa há 0.5h (PnL: -1.09% · Stop ATR: $1,429.46 · MACRO_BEAR) |
| **SOLUSDT** | $57.76 | ⚪ **CASH** | **-0.92%** | `MACRO_BEAR` | `62%` | `+73.2 bps` | Tendência neutra (-0.92% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-18 22:15:40 UTC` | Patrimônio: **$987.96 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,986.09 | ⚪ **CASH** | **-1.60%** | `MACRO_BEAR` | `61%` | `-4.9 bps` | Tendência neutra (-1.60% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,527.96 | 🟡 **HOLD LONG** | **+0.91%** | `MACRO_BEAR` | `72%` | `+37.0 bps` | Posição LONG ativa há 0.2h (PnL: -0.20% · Stop ATR: $1,430.22 · MACRO_BEAR) |
| **SOLUSDT** | $58.29 | ⚪ **CASH** | **-0.90%** | `MACRO_BEAR` | `61%` | `+73.2 bps` | Tendência neutra (-0.90% dentro do buffer ±0.80%) |

---

### 🕒 Ciclo `2026-12-18 22:00:59 UTC` | Patrimônio: **$988.10 USDT** (Caixa: `$916.89`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,012.88 | ⚪ **CASH** | **-1.60%** | `MACRO_BEAR` | `61%` | `-4.9 bps` | Tendência neutra (-1.60% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,531.07 | 🟢 **LONG** | **+0.92%** | `MACRO_BEAR` | `72%` | `+37.0 bps` | Entrada CTA LONG 1x [Contra-Macro (45%)] · Spread EMA48/168: +0.92% · Peso: 7.2% · Stop ATR: $1,430.50 |
| **SOLUSDT** | $58.16 | ⚪ **CASH** | **-0.90%** | `MACRO_BEAR` | `61%` | `+73.2 bps` | Tendência neutra (-0.90% dentro do buffer ±0.80%) |
