# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-13 01:15:38 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-13 01:15:38 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,787.92 | ⚪ **CASH** | **-1.55%** | `MACRO_BEAR` | `74%` | `+27.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,464.58 | ⚪ **CASH** | **-0.71%** | `MACRO_BEAR` | `70%` | `+23.0 bps` | Tendência neutra (-0.71% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.40 | ⚪ **CASH** | **-3.28%** | `MACRO_BEAR` | `71%` | `+10.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 01:00:53 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,724.32 | ⚪ **CASH** | **-1.55%** | `MACRO_BEAR` | `74%` | `+27.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,463.61 | ⚪ **CASH** | **-0.71%** | `MACRO_BEAR` | `70%` | `+23.0 bps` | Tendência neutra (-0.71% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.30 | ⚪ **CASH** | **-3.29%** | `MACRO_BEAR` | `71%` | `+10.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 00:45:49 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,750.13 | ⚪ **CASH** | **-1.58%** | `MACRO_BEAR` | `74%` | `+25.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,463.85 | ⚪ **CASH** | **-0.73%** | `MACRO_BEAR` | `70%` | `+12.9 bps` | Tendência neutra (-0.73% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.41 | ⚪ **CASH** | **-3.29%** | `MACRO_BEAR` | `74%` | `+24.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 00:30:58 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,727.90 | ⚪ **CASH** | **-1.58%** | `MACRO_BEAR` | `74%` | `+25.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,463.11 | ⚪ **CASH** | **-0.73%** | `MACRO_BEAR` | `70%` | `+12.9 bps` | Tendência neutra (-0.73% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.38 | ⚪ **CASH** | **-3.30%** | `MACRO_BEAR` | `74%` | `+24.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 00:15:52 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,653.42 | ⚪ **CASH** | **-1.59%** | `MACRO_BEAR` | `74%` | `+25.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,460.03 | ⚪ **CASH** | **-0.74%** | `MACRO_BEAR` | `70%` | `+12.9 bps` | Tendência neutra (-0.74% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.22 | ⚪ **CASH** | **-3.30%** | `MACRO_BEAR` | `74%` | `+24.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-13 00:00:55 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,647.21 | ⚪ **CASH** | **-1.59%** | `MACRO_BEAR` | `74%` | `+25.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,459.08 | ⚪ **CASH** | **-0.74%** | `MACRO_BEAR` | `70%` | `+12.9 bps` | Tendência neutra (-0.74% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.11 | ⚪ **CASH** | **-3.31%** | `MACRO_BEAR` | `74%` | `+24.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 23:45:44 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,560.96 | ⚪ **CASH** | **-1.62%** | `MACRO_BEAR` | `74%` | `+20.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,457.72 | ⚪ **CASH** | **-0.75%** | `MACRO_BEAR` | `70%` | `+30.4 bps` | Tendência neutra (-0.75% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.01 | ⚪ **CASH** | **-3.31%** | `MACRO_BEAR` | `74%` | `-117.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 23:30:55 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,551.53 | ⚪ **CASH** | **-1.62%** | `MACRO_BEAR` | `74%` | `+20.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,456.77 | ⚪ **CASH** | **-0.75%** | `MACRO_BEAR` | `70%` | `+30.4 bps` | Tendência neutra (-0.75% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.04 | ⚪ **CASH** | **-3.31%** | `MACRO_BEAR` | `74%` | `-117.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 23:15:48 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,476.79 | ⚪ **CASH** | **-1.62%** | `MACRO_BEAR` | `75%` | `+20.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,453.28 | ⚪ **CASH** | **-0.76%** | `MACRO_BEAR` | `71%` | `+30.4 bps` | Tendência neutra (-0.76% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.96 | ⚪ **CASH** | **-3.32%** | `MACRO_BEAR` | `74%` | `-117.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 23:00:48 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,016.25 | ⚪ **CASH** | **-1.59%** | `MACRO_BEAR` | `74%` | `+20.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,468.60 | ⚪ **CASH** | **-0.73%** | `MACRO_BEAR` | `70%` | `+30.4 bps` | Tendência neutra (-0.73% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.64 | ⚪ **CASH** | **-3.28%** | `MACRO_BEAR` | `74%` | `-117.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 22:45:46 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,075.53 | ⚪ **CASH** | **-1.63%** | `MACRO_BEAR` | `74%` | `+11.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,469.93 | ⚪ **CASH** | **-0.75%** | `MACRO_BEAR` | `70%` | `+27.6 bps` | Tendência neutra (-0.75% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.70 | ⚪ **CASH** | **-3.30%** | `MACRO_BEAR` | `74%` | `-132.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 22:30:41 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,156.79 | ⚪ **CASH** | **-1.63%** | `MACRO_BEAR` | `74%` | `+11.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,471.18 | ⚪ **CASH** | **-0.75%** | `MACRO_BEAR` | `70%` | `+27.6 bps` | Tendência neutra (-0.75% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.70 | ⚪ **CASH** | **-3.30%** | `MACRO_BEAR` | `74%` | `-132.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 22:15:46 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,009.70 | ⚪ **CASH** | **-1.64%** | `MACRO_BEAR` | `74%` | `+11.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,467.89 | ⚪ **CASH** | **-0.75%** | `MACRO_BEAR` | `70%` | `+27.6 bps` | Tendência neutra (-0.75% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.59 | ⚪ **CASH** | **-3.31%** | `MACRO_BEAR` | `74%` | `-132.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 22:00:56 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,018.08 | ⚪ **CASH** | **-1.64%** | `MACRO_BEAR` | `74%` | `+11.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,467.79 | ⚪ **CASH** | **-0.75%** | `MACRO_BEAR` | `70%` | `+27.6 bps` | Tendência neutra (-0.75% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.58 | ⚪ **CASH** | **-3.31%** | `MACRO_BEAR` | `74%` | `-132.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 21:45:50 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,068.69 | ⚪ **CASH** | **-1.68%** | `MACRO_BEAR` | `75%` | `+5.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,469.74 | ⚪ **CASH** | **-0.78%** | `MACRO_BEAR` | `71%` | `+24.3 bps` | Tendência neutra (-0.78% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.77 | ⚪ **CASH** | **-3.32%** | `MACRO_BEAR` | `75%` | `+21.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 21:30:56 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,958.85 | ⚪ **CASH** | **-1.69%** | `MACRO_BEAR` | `75%` | `+5.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,466.22 | ⚪ **CASH** | **-0.78%** | `MACRO_BEAR` | `71%` | `+24.3 bps` | Tendência neutra (-0.78% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.60 | ⚪ **CASH** | **-3.33%** | `MACRO_BEAR` | `75%` | `+21.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 21:15:51 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,870.00 | ⚪ **CASH** | **-1.69%** | `MACRO_BEAR` | `75%` | `+5.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,463.82 | ⚪ **CASH** | **-0.79%** | `MACRO_BEAR` | `71%` | `+24.3 bps` | Tendência neutra (-0.79% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.51 | ⚪ **CASH** | **-3.33%** | `MACRO_BEAR` | `75%` | `+21.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 21:00:48 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,839.99 | ⚪ **CASH** | **-1.69%** | `MACRO_BEAR` | `75%` | `+5.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,463.44 | ⚪ **CASH** | **-0.79%** | `MACRO_BEAR` | `71%` | `+24.3 bps` | Tendência neutra (-0.79% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.53 | ⚪ **CASH** | **-3.33%** | `MACRO_BEAR` | `75%` | `+21.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 20:45:47 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,793.85 | ⚪ **CASH** | **-1.74%** | `MACRO_BEAR` | `75%` | `+3.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,463.33 | ⚪ **CASH** | **-0.81%** | `MACRO_BEAR` | `72%` | `+24.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.54 | ⚪ **CASH** | **-3.35%** | `MACRO_BEAR` | `76%` | `+20.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 20:30:54 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,821.01 | ⚪ **CASH** | **-1.73%** | `MACRO_BEAR` | `75%` | `+3.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,464.01 | ⚪ **CASH** | **-0.81%** | `MACRO_BEAR` | `72%` | `+24.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.57 | ⚪ **CASH** | **-3.35%** | `MACRO_BEAR` | `76%` | `+20.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 20:15:49 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,785.66 | ⚪ **CASH** | **-1.74%** | `MACRO_BEAR` | `75%` | `+3.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,464.01 | ⚪ **CASH** | **-0.81%** | `MACRO_BEAR` | `72%` | `+24.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.52 | ⚪ **CASH** | **-3.35%** | `MACRO_BEAR` | `76%` | `+20.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 20:00:54 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,788.75 | ⚪ **CASH** | **-1.74%** | `MACRO_BEAR` | `75%` | `+3.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,464.22 | ⚪ **CASH** | **-0.81%** | `MACRO_BEAR` | `72%` | `+24.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.64 | ⚪ **CASH** | **-3.34%** | `MACRO_BEAR` | `76%` | `+20.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 19:45:51 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,777.84 | ⚪ **CASH** | **-1.77%** | `MACRO_BEAR` | `75%` | `+0.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,463.04 | ⚪ **CASH** | **-0.83%** | `MACRO_BEAR` | `72%` | `+20.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.53 | ⚪ **CASH** | **-3.37%** | `MACRO_BEAR` | `76%` | `+35.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 19:30:54 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,766.59 | ⚪ **CASH** | **-1.77%** | `MACRO_BEAR` | `75%` | `+0.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,464.11 | ⚪ **CASH** | **-0.83%** | `MACRO_BEAR` | `72%` | `+20.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.56 | ⚪ **CASH** | **-3.37%** | `MACRO_BEAR` | `76%` | `+35.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 19:15:50 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,730.60 | ⚪ **CASH** | **-1.78%** | `MACRO_BEAR` | `75%` | `+0.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,461.96 | ⚪ **CASH** | **-0.83%** | `MACRO_BEAR` | `72%` | `+20.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.52 | ⚪ **CASH** | **-3.37%** | `MACRO_BEAR` | `76%` | `+35.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 19:00:51 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,676.28 | ⚪ **CASH** | **-1.78%** | `MACRO_BEAR` | `75%` | `+0.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,458.51 | ⚪ **CASH** | **-0.84%** | `MACRO_BEAR` | `72%` | `+20.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.40 | ⚪ **CASH** | **-3.38%** | `MACRO_BEAR` | `76%` | `+35.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 18:45:45 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,713.43 | ⚪ **CASH** | **-1.81%** | `MACRO_BEAR` | `76%` | `-7.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,459.21 | ⚪ **CASH** | **-0.85%** | `MACRO_BEAR` | `73%` | `+9.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.45 | ⚪ **CASH** | **-3.39%** | `MACRO_BEAR` | `76%` | `+17.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 18:30:50 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,680.05 | ⚪ **CASH** | **-1.81%** | `MACRO_BEAR` | `76%` | `-7.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,458.60 | ⚪ **CASH** | **-0.85%** | `MACRO_BEAR` | `73%` | `+9.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.28 | ⚪ **CASH** | **-3.39%** | `MACRO_BEAR` | `76%` | `+17.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 18:15:38 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,838.88 | ⚪ **CASH** | **-1.80%** | `MACRO_BEAR` | `76%` | `-7.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,463.14 | ⚪ **CASH** | **-0.84%** | `MACRO_BEAR` | `72%` | `+9.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.55 | ⚪ **CASH** | **-3.38%** | `MACRO_BEAR` | `76%` | `+17.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 18:00:57 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,877.85 | ⚪ **CASH** | **-1.80%** | `MACRO_BEAR` | `76%` | `-7.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,463.56 | ⚪ **CASH** | **-0.84%** | `MACRO_BEAR` | `72%` | `+9.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.75 | ⚪ **CASH** | **-3.37%** | `MACRO_BEAR` | `76%` | `+17.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 17:45:47 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,888.09 | ⚪ **CASH** | **-1.85%** | `MACRO_BEAR` | `77%` | `-12.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,463.58 | ⚪ **CASH** | **-0.86%** | `MACRO_BEAR` | `74%` | `+7.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.80 | ⚪ **CASH** | **-3.40%** | `MACRO_BEAR` | `76%` | `+15.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 17:30:50 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,950.01 | ⚪ **CASH** | **-1.84%** | `MACRO_BEAR` | `77%` | `-12.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,465.11 | ⚪ **CASH** | **-0.85%** | `MACRO_BEAR` | `74%` | `+7.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.82 | ⚪ **CASH** | **-3.40%** | `MACRO_BEAR` | `76%` | `+15.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 17:15:43 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,854.10 | ⚪ **CASH** | **-1.85%** | `MACRO_BEAR` | `77%` | `-12.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,462.78 | ⚪ **CASH** | **-0.86%** | `MACRO_BEAR` | `74%` | `+7.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.83 | ⚪ **CASH** | **-3.40%** | `MACRO_BEAR` | `76%` | `+15.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 17:00:56 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,944.40 | ⚪ **CASH** | **-1.84%** | `MACRO_BEAR` | `77%` | `-12.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,465.97 | ⚪ **CASH** | **-0.85%** | `MACRO_BEAR` | `74%` | `+7.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.88 | ⚪ **CASH** | **-3.39%** | `MACRO_BEAR` | `76%` | `+15.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 16:45:53 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,111.54 | ⚪ **CASH** | **-1.89%** | `MACRO_BEAR` | `79%` | `-6.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,468.80 | ⚪ **CASH** | **-0.87%** | `MACRO_BEAR` | `77%` | `-11.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.95 | ⚪ **CASH** | **-3.42%** | `MACRO_BEAR` | `78%` | `+13.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-12 16:30:57 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $48,196.76 | ⚪ **CASH** | **-1.88%** | `MACRO_BEAR` | `79%` | `-6.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,471.31 | ⚪ **CASH** | **-0.87%** | `MACRO_BEAR` | `77%` | `-11.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $58.03 | ⚪ **CASH** | **-3.42%** | `MACRO_BEAR` | `78%` | `+13.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
