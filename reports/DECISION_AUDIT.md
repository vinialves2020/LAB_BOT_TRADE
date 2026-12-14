# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-14 15:45:49 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-14 15:45:49 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,130.62 | ⚪ **CASH** | **-1.22%** | `MACRO_BEAR` | `61%` | `+35.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,464.54 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `63%` | `+26.4 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.89 | ⚪ **CASH** | **-2.29%** | `MACRO_BEAR` | `62%` | `+78.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 15:30:42 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,152.59 | ⚪ **CASH** | **-1.22%** | `MACRO_BEAR` | `61%` | `+35.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,467.61 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `63%` | `+26.4 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.78 | ⚪ **CASH** | **-2.30%** | `MACRO_BEAR` | `62%` | `+78.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 15:15:41 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,879.22 | ⚪ **CASH** | **-1.23%** | `MACRO_BEAR` | `61%` | `+35.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,463.19 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `63%` | `+26.4 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.72 | ⚪ **CASH** | **-2.30%** | `MACRO_BEAR` | `62%` | `+78.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 15:01:01 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,735.48 | ⚪ **CASH** | **-1.24%** | `MACRO_BEAR` | `61%` | `+35.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,456.00 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `63%` | `+26.4 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.70 | ⚪ **CASH** | **-2.30%** | `MACRO_BEAR` | `62%` | `+78.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 14:45:52 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,781.26 | ⚪ **CASH** | **-1.20%** | `MACRO_BEAR` | `63%` | `+41.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,456.41 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `64%` | `+32.5 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.42 | ⚪ **CASH** | **-2.34%** | `MACRO_BEAR` | `62%` | `+58.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 14:30:48 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,905.78 | ⚪ **CASH** | **-1.19%** | `MACRO_BEAR` | `63%` | `+41.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,459.08 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `64%` | `+32.5 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.62 | ⚪ **CASH** | **-2.33%** | `MACRO_BEAR` | `62%` | `+58.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 14:15:51 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,874.02 | ⚪ **CASH** | **-1.20%** | `MACRO_BEAR` | `63%` | `+41.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,455.48 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `64%` | `+32.5 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.66 | ⚪ **CASH** | **-2.33%** | `MACRO_BEAR` | `62%` | `+58.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 14:00:57 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,863.00 | ⚪ **CASH** | **-1.20%** | `MACRO_BEAR` | `63%` | `+41.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,451.62 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `64%` | `+32.5 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.58 | ⚪ **CASH** | **-2.33%** | `MACRO_BEAR` | `62%` | `+58.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 13:45:53 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,941.80 | ⚪ **CASH** | **-1.17%** | `MACRO_BEAR` | `63%` | `+33.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,452.77 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `64%` | `+34.1 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.55 | ⚪ **CASH** | **-2.36%** | `MACRO_BEAR` | `62%` | `+55.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 13:30:58 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,970.64 | ⚪ **CASH** | **-1.17%** | `MACRO_BEAR` | `63%` | `+33.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,453.00 | ⚪ **CASH** | **-0.17%** | `MACRO_BEAR` | `64%` | `+34.1 bps` | Tendência neutra (-0.17% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.54 | ⚪ **CASH** | **-2.36%** | `MACRO_BEAR` | `62%` | `+55.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 13:15:53 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,784.67 | ⚪ **CASH** | **-1.18%** | `MACRO_BEAR` | `63%` | `+33.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,448.64 | ⚪ **CASH** | **-0.18%** | `MACRO_BEAR` | `64%` | `+34.1 bps` | Tendência neutra (-0.18% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.25 | ⚪ **CASH** | **-2.37%** | `MACRO_BEAR` | `62%` | `+55.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 13:00:58 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,861.07 | ⚪ **CASH** | **-1.17%** | `MACRO_BEAR` | `63%` | `+33.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,451.12 | ⚪ **CASH** | **-0.18%** | `MACRO_BEAR` | `64%` | `+34.1 bps` | Tendência neutra (-0.18% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.24 | ⚪ **CASH** | **-2.37%** | `MACRO_BEAR` | `62%` | `+55.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 12:45:45 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,807.12 | ⚪ **CASH** | **-1.15%** | `MACRO_BEAR` | `63%` | `+37.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,450.84 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `64%` | `+32.1 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.24 | ⚪ **CASH** | **-2.38%** | `MACRO_BEAR` | `63%` | `+59.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 12:30:51 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,877.35 | ⚪ **CASH** | **-1.14%** | `MACRO_BEAR` | `63%` | `+37.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,452.14 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `64%` | `+32.1 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.30 | ⚪ **CASH** | **-2.38%** | `MACRO_BEAR` | `63%` | `+59.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 12:15:48 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,814.19 | ⚪ **CASH** | **-1.15%** | `MACRO_BEAR` | `63%` | `+37.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,450.68 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `64%` | `+32.1 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.12 | ⚪ **CASH** | **-2.39%** | `MACRO_BEAR` | `63%` | `+59.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 12:01:02 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,848.05 | ⚪ **CASH** | **-1.14%** | `MACRO_BEAR` | `63%` | `+37.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,450.17 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `64%` | `+32.1 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.10 | ⚪ **CASH** | **-2.39%** | `MACRO_BEAR` | `63%` | `+59.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 11:45:49 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,846.19 | ⚪ **CASH** | **-1.11%** | `MACRO_BEAR` | `64%` | `+36.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,452.65 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `64%` | `+32.8 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.23 | ⚪ **CASH** | **-2.38%** | `MACRO_BEAR` | `63%` | `+53.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 11:30:44 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,929.05 | ⚪ **CASH** | **-1.11%** | `MACRO_BEAR` | `64%` | `+36.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,456.51 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `64%` | `+32.8 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.38 | ⚪ **CASH** | **-2.38%** | `MACRO_BEAR` | `63%` | `+53.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 11:15:49 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,902.38 | ⚪ **CASH** | **-1.11%** | `MACRO_BEAR` | `64%` | `+36.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,454.95 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `64%` | `+32.8 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.26 | ⚪ **CASH** | **-2.38%** | `MACRO_BEAR` | `63%` | `+53.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 11:00:57 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,856.58 | ⚪ **CASH** | **-1.11%** | `MACRO_BEAR` | `64%` | `+36.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,454.96 | ⚪ **CASH** | **-0.10%** | `MACRO_BEAR` | `64%` | `+32.8 bps` | Tendência neutra (-0.10% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.23 | ⚪ **CASH** | **-2.38%** | `MACRO_BEAR` | `63%` | `+53.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 10:45:45 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,967.88 | ⚪ **CASH** | **-1.08%** | `MACRO_BEAR` | `64%` | `+46.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,459.51 | ⚪ **CASH** | **-0.06%** | `MACRO_BEAR` | `64%` | `+37.4 bps` | Tendência neutra (-0.06% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.39 | ⚪ **CASH** | **-2.38%** | `MACRO_BEAR` | `63%` | `+52.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 10:30:46 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,864.25 | ⚪ **CASH** | **-1.08%** | `MACRO_BEAR` | `64%` | `+46.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,456.24 | ⚪ **CASH** | **-0.07%** | `MACRO_BEAR` | `64%` | `+37.4 bps` | Tendência neutra (-0.07% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.33 | ⚪ **CASH** | **-2.39%** | `MACRO_BEAR` | `63%` | `+52.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 10:15:51 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,892.49 | ⚪ **CASH** | **-1.08%** | `MACRO_BEAR` | `64%` | `+46.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,458.72 | ⚪ **CASH** | **-0.06%** | `MACRO_BEAR` | `64%` | `+37.4 bps` | Tendência neutra (-0.06% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.37 | ⚪ **CASH** | **-2.38%** | `MACRO_BEAR` | `63%` | `+52.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 10:01:02 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,892.27 | ⚪ **CASH** | **-1.08%** | `MACRO_BEAR` | `64%` | `+46.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,462.17 | ⚪ **CASH** | **-0.05%** | `MACRO_BEAR` | `64%` | `+37.4 bps` | Tendência neutra (-0.05% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.43 | ⚪ **CASH** | **-2.38%** | `MACRO_BEAR` | `63%` | `+52.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 09:45:42 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,844.57 | ⚪ **CASH** | **-1.05%** | `MACRO_BEAR` | `65%` | `+51.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,462.29 | ⚪ **CASH** | **-0.03%** | `MACRO_BEAR` | `65%` | `+20.5 bps` | Tendência neutra (-0.03% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.28 | ⚪ **CASH** | **-2.40%** | `MACRO_BEAR` | `63%` | `+43.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 09:30:55 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,868.63 | ⚪ **CASH** | **-1.05%** | `MACRO_BEAR` | `65%` | `+51.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,463.20 | ⚪ **CASH** | **-0.03%** | `MACRO_BEAR` | `65%` | `+20.5 bps` | Tendência neutra (-0.03% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.22 | ⚪ **CASH** | **-2.40%** | `MACRO_BEAR` | `63%` | `+43.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 09:15:46 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,023.49 | ⚪ **CASH** | **-1.04%** | `MACRO_BEAR` | `64%` | `+51.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,469.41 | ⚪ **CASH** | **-0.02%** | `MACRO_BEAR` | `65%` | `+20.5 bps` | Tendência neutra (-0.02% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.44 | ⚪ **CASH** | **-2.39%** | `MACRO_BEAR` | `63%` | `+43.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 09:00:53 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,976.20 | ⚪ **CASH** | **-1.04%** | `MACRO_BEAR` | `64%` | `+51.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,469.72 | ⚪ **CASH** | **-0.02%** | `MACRO_BEAR` | `65%` | `+20.5 bps` | Tendência neutra (-0.02% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.30 | ⚪ **CASH** | **-2.39%** | `MACRO_BEAR` | `63%` | `+43.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 08:45:51 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,956.59 | ⚪ **CASH** | **-1.02%** | `MACRO_BEAR` | `65%` | `+50.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,473.14 | ⚪ **CASH** | **-0.01%** | `MACRO_BEAR` | `65%` | `+27.7 bps` | Tendência neutra (-0.01% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.28 | ⚪ **CASH** | **-2.41%** | `MACRO_BEAR` | `64%` | `+61.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 08:30:54 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,110.41 | ⚪ **CASH** | **-1.01%** | `MACRO_BEAR` | `65%` | `+50.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,478.08 | ⚪ **CASH** | **-0.00%** | `MACRO_BEAR` | `65%` | `+27.7 bps` | Tendência neutra (-0.00% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.52 | ⚪ **CASH** | **-2.39%** | `MACRO_BEAR` | `63%` | `+61.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 08:15:42 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,313.38 | ⚪ **CASH** | **-0.99%** | `MACRO_BEAR` | `65%` | `+50.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,485.75 | ⚪ **CASH** | **+0.01%** | `MACRO_BEAR` | `64%` | `+27.7 bps` | Tendência neutra (+0.01% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.77 | ⚪ **CASH** | **-2.38%** | `MACRO_BEAR` | `63%` | `+61.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 08:00:56 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,337.98 | ⚪ **CASH** | **-0.99%** | `MACRO_BEAR` | `65%` | `+50.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,486.06 | ⚪ **CASH** | **+0.01%** | `MACRO_BEAR` | `64%` | `+27.7 bps` | Tendência neutra (+0.01% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.84 | ⚪ **CASH** | **-2.38%** | `MACRO_BEAR` | `63%` | `+61.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 07:45:39 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,353.30 | ⚪ **CASH** | **-0.98%** | `MACRO_BEAR` | `66%` | `+55.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,482.77 | ⚪ **CASH** | **-0.02%** | `MACRO_BEAR` | `65%` | `+26.7 bps` | Tendência neutra (-0.02% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.78 | ⚪ **CASH** | **-2.41%** | `MACRO_BEAR` | `64%` | `+33.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 07:30:54 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,294.17 | ⚪ **CASH** | **-0.99%** | `MACRO_BEAR` | `66%` | `+55.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,479.15 | ⚪ **CASH** | **-0.03%** | `MACRO_BEAR` | `65%` | `+26.7 bps` | Tendência neutra (-0.03% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.73 | ⚪ **CASH** | **-2.41%** | `MACRO_BEAR` | `64%` | `+33.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 07:15:48 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,528.83 | ⚪ **CASH** | **-0.97%** | `MACRO_BEAR` | `66%` | `+55.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,486.69 | ⚪ **CASH** | **-0.01%** | `MACRO_BEAR` | `65%` | `+26.7 bps` | Tendência neutra (-0.01% dentro do buffer ±0.80%) |
| **SOLUSDT** | $58.09 | ⚪ **CASH** | **-2.40%** | `MACRO_BEAR` | `64%` | `+33.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 07:00:59 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,413.15 | ⚪ **CASH** | **-0.98%** | `MACRO_BEAR` | `66%` | `+55.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,481.98 | ⚪ **CASH** | **-0.02%** | `MACRO_BEAR` | `65%` | `+26.7 bps` | Tendência neutra (-0.02% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.81 | ⚪ **CASH** | **-2.41%** | `MACRO_BEAR` | `64%` | `+33.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
