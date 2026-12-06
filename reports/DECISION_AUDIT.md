# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-06 00:15:50 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-06 00:15:50 UTC` | Patrimônio: **$1,004.85 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,256.16 | 🟠 **HOLD SHORT** | **-12.51%** | `MACRO_BEAR` | `110%` | `+239.8 bps` | Posição SHORT ativa há 66.0h (PnL: +23.48% · Stop ATR: $48,850.40 · MACRO_BEAR) |
| **ETHUSDT** | $1,337.24 | ⚪ **CASH** | **-8.51%** | `MACRO_BEAR` | `112%` | `+167.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.95 | ⚪ **CASH** | **-9.45%** | `MACRO_BEAR` | `113%` | `+157.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-06 00:00:58 UTC` | Patrimônio: **$1,005.33 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,103.75 | 🟠 **HOLD SHORT** | **-12.52%** | `MACRO_BEAR` | `110%` | `+239.8 bps` | Posição SHORT ativa há 65.8h (PnL: +23.75% · Stop ATR: $48,828.45 · MACRO_BEAR) |
| **ETHUSDT** | $1,329.40 | ⚪ **CASH** | **-8.53%** | `MACRO_BEAR` | `112%` | `+167.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.62 | ⚪ **CASH** | **-9.47%** | `MACRO_BEAR` | `112%` | `+157.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 23:45:44 UTC` | Patrimônio: **$1,005.93 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,913.69 | 🟠 **HOLD SHORT** | **-12.45%** | `MACRO_BEAR` | `110%` | `+231.1 bps` | Posição SHORT ativa há 65.5h (PnL: +24.09% · Stop ATR: $48,847.13 · MACRO_BEAR) |
| **ETHUSDT** | $1,324.80 | ⚪ **CASH** | **-8.44%** | `MACRO_BEAR` | `112%` | `+281.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.37 | ⚪ **CASH** | **-9.43%** | `MACRO_BEAR` | `112%` | `+226.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 23:30:55 UTC` | Patrimônio: **$1,006.55 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,715.63 | 🟠 **HOLD SHORT** | **-12.46%** | `MACRO_BEAR` | `110%` | `+231.1 bps` | Posição SHORT ativa há 65.3h (PnL: +24.44% · Stop ATR: $48,847.13 · MACRO_BEAR) |
| **ETHUSDT** | $1,319.48 | ⚪ **CASH** | **-8.45%** | `MACRO_BEAR` | `112%` | `+281.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.14 | ⚪ **CASH** | **-9.44%** | `MACRO_BEAR` | `112%` | `+226.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 23:15:45 UTC` | Patrimônio: **$1,006.01 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,886.82 | 🟠 **HOLD SHORT** | **-12.45%** | `MACRO_BEAR` | `110%` | `+231.1 bps` | Posição SHORT ativa há 65.0h (PnL: +24.13% · Stop ATR: $48,833.33 · MACRO_BEAR) |
| **ETHUSDT** | $1,323.57 | ⚪ **CASH** | **-8.44%** | `MACRO_BEAR` | `112%` | `+281.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.16 | ⚪ **CASH** | **-9.44%** | `MACRO_BEAR` | `112%` | `+226.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 23:00:54 UTC` | Patrimônio: **$1,006.38 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,770.98 | 🟠 **HOLD SHORT** | **-12.46%** | `MACRO_BEAR` | `110%` | `+231.1 bps` | Posição SHORT ativa há 64.8h (PnL: +24.34% · Stop ATR: $48,816.67 · MACRO_BEAR) |
| **ETHUSDT** | $1,315.81 | ⚪ **CASH** | **-8.45%** | `MACRO_BEAR` | `112%` | `+281.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $55.98 | ⚪ **CASH** | **-9.45%** | `MACRO_BEAR` | `112%` | `+226.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 22:45:50 UTC` | Patrimônio: **$1,004.26 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,443.69 | 🟠 **HOLD SHORT** | **-12.32%** | `MACRO_BEAR` | `109%` | `+232.2 bps` | Posição SHORT ativa há 64.5h (PnL: +23.15% · Stop ATR: $48,789.63 · MACRO_BEAR) |
| **ETHUSDT** | $1,333.75 | ⚪ **CASH** | **-8.29%** | `MACRO_BEAR` | `111%` | `+252.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.65 | ⚪ **CASH** | **-9.35%** | `MACRO_BEAR` | `112%` | `+302.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 22:30:55 UTC` | Patrimônio: **$1,003.32 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,740.49 | 🟠 **HOLD SHORT** | **-12.30%** | `MACRO_BEAR` | `109%` | `+232.2 bps` | Posição SHORT ativa há 64.3h (PnL: +22.62% · Stop ATR: $48,773.69 · MACRO_BEAR) |
| **ETHUSDT** | $1,343.20 | ⚪ **CASH** | **-8.28%** | `MACRO_BEAR` | `111%` | `+252.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.04 | ⚪ **CASH** | **-9.33%** | `MACRO_BEAR` | `112%` | `+302.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 22:15:51 UTC` | Patrimônio: **$1,003.49 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,688.98 | 🟠 **HOLD SHORT** | **-12.30%** | `MACRO_BEAR` | `109%` | `+232.2 bps` | Posição SHORT ativa há 64.0h (PnL: +22.72% · Stop ATR: $48,767.03 · MACRO_BEAR) |
| **ETHUSDT** | $1,342.83 | ⚪ **CASH** | **-8.28%** | `MACRO_BEAR` | `111%` | `+252.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.02 | ⚪ **CASH** | **-9.33%** | `MACRO_BEAR` | `112%` | `+302.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 22:00:47 UTC` | Patrimônio: **$1,003.43 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,707.65 | 🟠 **HOLD SHORT** | **-12.30%** | `MACRO_BEAR` | `109%` | `+232.2 bps` | Posição SHORT ativa há 63.8h (PnL: +22.68% · Stop ATR: $48,742.33 · MACRO_BEAR) |
| **ETHUSDT** | $1,341.32 | ⚪ **CASH** | **-8.28%** | `MACRO_BEAR` | `111%` | `+252.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.27 | ⚪ **CASH** | **-9.32%** | `MACRO_BEAR` | `112%` | `+302.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 21:45:49 UTC` | Patrimônio: **$1,003.20 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,779.41 | 🟠 **HOLD SHORT** | **-12.23%** | `MACRO_BEAR` | `109%` | `+232.5 bps` | Posição SHORT ativa há 63.5h (PnL: +22.56% · Stop ATR: $48,759.30 · MACRO_BEAR) |
| **ETHUSDT** | $1,341.55 | ⚪ **CASH** | **-8.18%** | `MACRO_BEAR` | `111%` | `+309.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.37 | ⚪ **CASH** | **-9.28%** | `MACRO_BEAR` | `112%` | `+236.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 21:30:55 UTC` | Patrimônio: **$1,003.76 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,601.19 | 🟠 **HOLD SHORT** | **-12.24%** | `MACRO_BEAR` | `109%` | `+232.5 bps` | Posição SHORT ativa há 63.3h (PnL: +22.87% · Stop ATR: $48,740.01 · MACRO_BEAR) |
| **ETHUSDT** | $1,336.90 | ⚪ **CASH** | **-8.19%** | `MACRO_BEAR` | `111%` | `+309.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.92 | ⚪ **CASH** | **-9.30%** | `MACRO_BEAR` | `111%` | `+236.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 21:15:41 UTC` | Patrimônio: **$1,004.47 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,375.58 | 🟠 **HOLD SHORT** | **-12.25%** | `MACRO_BEAR` | `109%` | `+232.5 bps` | Posição SHORT ativa há 63.0h (PnL: +23.27% · Stop ATR: $48,729.40 · MACRO_BEAR) |
| **ETHUSDT** | $1,329.93 | ⚪ **CASH** | **-8.20%** | `MACRO_BEAR` | `111%` | `+309.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.70 | ⚪ **CASH** | **-9.31%** | `MACRO_BEAR` | `111%` | `+236.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 21:00:52 UTC` | Patrimônio: **$1,004.87 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,248.36 | 🟠 **HOLD SHORT** | **-12.26%** | `MACRO_BEAR` | `109%` | `+232.5 bps` | Posição SHORT ativa há 62.8h (PnL: +23.49% · Stop ATR: $48,705.87 · MACRO_BEAR) |
| **ETHUSDT** | $1,320.77 | ⚪ **CASH** | **-8.22%** | `MACRO_BEAR` | `111%` | `+309.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.60 | ⚪ **CASH** | **-9.31%** | `MACRO_BEAR` | `111%` | `+236.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 20:45:49 UTC` | Patrimônio: **$1,005.24 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,133.66 | 🟠 **HOLD SHORT** | **-12.17%** | `MACRO_BEAR` | `109%` | `+255.8 bps` | Posição SHORT ativa há 62.5h (PnL: +23.70% · Stop ATR: $48,749.83 · MACRO_BEAR) |
| **ETHUSDT** | $1,314.98 | ⚪ **CASH** | **-8.08%** | `MACRO_BEAR` | `110%` | `+378.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.14 | ⚪ **CASH** | **-9.26%** | `MACRO_BEAR` | `111%` | `+296.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 20:30:49 UTC` | Patrimônio: **$1,004.77 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,282.94 | 🟠 **HOLD SHORT** | **-12.16%** | `MACRO_BEAR` | `109%` | `+255.8 bps` | Posição SHORT ativa há 62.3h (PnL: +23.43% · Stop ATR: $48,746.21 · MACRO_BEAR) |
| **ETHUSDT** | $1,319.20 | ⚪ **CASH** | **-8.08%** | `MACRO_BEAR` | `110%` | `+378.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.54 | ⚪ **CASH** | **-9.25%** | `MACRO_BEAR` | `111%` | `+296.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 20:15:44 UTC` | Patrimônio: **$1,004.78 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,278.51 | 🟠 **HOLD SHORT** | **-12.16%** | `MACRO_BEAR` | `109%` | `+255.8 bps` | Posição SHORT ativa há 62.0h (PnL: +23.44% · Stop ATR: $48,742.14 · MACRO_BEAR) |
| **ETHUSDT** | $1,315.65 | ⚪ **CASH** | **-8.08%** | `MACRO_BEAR` | `110%` | `+378.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.45 | ⚪ **CASH** | **-9.25%** | `MACRO_BEAR` | `111%` | `+296.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 20:00:55 UTC` | Patrimônio: **$1,004.86 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,253.63 | 🟠 **HOLD SHORT** | **-12.16%** | `MACRO_BEAR` | `109%` | `+255.8 bps` | Posição SHORT ativa há 61.8h (PnL: +23.49% · Stop ATR: $48,719.82 · MACRO_BEAR) |
| **ETHUSDT** | $1,314.65 | ⚪ **CASH** | **-8.08%** | `MACRO_BEAR` | `110%` | `+378.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.31 | ⚪ **CASH** | **-9.26%** | `MACRO_BEAR` | `111%` | `+296.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 19:45:48 UTC` | Patrimônio: **$1,005.73 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,977.58 | 🟠 **HOLD SHORT** | **-12.06%** | `MACRO_BEAR` | `109%` | `+267.9 bps` | Posição SHORT ativa há 61.5h (PnL: +23.97% · Stop ATR: $48,729.54 · MACRO_BEAR) |
| **ETHUSDT** | $1,307.10 | ⚪ **CASH** | **-7.93%** | `MACRO_BEAR` | `111%` | `+394.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $55.75 | ⚪ **CASH** | **-9.19%** | `MACRO_BEAR` | `111%` | `+291.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 19:30:53 UTC` | Patrimônio: **$1,004.79 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,274.41 | 🟠 **HOLD SHORT** | **-12.04%** | `MACRO_BEAR` | `109%` | `+267.9 bps` | Posição SHORT ativa há 61.3h (PnL: +23.45% · Stop ATR: $48,701.53 · MACRO_BEAR) |
| **ETHUSDT** | $1,315.32 | ⚪ **CASH** | **-7.91%** | `MACRO_BEAR` | `110%` | `+394.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $55.68 | ⚪ **CASH** | **-9.19%** | `MACRO_BEAR` | `111%` | `+291.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 19:15:39 UTC` | Patrimônio: **$1,004.15 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,478.00 | 🟠 **HOLD SHORT** | **-12.03%** | `MACRO_BEAR` | `109%` | `+267.9 bps` | Posição SHORT ativa há 61.0h (PnL: +23.09% · Stop ATR: $48,693.86 · MACRO_BEAR) |
| **ETHUSDT** | $1,329.45 | ⚪ **CASH** | **-7.89%** | `MACRO_BEAR` | `110%` | `+394.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.07 | ⚪ **CASH** | **-9.17%** | `MACRO_BEAR` | `111%` | `+291.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 19:00:45 UTC` | Patrimônio: **$1,004.01 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,524.33 | 🟠 **HOLD SHORT** | **-12.03%** | `MACRO_BEAR` | `109%` | `+267.9 bps` | Posição SHORT ativa há 60.8h (PnL: +23.01% · Stop ATR: $48,669.47 · MACRO_BEAR) |
| **ETHUSDT** | $1,329.21 | ⚪ **CASH** | **-7.89%** | `MACRO_BEAR` | `110%` | `+394.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.06 | ⚪ **CASH** | **-9.17%** | `MACRO_BEAR` | `111%` | `+291.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 18:45:50 UTC` | Patrimônio: **$1,004.21 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,459.93 | 🟠 **HOLD SHORT** | **-11.93%** | `MACRO_BEAR` | `109%` | `+281.0 bps` | Posição SHORT ativa há 60.5h (PnL: +23.12% · Stop ATR: $48,699.16 · MACRO_BEAR) |
| **ETHUSDT** | $1,323.75 | ⚪ **CASH** | **-7.75%** | `MACRO_BEAR` | `111%` | `+354.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.06 | ⚪ **CASH** | **-9.07%** | `MACRO_BEAR` | `111%` | `+365.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 18:30:49 UTC` | Patrimônio: **$1,002.69 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,940.81 | 🟠 **HOLD SHORT** | **-11.91%** | `MACRO_BEAR` | `108%` | `+281.0 bps` | Posição SHORT ativa há 60.3h (PnL: +22.27% · Stop ATR: $48,654.01 · MACRO_BEAR) |
| **ETHUSDT** | $1,333.90 | ⚪ **CASH** | **-7.73%** | `MACRO_BEAR` | `110%` | `+354.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.64 | ⚪ **CASH** | **-9.04%** | `MACRO_BEAR` | `111%` | `+365.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 18:15:35 UTC` | Patrimônio: **$1,001.41 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,348.89 | 🟠 **HOLD SHORT** | **-11.88%** | `MACRO_BEAR` | `108%` | `+281.0 bps` | Posição SHORT ativa há 60.0h (PnL: +21.55% · Stop ATR: $48,629.49 · MACRO_BEAR) |
| **ETHUSDT** | $1,347.79 | ⚪ **CASH** | **-7.70%** | `MACRO_BEAR` | `109%` | `+354.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.99 | ⚪ **CASH** | **-9.03%** | `MACRO_BEAR` | `111%` | `+365.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 18:00:49 UTC` | Patrimônio: **$1,001.30 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,382.20 | 🟠 **HOLD SHORT** | **-11.88%** | `MACRO_BEAR` | `108%` | `+281.0 bps` | Posição SHORT ativa há 59.8h (PnL: +21.49% · Stop ATR: $48,597.64 · MACRO_BEAR) |
| **ETHUSDT** | $1,354.28 | ⚪ **CASH** | **-7.69%** | `MACRO_BEAR` | `109%` | `+354.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.94 | ⚪ **CASH** | **-9.03%** | `MACRO_BEAR` | `111%` | `+365.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 17:45:39 UTC` | Patrimônio: **$1,000.26 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,714.41 | 🟠 **HOLD SHORT** | **-11.80%** | `MACRO_BEAR` | `109%` | `+295.2 bps` | Posição SHORT ativa há 59.5h (PnL: +20.90% · Stop ATR: $48,611.40 · MACRO_BEAR) |
| **ETHUSDT** | $1,368.36 | ⚪ **CASH** | **-7.55%** | `MACRO_BEAR` | `111%` | `+455.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $57.14 | ⚪ **CASH** | **-8.94%** | `MACRO_BEAR` | `111%` | `+387.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 17:30:49 UTC` | Patrimônio: **$1,002.09 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,133.16 | 🟠 **HOLD SHORT** | **-11.83%** | `MACRO_BEAR` | `107%` | `+295.2 bps` | Posição SHORT ativa há 59.3h (PnL: +21.93% · Stop ATR: $48,602.99 · MACRO_BEAR) |
| **ETHUSDT** | $1,349.50 | ⚪ **CASH** | **-7.59%** | `MACRO_BEAR` | `108%` | `+455.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $56.56 | ⚪ **CASH** | **-8.97%** | `MACRO_BEAR` | `110%` | `+387.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 17:15:49 UTC` | Patrimônio: **$1,005.43 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,070.74 | 🟠 **HOLD SHORT** | **-11.89%** | `MACRO_BEAR` | `106%` | `+295.2 bps` | Posição SHORT ativa há 59.0h (PnL: +23.81% · Stop ATR: $48,483.66 · MACRO_BEAR) |
| **ETHUSDT** | $1,308.01 | ⚪ **CASH** | **-7.67%** | `MACRO_BEAR` | `106%` | `+455.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $55.22 | ⚪ **CASH** | **-9.03%** | `MACRO_BEAR` | `110%` | `+387.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 17:00:56 UTC` | Patrimônio: **$1,004.29 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,434.58 | 🟠 **HOLD SHORT** | **-11.87%** | `MACRO_BEAR` | `106%` | `+295.2 bps` | Posição SHORT ativa há 58.8h (PnL: +23.17% · Stop ATR: $48,462.11 · MACRO_BEAR) |
| **ETHUSDT** | $1,316.48 | ⚪ **CASH** | **-7.65%** | `MACRO_BEAR` | `106%` | `+455.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $55.75 | ⚪ **CASH** | **-9.00%** | `MACRO_BEAR` | `109%` | `+387.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 16:45:44 UTC` | Patrimônio: **$1,006.04 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,877.60 | 🟠 **HOLD SHORT** | **-11.77%** | `MACRO_BEAR` | `105%` | `+315.5 bps` | Posição SHORT ativa há 58.5h (PnL: +24.15% · Stop ATR: $48,462.31 · MACRO_BEAR) |
| **ETHUSDT** | $1,297.40 | ⚪ **CASH** | **-7.49%** | `MACRO_BEAR` | `105%` | `+443.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $55.00 | ⚪ **CASH** | **-8.90%** | `MACRO_BEAR` | `108%` | `+420.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 16:30:43 UTC` | Patrimônio: **$1,007.33 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,468.85 | 🟠 **HOLD SHORT** | **-11.79%** | `MACRO_BEAR` | `104%` | `+315.5 bps` | Posição SHORT ativa há 58.2h (PnL: +24.87% · Stop ATR: $48,418.25 · MACRO_BEAR) |
| **ETHUSDT** | $1,287.42 | ⚪ **CASH** | **-7.51%** | `MACRO_BEAR` | `105%` | `+443.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $54.24 | ⚪ **CASH** | **-8.93%** | `MACRO_BEAR` | `107%` | `+420.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 16:15:48 UTC` | Patrimônio: **$1,007.08 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,547.77 | 🟠 **HOLD SHORT** | **-11.79%** | `MACRO_BEAR` | `105%` | `+315.5 bps` | Posição SHORT ativa há 58.0h (PnL: +24.73% · Stop ATR: $48,412.45 · MACRO_BEAR) |
| **ETHUSDT** | $1,295.54 | ⚪ **CASH** | **-7.49%** | `MACRO_BEAR` | `105%` | `+443.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $54.41 | ⚪ **CASH** | **-8.92%** | `MACRO_BEAR` | `107%` | `+420.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 16:00:45 UTC` | Patrimônio: **$1,007.99 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,259.25 | 🟠 **HOLD SHORT** | **-11.80%** | `MACRO_BEAR` | `104%` | `+315.5 bps` | Posição SHORT ativa há 57.8h (PnL: +25.24% · Stop ATR: $48,378.32 · MACRO_BEAR) |
| **ETHUSDT** | $1,287.40 | ⚪ **CASH** | **-7.51%** | `MACRO_BEAR` | `105%` | `+443.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $54.11 | ⚪ **CASH** | **-8.94%** | `MACRO_BEAR` | `107%` | `+420.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 15:45:36 UTC` | Patrimônio: **$1,006.31 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,793.48 | 🟠 **HOLD SHORT** | **-11.57%** | `MACRO_BEAR` | `104%` | `+293.5 bps` | Posição SHORT ativa há 57.5h (PnL: +24.30% · Stop ATR: $48,389.04 · MACRO_BEAR) |
| **ETHUSDT** | $1,305.16 | ⚪ **CASH** | **-7.21%** | `MACRO_BEAR` | `105%` | `+447.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $54.95 | ⚪ **CASH** | **-8.68%** | `MACRO_BEAR` | `106%` | `+403.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-05 15:30:54 UTC` | Patrimônio: **$1,005.68 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,993.64 | 🟠 **HOLD SHORT** | **-11.56%** | `MACRO_BEAR` | `104%` | `+293.5 bps` | Posição SHORT ativa há 57.3h (PnL: +23.95% · Stop ATR: $48,388.36 · MACRO_BEAR) |
| **ETHUSDT** | $1,310.91 | ⚪ **CASH** | **-7.20%** | `MACRO_BEAR` | `105%` | `+447.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $55.23 | ⚪ **CASH** | **-8.66%** | `MACRO_BEAR` | `106%` | `+403.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
