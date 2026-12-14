# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-14 19:15:48 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-14 19:15:48 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,698.47 | ⚪ **CASH** | **-1.34%** | `MACRO_BEAR` | `61%` | `+44.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,446.17 | ⚪ **CASH** | **-0.38%** | `MACRO_BEAR` | `62%` | `+77.0 bps` | Tendência neutra (-0.38% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.04 | ⚪ **CASH** | **-2.32%** | `MACRO_BEAR` | `61%` | `+38.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 19:01:01 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,740.78 | ⚪ **CASH** | **-1.34%** | `MACRO_BEAR` | `61%` | `+44.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,447.98 | ⚪ **CASH** | **-0.37%** | `MACRO_BEAR` | `62%` | `+77.0 bps` | Tendência neutra (-0.37% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.14 | ⚪ **CASH** | **-2.32%** | `MACRO_BEAR` | `61%` | `+38.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 18:46:03 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,735.76 | ⚪ **CASH** | **-1.31%** | `MACRO_BEAR` | `61%` | `+39.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,447.95 | ⚪ **CASH** | **-0.34%** | `MACRO_BEAR` | `62%` | `+76.8 bps` | Tendência neutra (-0.34% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.06 | ⚪ **CASH** | **-2.33%** | `MACRO_BEAR` | `61%` | `+45.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 18:30:54 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,662.39 | ⚪ **CASH** | **-1.32%** | `MACRO_BEAR` | `61%` | `+39.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,444.23 | ⚪ **CASH** | **-0.35%** | `MACRO_BEAR` | `62%` | `+76.8 bps` | Tendência neutra (-0.35% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.94 | ⚪ **CASH** | **-2.33%** | `MACRO_BEAR` | `60%` | `+45.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 18:15:41 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,505.38 | ⚪ **CASH** | **-1.33%** | `MACRO_BEAR` | `61%` | `+39.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,439.94 | ⚪ **CASH** | **-0.36%** | `MACRO_BEAR` | `62%` | `+76.8 bps` | Tendência neutra (-0.36% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.75 | ⚪ **CASH** | **-2.34%** | `MACRO_BEAR` | `60%` | `+45.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 18:00:49 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,558.64 | ⚪ **CASH** | **-1.32%** | `MACRO_BEAR` | `61%` | `+39.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,437.82 | ⚪ **CASH** | **-0.36%** | `MACRO_BEAR` | `62%` | `+76.8 bps` | Tendência neutra (-0.36% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.70 | ⚪ **CASH** | **-2.34%** | `MACRO_BEAR` | `60%` | `+45.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 17:45:52 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,773.64 | ⚪ **CASH** | **-1.27%** | `MACRO_BEAR` | `61%` | `+31.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,445.17 | ⚪ **CASH** | **-0.29%** | `MACRO_BEAR` | `62%` | `+64.8 bps` | Tendência neutra (-0.29% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.01 | ⚪ **CASH** | **-2.31%** | `MACRO_BEAR` | `60%` | `+76.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 17:30:52 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,680.53 | ⚪ **CASH** | **-1.28%** | `MACRO_BEAR` | `61%` | `+31.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,442.32 | ⚪ **CASH** | **-0.30%** | `MACRO_BEAR` | `62%` | `+64.8 bps` | Tendência neutra (-0.30% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.82 | ⚪ **CASH** | **-2.32%** | `MACRO_BEAR` | `60%` | `+76.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 17:15:48 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,700.41 | ⚪ **CASH** | **-1.28%** | `MACRO_BEAR` | `61%` | `+31.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,446.01 | ⚪ **CASH** | **-0.29%** | `MACRO_BEAR` | `62%` | `+64.8 bps` | Tendência neutra (-0.29% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.99 | ⚪ **CASH** | **-2.31%** | `MACRO_BEAR` | `60%` | `+76.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 17:00:58 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,831.72 | ⚪ **CASH** | **-1.27%** | `MACRO_BEAR` | `61%` | `+31.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,448.24 | ⚪ **CASH** | **-0.29%** | `MACRO_BEAR` | `62%` | `+64.8 bps` | Tendência neutra (-0.29% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.17 | ⚪ **CASH** | **-2.30%** | `MACRO_BEAR` | `60%` | `+76.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 16:45:50 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $46,745.60 | ⚪ **CASH** | **-1.25%** | `MACRO_BEAR` | `61%` | `+41.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,446.29 | ⚪ **CASH** | **-0.26%** | `MACRO_BEAR` | `62%` | `+45.0 bps` | Tendência neutra (-0.26% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.08 | ⚪ **CASH** | **-2.31%** | `MACRO_BEAR` | `60%` | `+82.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 16:31:03 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,038.62 | ⚪ **CASH** | **-1.24%** | `MACRO_BEAR` | `61%` | `+41.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,456.90 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `62%` | `+45.0 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.62 | ⚪ **CASH** | **-2.28%** | `MACRO_BEAR` | `60%` | `+82.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 16:15:46 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,159.26 | ⚪ **CASH** | **-1.23%** | `MACRO_BEAR` | `61%` | `+41.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,462.34 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `62%` | `+45.0 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.72 | ⚪ **CASH** | **-2.28%** | `MACRO_BEAR` | `60%` | `+82.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-14 16:01:00 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$990.59`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $47,008.89 | ⚪ **CASH** | **-1.24%** | `MACRO_BEAR` | `61%` | `+41.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,458.33 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `62%` | `+45.0 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $57.59 | ⚪ **CASH** | **-2.28%** | `MACRO_BEAR` | `60%` | `+82.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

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
