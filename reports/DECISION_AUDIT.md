# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-02 20:45:45 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-02 20:45:45 UTC` | Patrimônio: **$973.31 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,701.57 | ⚪ **CASH** | **-0.31%** | `MACRO_BEAR` | `48%` | `-25.6 bps` | Tendência neutra (-0.31% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,676.75 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `54%` | `+51.2 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.65 | 🟡 **HOLD LONG** | **+0.79%** | `MACRO_BEAR` | `55%` | `+37.7 bps` | Posição LONG ativa há 32.0h (PnL: -1.62% · Stop ATR: $70.13 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 20:30:54 UTC` | Patrimônio: **$973.48 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,771.13 | ⚪ **CASH** | **-0.30%** | `MACRO_BEAR` | `48%` | `-25.6 bps` | Tendência neutra (-0.30% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,678.36 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `54%` | `+51.2 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.82 | 🟡 **HOLD LONG** | **+0.79%** | `MACRO_BEAR` | `55%` | `+37.7 bps` | Posição LONG ativa há 31.8h (PnL: -1.39% · Stop ATR: $70.13 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 20:15:42 UTC` | Patrimônio: **$973.31 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,750.67 | ⚪ **CASH** | **-0.30%** | `MACRO_BEAR` | `48%` | `-25.6 bps` | Tendência neutra (-0.30% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,677.22 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `54%` | `+51.2 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.65 | 🟡 **HOLD LONG** | **+0.79%** | `MACRO_BEAR` | `55%` | `+37.7 bps` | Posição LONG ativa há 31.5h (PnL: -1.62% · Stop ATR: $70.14 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 20:01:04 UTC` | Patrimônio: **$973.40 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,795.60 | ⚪ **CASH** | **-0.30%** | `MACRO_BEAR` | `48%` | `-25.6 bps` | Tendência neutra (-0.30% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,678.36 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `54%` | `+51.2 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.74 | 🟡 **HOLD LONG** | **+0.79%** | `MACRO_BEAR` | `55%` | `+37.7 bps` | Posição LONG ativa há 31.3h (PnL: -1.50% · Stop ATR: $70.15 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 19:45:49 UTC` | Patrimônio: **$973.32 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,764.01 | ⚪ **CASH** | **-0.30%** | `MACRO_BEAR` | `49%` | `-25.2 bps` | Tendência neutra (-0.30% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,676.88 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `54%` | `+39.6 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.66 | 🟡 **HOLD LONG** | **+0.78%** | `MACRO_BEAR` | `55%` | `+44.9 bps` | Posição LONG ativa há 31.0h (PnL: -1.61% · Stop ATR: $70.12 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 19:30:56 UTC` | Patrimônio: **$973.26 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,736.93 | ⚪ **CASH** | **-0.30%** | `MACRO_BEAR` | `49%` | `-25.2 bps` | Tendência neutra (-0.30% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,675.93 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `54%` | `+39.6 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.59 | 🟡 **HOLD LONG** | **+0.78%** | `MACRO_BEAR` | `55%` | `+44.9 bps` | Posição LONG ativa há 30.8h (PnL: -1.71% · Stop ATR: $70.13 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 19:16:02 UTC` | Patrimônio: **$973.29 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,736.48 | ⚪ **CASH** | **-0.30%** | `MACRO_BEAR` | `49%` | `-25.2 bps` | Tendência neutra (-0.30% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,676.02 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `54%` | `+39.6 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.62 | 🟡 **HOLD LONG** | **+0.78%** | `MACRO_BEAR` | `55%` | `+44.9 bps` | Posição LONG ativa há 30.5h (PnL: -1.67% · Stop ATR: $70.13 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 19:00:51 UTC` | Patrimônio: **$972.75 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,411.36 | ⚪ **CASH** | **-0.32%** | `MACRO_BEAR` | `48%` | `-25.2 bps` | Tendência neutra (-0.32% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,664.96 | ⚪ **CASH** | **-0.27%** | `MACRO_BEAR` | `54%` | `+39.6 bps` | Tendência neutra (-0.27% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.07 | 🟡 **HOLD LONG** | **+0.76%** | `MACRO_BEAR` | `54%` | `+44.9 bps` | Posição LONG ativa há 30.3h (PnL: -2.41% · Stop ATR: $70.18 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 18:45:48 UTC` | Patrimônio: **$972.54 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,434.59 | ⚪ **CASH** | **-0.29%** | `MACRO_BEAR` | `48%` | `-19.2 bps` | Tendência neutra (-0.29% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,665.94 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `54%` | `+44.0 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **SOLUSDT** | $71.85 | 🟡 **HOLD LONG** | **+0.78%** | `MACRO_BEAR` | `55%` | `+39.1 bps` | Posição LONG ativa há 30.0h (PnL: -2.71% · Stop ATR: $70.14 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 18:31:07 UTC` | Patrimônio: **$972.63 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,411.69 | ⚪ **CASH** | **-0.29%** | `MACRO_BEAR` | `48%` | `-19.2 bps` | Tendência neutra (-0.29% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,664.55 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `54%` | `+44.0 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **SOLUSDT** | $71.95 | 🟡 **HOLD LONG** | **+0.78%** | `MACRO_BEAR` | `55%` | `+39.1 bps` | Posição LONG ativa há 29.8h (PnL: -2.57% · Stop ATR: $70.15 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 18:15:39 UTC` | Patrimônio: **$972.77 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,465.99 | ⚪ **CASH** | **-0.29%** | `MACRO_BEAR` | `48%` | `-19.2 bps` | Tendência neutra (-0.29% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,666.44 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `54%` | `+44.0 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.09 | 🟡 **HOLD LONG** | **+0.79%** | `MACRO_BEAR` | `55%` | `+39.1 bps` | Posição LONG ativa há 29.5h (PnL: -2.38% · Stop ATR: $70.17 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 18:01:01 UTC` | Patrimônio: **$972.80 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,521.62 | ⚪ **CASH** | **-0.29%** | `MACRO_BEAR` | `48%` | `-19.2 bps` | Tendência neutra (-0.29% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,666.57 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `54%` | `+44.0 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.12 | 🟡 **HOLD LONG** | **+0.79%** | `MACRO_BEAR` | `55%` | `+39.1 bps` | Posição LONG ativa há 29.3h (PnL: -2.34% · Stop ATR: $70.17 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 17:45:43 UTC` | Patrimônio: **$972.93 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,520.00 | ⚪ **CASH** | **-0.27%** | `MACRO_BEAR` | `49%` | `+3.3 bps` | Tendência neutra (-0.27% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,668.60 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `54%` | `+53.6 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.26 | 🟡 **HOLD LONG** | **+0.82%** | `MACRO_BEAR` | `55%` | `+41.0 bps` | Posição LONG ativa há 29.0h (PnL: -2.15% · Stop ATR: $70.09 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 17:30:44 UTC` | Patrimônio: **$972.99 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,557.72 | ⚪ **CASH** | **-0.27%** | `MACRO_BEAR` | `48%` | `+3.3 bps` | Tendência neutra (-0.27% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,668.46 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `54%` | `+53.6 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.32 | 🟡 **HOLD LONG** | **+0.82%** | `MACRO_BEAR` | `55%` | `+41.0 bps` | Posição LONG ativa há 28.7h (PnL: -2.07% · Stop ATR: $70.09 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 17:15:45 UTC` | Patrimônio: **$972.83 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,440.52 | ⚪ **CASH** | **-0.28%** | `MACRO_BEAR` | `49%` | `+3.3 bps` | Tendência neutra (-0.28% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,663.58 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `54%` | `+53.6 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.15 | 🟡 **HOLD LONG** | **+0.82%** | `MACRO_BEAR` | `55%` | `+41.0 bps` | Posição LONG ativa há 28.5h (PnL: -2.30% · Stop ATR: $70.09 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 17:00:51 UTC` | Patrimônio: **$973.13 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,714.68 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `48%` | `+3.3 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,670.94 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `54%` | `+53.6 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.46 | 🟡 **HOLD LONG** | **+0.83%** | `MACRO_BEAR` | `55%` | `+41.0 bps` | Posição LONG ativa há 28.3h (PnL: -1.88% · Stop ATR: $70.12 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 16:45:46 UTC` | Patrimônio: **$973.02 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,783.19 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `50%` | `+4.3 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,672.10 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `56%` | `+53.7 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.35 | 🟡 **HOLD LONG** | **+0.83%** | `MACRO_BEAR` | `57%` | `+36.5 bps` | Posição LONG ativa há 28.0h (PnL: -2.03% · Stop ATR: $70.12 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 16:30:59 UTC` | Patrimônio: **$972.68 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,592.30 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `50%` | `+4.3 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,665.87 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `56%` | `+53.7 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.00 | 🟡 **HOLD LONG** | **+0.82%** | `MACRO_BEAR` | `57%` | `+36.5 bps` | Posição LONG ativa há 27.8h (PnL: -2.51% · Stop ATR: $70.12 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 16:15:50 UTC` | Patrimônio: **$972.97 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,731.23 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `50%` | `+4.3 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,669.79 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `56%` | `+53.7 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.30 | 🟡 **HOLD LONG** | **+0.83%** | `MACRO_BEAR` | `57%` | `+36.5 bps` | Posição LONG ativa há 27.5h (PnL: -2.10% · Stop ATR: $70.13 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 16:00:57 UTC` | Patrimônio: **$972.91 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,704.18 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `50%` | `+4.3 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,666.93 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `56%` | `+53.7 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.23 | 🟡 **HOLD LONG** | **+0.83%** | `MACRO_BEAR` | `57%` | `+36.5 bps` | Posição LONG ativa há 27.3h (PnL: -2.19% · Stop ATR: $70.15 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 15:45:50 UTC` | Patrimônio: **$972.62 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,432.38 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `50%` | `+0.4 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,660.84 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `56%` | `+79.5 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $71.94 | 🟡 **HOLD LONG** | **+0.84%** | `MACRO_BEAR` | `57%` | `+35.1 bps` | Posição LONG ativa há 27.0h (PnL: -2.59% · Stop ATR: $70.13 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-02 15:30:56 UTC` | Patrimônio: **$972.68 USDT** (Caixa: `$902.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $59,554.01 | ⚪ **CASH** | **-0.25%** | `MACRO_BEAR` | `50%` | `+0.4 bps` | Tendência neutra (-0.25% dentro do buffer ±0.80%) |
| **ETHUSDT** | $1,667.78 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `56%` | `+79.5 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $72.00 | 🟡 **HOLD LONG** | **+0.84%** | `MACRO_BEAR` | `57%` | `+35.1 bps` | Posição LONG ativa há 26.8h (PnL: -2.51% · Stop ATR: $70.14 · MACRO_BEAR) |

---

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
