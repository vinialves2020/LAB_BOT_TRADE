# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-19 19:45:54 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-19 19:45:54 UTC` | Patrimônio: **$988.71 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,037.91 | ⚪ **CASH** | **+0.22%** | `MACRO_BEAR` | `63%` | `+33.0 bps` | Tendência neutra (+0.22% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,549.02 | 🟡 **HOLD LONG** | **+3.34%** | `MACRO_BEAR` | `74%` | `-0.2 bps` | Posição LONG ativa há 21.7h (PnL: +1.17% · Stop ATR: $1,485.20 · MACRO_BEAR) |
| **SOLUSDT** | $59.92 | 🟡 **HOLD LONG** | **+1.57%** | `MACRO_BEAR` | `65%` | `+46.1 bps` | Posição LONG ativa há 8.7h (PnL: -0.20% · Stop ATR: $56.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 19:30:49 UTC` | Patrimônio: **$988.82 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,042.97 | ⚪ **CASH** | **+0.22%** | `MACRO_BEAR` | `63%` | `+33.0 bps` | Tendência neutra (+0.22% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,549.99 | 🟡 **HOLD LONG** | **+3.34%** | `MACRO_BEAR` | `74%` | `-0.2 bps` | Posição LONG ativa há 21.5h (PnL: +1.24% · Stop ATR: $1,485.20 · MACRO_BEAR) |
| **SOLUSDT** | $59.97 | 🟡 **HOLD LONG** | **+1.57%** | `MACRO_BEAR` | `65%` | `+46.1 bps` | Posição LONG ativa há 8.5h (PnL: -0.12% · Stop ATR: $56.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 19:15:50 UTC` | Patrimônio: **$988.54 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,935.69 | ⚪ **CASH** | **+0.21%** | `MACRO_BEAR` | `63%` | `+33.0 bps` | Tendência neutra (+0.21% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,547.60 | 🟡 **HOLD LONG** | **+3.34%** | `MACRO_BEAR` | `74%` | `-0.2 bps` | Posição LONG ativa há 21.2h (PnL: +1.08% · Stop ATR: $1,485.42 · MACRO_BEAR) |
| **SOLUSDT** | $59.84 | 🟡 **HOLD LONG** | **+1.57%** | `MACRO_BEAR` | `65%` | `+46.1 bps` | Posição LONG ativa há 8.2h (PnL: -0.33% · Stop ATR: $57.00 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 19:00:57 UTC` | Patrimônio: **$988.35 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,903.42 | ⚪ **CASH** | **+0.21%** | `MACRO_BEAR` | `63%` | `+33.0 bps` | Tendência neutra (+0.21% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,546.33 | 🟡 **HOLD LONG** | **+3.33%** | `MACRO_BEAR` | `74%` | `-0.2 bps` | Posição LONG ativa há 21.0h (PnL: +1.00% · Stop ATR: $1,485.64 · MACRO_BEAR) |
| **SOLUSDT** | $59.74 | 🟡 **HOLD LONG** | **+1.56%** | `MACRO_BEAR` | `65%` | `+46.1 bps` | Posição LONG ativa há 8.0h (PnL: -0.50% · Stop ATR: $57.01 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 18:46:05 UTC` | Patrimônio: **$988.47 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,961.95 | ⚪ **CASH** | **+0.18%** | `MACRO_BEAR` | `63%` | `+11.2 bps` | Tendência neutra (+0.18% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,547.77 | 🟡 **HOLD LONG** | **+3.31%** | `MACRO_BEAR` | `74%` | `+2.1 bps` | Posição LONG ativa há 20.8h (PnL: +1.09% · Stop ATR: $1,484.74 · MACRO_BEAR) |
| **SOLUSDT** | $59.78 | 🟡 **HOLD LONG** | **+1.52%** | `MACRO_BEAR` | `65%` | `+90.2 bps` | Posição LONG ativa há 7.8h (PnL: -0.43% · Stop ATR: $56.97 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 18:31:03 UTC` | Patrimônio: **$987.77 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,743.23 | ⚪ **CASH** | **+0.16%** | `MACRO_BEAR` | `63%` | `+11.2 bps` | Tendência neutra (+0.16% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,538.80 | 🟡 **HOLD LONG** | **+3.29%** | `MACRO_BEAR` | `74%` | `+2.1 bps` | Posição LONG ativa há 20.5h (PnL: +0.50% · Stop ATR: $1,485.07 · MACRO_BEAR) |
| **SOLUSDT** | $59.57 | 🟡 **HOLD LONG** | **+1.50%** | `MACRO_BEAR` | `65%` | `+90.2 bps` | Posição LONG ativa há 7.5h (PnL: -0.78% · Stop ATR: $56.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 18:15:53 UTC` | Patrimônio: **$987.58 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,703.36 | ⚪ **CASH** | **+0.16%** | `MACRO_BEAR` | `63%` | `+11.2 bps` | Tendência neutra (+0.16% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,536.33 | 🟡 **HOLD LONG** | **+3.29%** | `MACRO_BEAR` | `74%` | `+2.1 bps` | Posição LONG ativa há 20.2h (PnL: +0.34% · Stop ATR: $1,485.07 · MACRO_BEAR) |
| **SOLUSDT** | $59.51 | 🟡 **HOLD LONG** | **+1.50%** | `MACRO_BEAR` | `65%` | `+90.2 bps` | Posição LONG ativa há 7.2h (PnL: -0.88% · Stop ATR: $56.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 18:01:00 UTC` | Patrimônio: **$987.99 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,812.90 | ⚪ **CASH** | **+0.17%** | `MACRO_BEAR` | `63%` | `+11.2 bps` | Tendência neutra (+0.17% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,542.81 | 🟡 **HOLD LONG** | **+3.30%** | `MACRO_BEAR` | `74%` | `+2.1 bps` | Posição LONG ativa há 20.0h (PnL: +0.77% · Stop ATR: $1,485.67 · MACRO_BEAR) |
| **SOLUSDT** | $59.59 | 🟡 **HOLD LONG** | **+1.51%** | `MACRO_BEAR` | `65%` | `+90.2 bps` | Posição LONG ativa há 7.0h (PnL: -0.75% · Stop ATR: $56.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 17:45:51 UTC` | Patrimônio: **$987.93 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,888.25 | ⚪ **CASH** | **+0.13%** | `MACRO_BEAR` | `63%` | `-10.4 bps` | Tendência neutra (+0.13% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,544.31 | 🟡 **HOLD LONG** | **+3.28%** | `MACRO_BEAR` | `74%` | `+3.4 bps` | Posição LONG ativa há 19.7h (PnL: +0.86% · Stop ATR: $1,483.14 · MACRO_BEAR) |
| **SOLUSDT** | $59.49 | 🟡 **HOLD LONG** | **+1.46%** | `MACRO_BEAR` | `65%` | `+47.0 bps` | Posição LONG ativa há 6.7h (PnL: -0.92% · Stop ATR: $56.90 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 17:30:50 UTC` | Patrimônio: **$987.18 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,680.76 | ⚪ **CASH** | **+0.12%** | `MACRO_BEAR` | `63%` | `-10.4 bps` | Tendência neutra (+0.12% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,532.47 | 🟡 **HOLD LONG** | **+3.26%** | `MACRO_BEAR` | `75%` | `+3.4 bps` | Posição LONG ativa há 19.5h (PnL: +0.09% · Stop ATR: $1,483.14 · MACRO_BEAR) |
| **SOLUSDT** | $59.34 | 🟡 **HOLD LONG** | **+1.45%** | `MACRO_BEAR` | `66%` | `+47.0 bps` | Posição LONG ativa há 6.5h (PnL: -1.17% · Stop ATR: $56.92 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 17:15:46 UTC` | Patrimônio: **$989.42 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,064.64 | ⚪ **CASH** | **+0.14%** | `MACRO_BEAR` | `63%` | `-10.4 bps` | Tendência neutra (+0.14% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,559.76 | 🟡 **HOLD LONG** | **+3.31%** | `MACRO_BEAR` | `74%` | `+3.4 bps` | Posição LONG ativa há 19.2h (PnL: +1.87% · Stop ATR: $1,484.67 · MACRO_BEAR) |
| **SOLUSDT** | $60.08 | 🟡 **HOLD LONG** | **+1.49%** | `MACRO_BEAR` | `65%` | `+47.0 bps` | Posição LONG ativa há 6.2h (PnL: +0.07% · Stop ATR: $56.96 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 17:01:04 UTC` | Patrimônio: **$989.84 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,218.32 | ⚪ **CASH** | **+0.15%** | `MACRO_BEAR` | `63%` | `-10.4 bps` | Tendência neutra (+0.15% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,563.55 | 🟡 **HOLD LONG** | **+3.32%** | `MACRO_BEAR` | `74%` | `+3.4 bps` | Posição LONG ativa há 19.0h (PnL: +2.12% · Stop ATR: $1,485.70 · MACRO_BEAR) |
| **SOLUSDT** | $60.26 | 🟡 **HOLD LONG** | **+1.49%** | `MACRO_BEAR` | `65%` | `+47.0 bps` | Posição LONG ativa há 6.0h (PnL: +0.37% · Stop ATR: $56.99 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 16:45:51 UTC` | Patrimônio: **$989.85 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,195.50 | ⚪ **CASH** | **+0.09%** | `MACRO_BEAR` | `63%` | `-17.4 bps` | Tendência neutra (+0.09% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,564.04 | 🟡 **HOLD LONG** | **+3.25%** | `MACRO_BEAR` | `74%` | `-11.1 bps` | Posição LONG ativa há 18.7h (PnL: +2.15% · Stop ATR: $1,484.72 · MACRO_BEAR) |
| **SOLUSDT** | $60.25 | 🟡 **HOLD LONG** | **+1.41%** | `MACRO_BEAR` | `65%` | `+39.4 bps` | Posição LONG ativa há 5.7h (PnL: +0.35% · Stop ATR: $56.93 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 16:30:56 UTC` | Patrimônio: **$989.91 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,226.26 | ⚪ **CASH** | **+0.09%** | `MACRO_BEAR` | `63%` | `-17.4 bps` | Tendência neutra (+0.09% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,563.05 | 🟡 **HOLD LONG** | **+3.25%** | `MACRO_BEAR` | `74%` | `-11.1 bps` | Posição LONG ativa há 18.5h (PnL: +2.09% · Stop ATR: $1,484.75 · MACRO_BEAR) |
| **SOLUSDT** | $60.33 | 🟡 **HOLD LONG** | **+1.42%** | `MACRO_BEAR` | `65%` | `+39.4 bps` | Posição LONG ativa há 5.5h (PnL: +0.48% · Stop ATR: $56.93 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 16:15:51 UTC` | Patrimônio: **$989.74 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,194.44 | ⚪ **CASH** | **+0.09%** | `MACRO_BEAR` | `63%` | `-17.4 bps` | Tendência neutra (+0.09% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,562.01 | 🟡 **HOLD LONG** | **+3.25%** | `MACRO_BEAR` | `74%` | `-11.1 bps` | Posição LONG ativa há 18.2h (PnL: +2.02% · Stop ATR: $1,484.84 · MACRO_BEAR) |
| **SOLUSDT** | $60.24 | 🟡 **HOLD LONG** | **+1.41%** | `MACRO_BEAR` | `65%` | `+39.4 bps` | Posição LONG ativa há 5.2h (PnL: +0.33% · Stop ATR: $56.93 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 16:01:00 UTC` | Patrimônio: **$989.96 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,263.93 | ⚪ **CASH** | **+0.09%** | `MACRO_BEAR` | `63%` | `-17.4 bps` | Tendência neutra (+0.09% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,564.09 | 🟡 **HOLD LONG** | **+3.25%** | `MACRO_BEAR` | `74%` | `-11.1 bps` | Posição LONG ativa há 18.0h (PnL: +2.16% · Stop ATR: $1,484.95 · MACRO_BEAR) |
| **SOLUSDT** | $60.33 | 🟡 **HOLD LONG** | **+1.42%** | `MACRO_BEAR` | `65%` | `+39.4 bps` | Posição LONG ativa há 5.0h (PnL: +0.48% · Stop ATR: $56.94 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 15:45:53 UTC` | Patrimônio: **$990.05 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,366.06 | ⚪ **CASH** | **+0.03%** | `MACRO_BEAR` | `63%` | `-36.5 bps` | Tendência neutra (+0.03% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,564.68 | 🟡 **HOLD LONG** | **+3.18%** | `MACRO_BEAR` | `74%` | `-31.8 bps` | Posição LONG ativa há 17.7h (PnL: +2.20% · Stop ATR: $1,483.75 · MACRO_BEAR) |
| **SOLUSDT** | $60.38 | 🟡 **HOLD LONG** | **+1.33%** | `MACRO_BEAR` | `65%` | `+33.7 bps` | Posição LONG ativa há 4.7h (PnL: +0.57% · Stop ATR: $56.90 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 15:30:47 UTC` | Patrimônio: **$990.26 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,361.70 | ⚪ **CASH** | **+0.03%** | `MACRO_BEAR` | `63%` | `-36.5 bps` | Tendência neutra (+0.03% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,565.23 | 🟡 **HOLD LONG** | **+3.18%** | `MACRO_BEAR` | `74%` | `-31.8 bps` | Posição LONG ativa há 17.5h (PnL: +2.23% · Stop ATR: $1,483.78 · MACRO_BEAR) |
| **SOLUSDT** | $60.52 | 🟡 **HOLD LONG** | **+1.34%** | `MACRO_BEAR` | `65%` | `+33.7 bps` | Posição LONG ativa há 4.5h (PnL: +0.80% · Stop ATR: $56.90 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 15:15:49 UTC` | Patrimônio: **$990.11 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,316.10 | ⚪ **CASH** | **+0.02%** | `MACRO_BEAR` | `63%` | `-36.5 bps` | Tendência neutra (+0.02% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,563.96 | 🟡 **HOLD LONG** | **+3.18%** | `MACRO_BEAR` | `74%` | `-31.8 bps` | Posição LONG ativa há 17.2h (PnL: +2.15% · Stop ATR: $1,483.85 · MACRO_BEAR) |
| **SOLUSDT** | $60.45 | 🟡 **HOLD LONG** | **+1.33%** | `MACRO_BEAR` | `65%` | `+33.7 bps` | Posição LONG ativa há 4.2h (PnL: +0.68% · Stop ATR: $56.84 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 15:01:02 UTC` | Patrimônio: **$989.93 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,276.25 | ⚪ **CASH** | **+0.02%** | `MACRO_BEAR` | `63%` | `-36.5 bps` | Tendência neutra (+0.02% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,559.85 | 🟡 **HOLD LONG** | **+3.17%** | `MACRO_BEAR` | `74%` | `-31.8 bps` | Posição LONG ativa há 17.0h (PnL: +1.88% · Stop ATR: $1,484.28 · MACRO_BEAR) |
| **SOLUSDT** | $60.46 | 🟡 **HOLD LONG** | **+1.34%** | `MACRO_BEAR` | `65%` | `+33.7 bps` | Posição LONG ativa há 4.0h (PnL: +0.70% · Stop ATR: $56.87 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 14:45:50 UTC` | Patrimônio: **$989.93 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,348.00 | ⚪ **CASH** | **-0.05%** | `MACRO_BEAR` | `63%` | `-54.7 bps` | Tendência neutra (-0.05% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,562.45 | 🟡 **HOLD LONG** | **+3.11%** | `MACRO_BEAR` | `74%` | `-24.8 bps` | Posição LONG ativa há 16.7h (PnL: +2.05% · Stop ATR: $1,482.21 · MACRO_BEAR) |
| **SOLUSDT** | $60.37 | 🟡 **HOLD LONG** | **+1.23%** | `MACRO_BEAR` | `65%` | `+33.1 bps` | Posição LONG ativa há 3.7h (PnL: +0.55% · Stop ATR: $56.80 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 14:31:07 UTC` | Patrimônio: **$989.97 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,261.08 | ⚪ **CASH** | **-0.06%** | `MACRO_BEAR` | `63%` | `-54.7 bps` | Tendência neutra (-0.06% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,563.20 | 🟡 **HOLD LONG** | **+3.11%** | `MACRO_BEAR` | `74%` | `-24.8 bps` | Posição LONG ativa há 16.5h (PnL: +2.10% · Stop ATR: $1,482.21 · MACRO_BEAR) |
| **SOLUSDT** | $60.37 | 🟡 **HOLD LONG** | **+1.23%** | `MACRO_BEAR` | `65%` | `+33.1 bps` | Posição LONG ativa há 3.5h (PnL: +0.55% · Stop ATR: $56.80 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 14:15:51 UTC` | Patrimônio: **$990.06 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,306.74 | ⚪ **CASH** | **-0.06%** | `MACRO_BEAR` | `63%` | `-54.7 bps` | Tendência neutra (-0.06% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,564.30 | 🟡 **HOLD LONG** | **+3.11%** | `MACRO_BEAR` | `74%` | `-24.8 bps` | Posição LONG ativa há 16.2h (PnL: +2.17% · Stop ATR: $1,482.31 · MACRO_BEAR) |
| **SOLUSDT** | $60.40 | 🟡 **HOLD LONG** | **+1.23%** | `MACRO_BEAR` | `65%` | `+33.1 bps` | Posição LONG ativa há 3.2h (PnL: +0.60% · Stop ATR: $56.80 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 14:00:54 UTC` | Patrimônio: **$989.91 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,319.26 | ⚪ **CASH** | **-0.05%** | `MACRO_BEAR` | `63%` | `-54.7 bps` | Tendência neutra (-0.05% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,563.73 | 🟡 **HOLD LONG** | **+3.11%** | `MACRO_BEAR` | `74%` | `-24.8 bps` | Posição LONG ativa há 16.0h (PnL: +2.13% · Stop ATR: $1,482.78 · MACRO_BEAR) |
| **SOLUSDT** | $60.31 | 🟡 **HOLD LONG** | **+1.22%** | `MACRO_BEAR` | `65%` | `+33.1 bps` | Posição LONG ativa há 3.0h (PnL: +0.45% · Stop ATR: $56.81 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 13:45:51 UTC` | Patrimônio: **$989.58 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,240.25 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `63%` | `-51.1 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,559.99 | 🟡 **HOLD LONG** | **+3.02%** | `MACRO_BEAR` | `74%` | `-38.5 bps` | Posição LONG ativa há 15.7h (PnL: +1.89% · Stop ATR: $1,479.92 · MACRO_BEAR) |
| **SOLUSDT** | $60.19 | 🟡 **HOLD LONG** | **+1.12%** | `MACRO_BEAR` | `65%` | `+37.5 bps` | Posição LONG ativa há 2.7h (PnL: +0.25% · Stop ATR: $56.74 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 13:31:01 UTC` | Patrimônio: **$989.31 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,247.27 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `63%` | `-51.1 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,558.10 | 🟡 **HOLD LONG** | **+3.02%** | `MACRO_BEAR` | `74%` | `-38.5 bps` | Posição LONG ativa há 15.5h (PnL: +1.77% · Stop ATR: $1,480.01 · MACRO_BEAR) |
| **SOLUSDT** | $60.05 | 🟡 **HOLD LONG** | **+1.11%** | `MACRO_BEAR` | `65%` | `+37.5 bps` | Posição LONG ativa há 2.5h (PnL: +0.02% · Stop ATR: $56.74 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 13:16:04 UTC` | Patrimônio: **$989.88 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,301.07 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `63%` | `-51.1 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,563.89 | 🟡 **HOLD LONG** | **+3.03%** | `MACRO_BEAR` | `74%` | `-38.5 bps` | Posição LONG ativa há 15.3h (PnL: +2.14% · Stop ATR: $1,480.32 · MACRO_BEAR) |
| **SOLUSDT** | $60.28 | 🟡 **HOLD LONG** | **+1.12%** | `MACRO_BEAR` | `65%` | `+37.5 bps` | Posição LONG ativa há 2.3h (PnL: +0.40% · Stop ATR: $56.76 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 13:00:57 UTC` | Patrimônio: **$989.82 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,203.64 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `63%` | `-51.1 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,562.48 | 🟡 **HOLD LONG** | **+3.03%** | `MACRO_BEAR` | `74%` | `-38.5 bps` | Posição LONG ativa há 15.0h (PnL: +2.05% · Stop ATR: $1,480.63 · MACRO_BEAR) |
| **SOLUSDT** | $60.28 | 🟡 **HOLD LONG** | **+1.12%** | `MACRO_BEAR` | `65%` | `+37.5 bps` | Posição LONG ativa há 2.0h (PnL: +0.40% · Stop ATR: $56.77 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 12:46:02 UTC` | Patrimônio: **$989.80 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,203.98 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `63%` | `-58.9 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,562.48 | 🟡 **HOLD LONG** | **+2.94%** | `MACRO_BEAR` | `74%` | `-63.0 bps` | Posição LONG ativa há 14.8h (PnL: +2.05% · Stop ATR: $1,479.63 · MACRO_BEAR) |
| **SOLUSDT** | $60.27 | 🟡 **HOLD LONG** | **+1.02%** | `MACRO_BEAR` | `65%` | `+16.5 bps` | Posição LONG ativa há 1.8h (PnL: +0.38% · Stop ATR: $56.74 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 12:31:00 UTC` | Patrimônio: **$989.90 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,147.07 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `63%` | `-58.9 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,562.78 | 🟡 **HOLD LONG** | **+2.94%** | `MACRO_BEAR` | `74%` | `-63.0 bps` | Posição LONG ativa há 14.5h (PnL: +2.07% · Stop ATR: $1,480.07 · MACRO_BEAR) |
| **SOLUSDT** | $60.33 | 🟡 **HOLD LONG** | **+1.02%** | `MACRO_BEAR` | `65%` | `+16.5 bps` | Posição LONG ativa há 1.5h (PnL: +0.48% · Stop ATR: $56.75 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 12:15:52 UTC` | Patrimônio: **$990.09 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,227.77 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `63%` | `-58.9 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,564.47 | 🟡 **HOLD LONG** | **+2.94%** | `MACRO_BEAR` | `74%` | `-63.0 bps` | Posição LONG ativa há 14.2h (PnL: +2.18% · Stop ATR: $1,480.07 · MACRO_BEAR) |
| **SOLUSDT** | $60.42 | 🟡 **HOLD LONG** | **+1.02%** | `MACRO_BEAR` | `65%` | `+16.5 bps` | Posição LONG ativa há 1.2h (PnL: +0.63% · Stop ATR: $56.75 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 12:00:48 UTC` | Patrimônio: **$989.93 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,113.55 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `63%` | `-58.9 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,560.15 | 🟡 **HOLD LONG** | **+2.93%** | `MACRO_BEAR` | `74%` | `-63.0 bps` | Posição LONG ativa há 14.0h (PnL: +1.90% · Stop ATR: $1,480.31 · MACRO_BEAR) |
| **SOLUSDT** | $60.45 | 🟡 **HOLD LONG** | **+1.03%** | `MACRO_BEAR` | `65%` | `+16.5 bps` | Posição LONG ativa há 1.0h (PnL: +0.68% · Stop ATR: $56.76 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 11:45:48 UTC` | Patrimônio: **$990.06 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,227.35 | ⚪ **CASH** | **-0.31%** | `MACRO_BEAR` | `63%` | `-16.9 bps` | Tendência neutra (-0.31% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,567.50 | 🟡 **HOLD LONG** | **+2.85%** | `MACRO_BEAR` | `74%` | `-59.6 bps` | Posição LONG ativa há 13.7h (PnL: +2.38% · Stop ATR: $1,479.72 · MACRO_BEAR) |
| **SOLUSDT** | $60.29 | 🟡 **HOLD LONG** | **+0.89%** | `MACRO_BEAR` | `65%` | `+23.4 bps` | Posição LONG ativa há 0.7h (PnL: +0.42% · Stop ATR: $56.59 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 11:31:04 UTC` | Patrimônio: **$990.07 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,284.32 | ⚪ **CASH** | **-0.31%** | `MACRO_BEAR` | `63%` | `-16.9 bps` | Tendência neutra (-0.31% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,570.69 | 🟡 **HOLD LONG** | **+2.86%** | `MACRO_BEAR` | `74%` | `-59.6 bps` | Posição LONG ativa há 13.5h (PnL: +2.59% · Stop ATR: $1,479.72 · MACRO_BEAR) |
| **SOLUSDT** | $60.18 | 🟡 **HOLD LONG** | **+0.89%** | `MACRO_BEAR` | `65%` | `+23.4 bps` | Posição LONG ativa há 0.5h (PnL: +0.23% · Stop ATR: $56.48 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 11:15:55 UTC` | Patrimônio: **$989.64 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,200.00 | ⚪ **CASH** | **-0.31%** | `MACRO_BEAR` | `63%` | `-16.9 bps` | Tendência neutra (-0.31% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,568.63 | 🟡 **HOLD LONG** | **+2.85%** | `MACRO_BEAR` | `74%` | `-59.6 bps` | Posição LONG ativa há 13.2h (PnL: +2.45% · Stop ATR: $1,479.72 · MACRO_BEAR) |
| **SOLUSDT** | $59.93 | 🟡 **HOLD LONG** | **+0.87%** | `MACRO_BEAR` | `64%` | `+23.4 bps` | Posição LONG ativa há 0.3h (PnL: -0.18% · Stop ATR: $56.35 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-19 11:00:53 UTC` | Patrimônio: **$989.87 USDT** (Caixa: `$837.39`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,200.00 | ⚪ **CASH** | **-0.31%** | `MACRO_BEAR` | `63%` | `-16.9 bps` | Tendência neutra (-0.31% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,570.58 | 🟡 **HOLD LONG** | **+2.86%** | `MACRO_BEAR` | `74%` | `-59.6 bps` | Posição LONG ativa há 13.0h (PnL: +2.58% · Stop ATR: $1,480.18 · MACRO_BEAR) |
| **SOLUSDT** | $60.04 | 🟢 **LONG** | **+0.88%** | `MACRO_BEAR` | `64%` | `+23.4 bps` | Entrada CTA LONG 1x [Contra-Macro (45%)] · Spread EMA48/168: +0.88% · Peso: 8.0% · Stop ATR: $56.37 |
