# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-17 00:15:54 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-17 00:15:54 UTC` | Patrimônio: **$991.70 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,009.09 | ⚪ **CASH** | **-3.85%** | `MACRO_BEAR` | `61%` | `+32.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,359.08 | 🟠 **HOLD SHORT** | **-3.25%** | `MACRO_BEAR` | `64%` | `+20.4 bps` | Posição SHORT ativa há 49.3h (PnL: +1.01% · Stop ATR: $1,398.90 · MACRO_BEAR) |
| **SOLUSDT** | $54.15 | ⚪ **CASH** | **-3.47%** | `MACRO_BEAR` | `60%` | `-5.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-17 00:00:56 UTC` | Patrimônio: **$991.52 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,063.42 | ⚪ **CASH** | **-3.84%** | `MACRO_BEAR` | `61%` | `+32.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,361.11 | 🟠 **HOLD SHORT** | **-3.24%** | `MACRO_BEAR` | `64%` | `+20.4 bps` | Posição SHORT ativa há 49.0h (PnL: +0.87% · Stop ATR: $1,398.65 · MACRO_BEAR) |
| **SOLUSDT** | $54.21 | ⚪ **CASH** | **-3.46%** | `MACRO_BEAR` | `60%` | `-5.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 23:45:45 UTC` | Patrimônio: **$991.94 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,990.17 | ⚪ **CASH** | **-3.86%** | `MACRO_BEAR` | `61%` | `+55.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,356.23 | 🟠 **HOLD SHORT** | **-3.25%** | `MACRO_BEAR` | `64%` | `+62.9 bps` | Posição SHORT ativa há 48.7h (PnL: +1.22% · Stop ATR: $1,399.71 · MACRO_BEAR) |
| **SOLUSDT** | $54.21 | ⚪ **CASH** | **-3.45%** | `MACRO_BEAR` | `61%` | `+19.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 23:30:43 UTC` | Patrimônio: **$991.95 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,002.73 | ⚪ **CASH** | **-3.85%** | `MACRO_BEAR` | `61%` | `+55.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,356.20 | 🟠 **HOLD SHORT** | **-3.25%** | `MACRO_BEAR` | `64%` | `+62.9 bps` | Posição SHORT ativa há 48.5h (PnL: +1.22% · Stop ATR: $1,399.59 · MACRO_BEAR) |
| **SOLUSDT** | $54.23 | ⚪ **CASH** | **-3.45%** | `MACRO_BEAR` | `61%` | `+19.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 23:15:51 UTC` | Patrimônio: **$992.03 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,941.07 | ⚪ **CASH** | **-3.86%** | `MACRO_BEAR` | `61%` | `+55.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,355.21 | 🟠 **HOLD SHORT** | **-3.25%** | `MACRO_BEAR` | `64%` | `+62.9 bps` | Posição SHORT ativa há 48.2h (PnL: +1.30% · Stop ATR: $1,399.38 · MACRO_BEAR) |
| **SOLUSDT** | $54.35 | ⚪ **CASH** | **-3.44%** | `MACRO_BEAR` | `61%` | `+19.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 23:00:45 UTC` | Patrimônio: **$991.97 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,920.63 | ⚪ **CASH** | **-3.86%** | `MACRO_BEAR` | `61%` | `+55.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,355.90 | 🟠 **HOLD SHORT** | **-3.25%** | `MACRO_BEAR` | `64%` | `+62.9 bps` | Posição SHORT ativa há 48.0h (PnL: +1.25% · Stop ATR: $1,399.20 · MACRO_BEAR) |
| **SOLUSDT** | $54.39 | ⚪ **CASH** | **-3.44%** | `MACRO_BEAR` | `61%` | `+19.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 22:45:48 UTC` | Patrimônio: **$991.78 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,074.20 | ⚪ **CASH** | **-3.85%** | `MACRO_BEAR` | `61%` | `+71.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,358.11 | 🟠 **HOLD SHORT** | **-3.23%** | `MACRO_BEAR` | `64%` | `+52.8 bps` | Posição SHORT ativa há 47.7h (PnL: +1.09% · Stop ATR: $1,400.07 · MACRO_BEAR) |
| **SOLUSDT** | $54.44 | ⚪ **CASH** | **-3.43%** | `MACRO_BEAR` | `61%` | `+37.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 22:30:42 UTC` | Patrimônio: **$992.06 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,156.23 | ⚪ **CASH** | **-3.84%** | `MACRO_BEAR` | `61%` | `+71.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,354.82 | 🟠 **HOLD SHORT** | **-3.23%** | `MACRO_BEAR` | `64%` | `+52.8 bps` | Posição SHORT ativa há 47.5h (PnL: +1.32% · Stop ATR: $1,399.58 · MACRO_BEAR) |
| **SOLUSDT** | $54.38 | ⚪ **CASH** | **-3.44%** | `MACRO_BEAR` | `61%` | `+37.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 22:15:53 UTC` | Patrimônio: **$992.11 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,098.96 | ⚪ **CASH** | **-3.85%** | `MACRO_BEAR` | `61%` | `+71.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,354.31 | 🟠 **HOLD SHORT** | **-3.24%** | `MACRO_BEAR` | `64%` | `+52.8 bps` | Posição SHORT ativa há 47.2h (PnL: +1.36% · Stop ATR: $1,399.57 · MACRO_BEAR) |
| **SOLUSDT** | $54.30 | ⚪ **CASH** | **-3.44%** | `MACRO_BEAR` | `61%` | `+37.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 22:00:51 UTC` | Patrimônio: **$992.33 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,002.71 | ⚪ **CASH** | **-3.85%** | `MACRO_BEAR` | `61%` | `+71.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,351.73 | 🟠 **HOLD SHORT** | **-3.24%** | `MACRO_BEAR` | `64%` | `+52.8 bps` | Posição SHORT ativa há 47.0h (PnL: +1.55% · Stop ATR: $1,399.25 · MACRO_BEAR) |
| **SOLUSDT** | $54.08 | ⚪ **CASH** | **-3.45%** | `MACRO_BEAR` | `60%` | `+37.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 21:45:53 UTC` | Patrimônio: **$992.34 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,040.21 | ⚪ **CASH** | **-3.85%** | `MACRO_BEAR` | `62%` | `+57.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,351.61 | 🟠 **HOLD SHORT** | **-3.21%** | `MACRO_BEAR` | `64%` | `+56.8 bps` | Posição SHORT ativa há 46.7h (PnL: +1.56% · Stop ATR: $1,400.13 · MACRO_BEAR) |
| **SOLUSDT** | $54.13 | ⚪ **CASH** | **-3.42%** | `MACRO_BEAR` | `61%` | `+28.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 21:30:56 UTC` | Patrimônio: **$992.32 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,962.55 | ⚪ **CASH** | **-3.86%** | `MACRO_BEAR` | `62%` | `+57.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,351.85 | 🟠 **HOLD SHORT** | **-3.21%** | `MACRO_BEAR` | `64%` | `+56.8 bps` | Posição SHORT ativa há 46.5h (PnL: +1.54% · Stop ATR: $1,400.13 · MACRO_BEAR) |
| **SOLUSDT** | $54.04 | ⚪ **CASH** | **-3.43%** | `MACRO_BEAR` | `61%` | `+28.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 21:15:37 UTC` | Patrimônio: **$992.54 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,817.39 | ⚪ **CASH** | **-3.87%** | `MACRO_BEAR` | `61%` | `+57.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,349.23 | 🟠 **HOLD SHORT** | **-3.22%** | `MACRO_BEAR` | `64%` | `+56.8 bps` | Posição SHORT ativa há 46.2h (PnL: +1.73% · Stop ATR: $1,399.91 · MACRO_BEAR) |
| **SOLUSDT** | $53.86 | ⚪ **CASH** | **-3.44%** | `MACRO_BEAR` | `61%` | `+28.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 21:00:52 UTC` | Patrimônio: **$992.33 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,777.91 | ⚪ **CASH** | **-3.87%** | `MACRO_BEAR` | `61%` | `+57.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,351.77 | 🟠 **HOLD SHORT** | **-3.21%** | `MACRO_BEAR` | `64%` | `+56.8 bps` | Posição SHORT ativa há 46.0h (PnL: +1.55% · Stop ATR: $1,399.69 · MACRO_BEAR) |
| **SOLUSDT** | $53.88 | ⚪ **CASH** | **-3.44%** | `MACRO_BEAR` | `61%` | `+28.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 20:46:04 UTC` | Patrimônio: **$992.24 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,815.69 | ⚪ **CASH** | **-3.85%** | `MACRO_BEAR` | `61%` | `+46.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,352.79 | 🟠 **HOLD SHORT** | **-3.18%** | `MACRO_BEAR` | `64%` | `+74.3 bps` | Posição SHORT ativa há 45.8h (PnL: +1.47% · Stop ATR: $1,400.02 · MACRO_BEAR) |
| **SOLUSDT** | $54.00 | ⚪ **CASH** | **-3.39%** | `MACRO_BEAR` | `61%` | `+33.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 20:30:47 UTC` | Patrimônio: **$992.08 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,855.21 | ⚪ **CASH** | **-3.85%** | `MACRO_BEAR` | `61%` | `+46.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,354.59 | 🟠 **HOLD SHORT** | **-3.18%** | `MACRO_BEAR` | `64%` | `+74.3 bps` | Posição SHORT ativa há 45.5h (PnL: +1.34% · Stop ATR: $1,399.88 · MACRO_BEAR) |
| **SOLUSDT** | $53.93 | ⚪ **CASH** | **-3.40%** | `MACRO_BEAR` | `61%` | `+33.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 20:16:06 UTC` | Patrimônio: **$992.25 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,738.88 | ⚪ **CASH** | **-3.86%** | `MACRO_BEAR` | `61%` | `+46.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,352.62 | 🟠 **HOLD SHORT** | **-3.19%** | `MACRO_BEAR` | `64%` | `+74.3 bps` | Posição SHORT ativa há 45.3h (PnL: +1.49% · Stop ATR: $1,399.88 · MACRO_BEAR) |
| **SOLUSDT** | $53.90 | ⚪ **CASH** | **-3.40%** | `MACRO_BEAR` | `61%` | `+33.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 20:01:01 UTC` | Patrimônio: **$992.24 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,805.19 | ⚪ **CASH** | **-3.86%** | `MACRO_BEAR` | `61%` | `+46.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,352.75 | 🟠 **HOLD SHORT** | **-3.18%** | `MACRO_BEAR` | `64%` | `+74.3 bps` | Posição SHORT ativa há 45.0h (PnL: +1.48% · Stop ATR: $1,399.53 · MACRO_BEAR) |
| **SOLUSDT** | $53.82 | ⚪ **CASH** | **-3.40%** | `MACRO_BEAR` | `61%` | `+33.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 19:45:41 UTC` | Patrimônio: **$992.72 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,651.74 | ⚪ **CASH** | **-3.85%** | `MACRO_BEAR` | `61%` | `+31.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,347.17 | 🟠 **HOLD SHORT** | **-3.16%** | `MACRO_BEAR` | `64%` | `+53.4 bps` | Posição SHORT ativa há 44.7h (PnL: +1.88% · Stop ATR: $1,399.44 · MACRO_BEAR) |
| **SOLUSDT** | $53.64 | ⚪ **CASH** | **-3.37%** | `MACRO_BEAR` | `61%` | `+60.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 19:30:59 UTC` | Patrimônio: **$992.82 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,580.45 | ⚪ **CASH** | **-3.85%** | `MACRO_BEAR` | `61%` | `+31.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,345.96 | 🟠 **HOLD SHORT** | **-3.17%** | `MACRO_BEAR` | `64%` | `+53.4 bps` | Posição SHORT ativa há 44.5h (PnL: +1.97% · Stop ATR: $1,399.43 · MACRO_BEAR) |
| **SOLUSDT** | $53.89 | ⚪ **CASH** | **-3.36%** | `MACRO_BEAR` | `61%` | `+60.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 19:15:48 UTC` | Patrimônio: **$992.91 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,592.93 | ⚪ **CASH** | **-3.85%** | `MACRO_BEAR` | `61%` | `+31.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,344.96 | 🟠 **HOLD SHORT** | **-3.17%** | `MACRO_BEAR` | `64%` | `+53.4 bps` | Posição SHORT ativa há 44.2h (PnL: +2.04% · Stop ATR: $1,399.43 · MACRO_BEAR) |
| **SOLUSDT** | $53.97 | ⚪ **CASH** | **-3.35%** | `MACRO_BEAR` | `61%` | `+60.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 19:00:51 UTC` | Patrimônio: **$993.05 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,428.23 | ⚪ **CASH** | **-3.86%** | `MACRO_BEAR` | `61%` | `+31.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,343.35 | 🟠 **HOLD SHORT** | **-3.17%** | `MACRO_BEAR` | `64%` | `+53.4 bps` | Posição SHORT ativa há 44.0h (PnL: +2.16% · Stop ATR: $1,399.06 · MACRO_BEAR) |
| **SOLUSDT** | $54.03 | ⚪ **CASH** | **-3.35%** | `MACRO_BEAR` | `61%` | `+60.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 18:45:48 UTC` | Patrimônio: **$994.41 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,010.86 | ⚪ **CASH** | **-3.85%** | `MACRO_BEAR` | `62%` | `+76.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,327.44 | 🟠 **HOLD SHORT** | **-3.15%** | `MACRO_BEAR` | `63%` | `+49.0 bps` | Posição SHORT ativa há 43.7h (PnL: +3.32% · Stop ATR: $1,397.69 · MACRO_BEAR) |
| **SOLUSDT** | $53.54 | ⚪ **CASH** | **-3.34%** | `MACRO_BEAR` | `60%` | `+3.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 18:30:44 UTC` | Patrimônio: **$994.85 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,727.17 | ⚪ **CASH** | **-3.86%** | `MACRO_BEAR` | `61%` | `+76.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,322.38 | 🟠 **HOLD SHORT** | **-3.16%** | `MACRO_BEAR` | `63%` | `+49.0 bps` | Posição SHORT ativa há 43.5h (PnL: +3.69% · Stop ATR: $1,397.33 · MACRO_BEAR) |
| **SOLUSDT** | $53.21 | ⚪ **CASH** | **-3.35%** | `MACRO_BEAR` | `60%` | `+3.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 18:15:54 UTC` | Patrimônio: **$995.50 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,590.80 | ⚪ **CASH** | **-3.87%** | `MACRO_BEAR` | `61%` | `+76.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,314.70 | 🟠 **HOLD SHORT** | **-3.18%** | `MACRO_BEAR` | `63%` | `+49.0 bps` | Posição SHORT ativa há 43.3h (PnL: +4.25% · Stop ATR: $1,397.05 · MACRO_BEAR) |
| **SOLUSDT** | $52.99 | ⚪ **CASH** | **-3.37%** | `MACRO_BEAR` | `60%` | `+3.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 18:00:47 UTC` | Patrimônio: **$995.42 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,704.72 | ⚪ **CASH** | **-3.87%** | `MACRO_BEAR` | `61%` | `+76.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,315.63 | 🟠 **HOLD SHORT** | **-3.17%** | `MACRO_BEAR` | `63%` | `+49.0 bps` | Posição SHORT ativa há 43.0h (PnL: +4.18% · Stop ATR: $1,396.68 · MACRO_BEAR) |
| **SOLUSDT** | $53.15 | ⚪ **CASH** | **-3.36%** | `MACRO_BEAR` | `60%` | `+3.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 17:45:50 UTC` | Patrimônio: **$994.68 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,106.98 | ⚪ **CASH** | **-3.75%** | `MACRO_BEAR` | `62%` | `+87.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,324.34 | 🟠 **HOLD SHORT** | **-3.04%** | `MACRO_BEAR` | `63%` | `+73.2 bps` | Posição SHORT ativa há 42.7h (PnL: +3.54% · Stop ATR: $1,397.01 · MACRO_BEAR) |
| **SOLUSDT** | $53.56 | ⚪ **CASH** | **-3.25%** | `MACRO_BEAR` | `60%` | `+40.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 17:30:58 UTC` | Patrimônio: **$995.49 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,907.86 | ⚪ **CASH** | **-3.76%** | `MACRO_BEAR` | `61%` | `+87.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,314.82 | 🟠 **HOLD SHORT** | **-3.06%** | `MACRO_BEAR` | `63%` | `+73.2 bps` | Posição SHORT ativa há 42.5h (PnL: +4.24% · Stop ATR: $1,396.52 · MACRO_BEAR) |
| **SOLUSDT** | $53.53 | ⚪ **CASH** | **-3.25%** | `MACRO_BEAR` | `60%` | `+40.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 17:15:48 UTC` | Patrimônio: **$995.53 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,896.04 | ⚪ **CASH** | **-3.76%** | `MACRO_BEAR` | `61%` | `+87.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,314.42 | 🟠 **HOLD SHORT** | **-3.06%** | `MACRO_BEAR` | `63%` | `+73.2 bps` | Posição SHORT ativa há 42.2h (PnL: +4.27% · Stop ATR: $1,396.52 · MACRO_BEAR) |
| **SOLUSDT** | $53.59 | ⚪ **CASH** | **-3.25%** | `MACRO_BEAR` | `60%` | `+40.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 17:00:51 UTC` | Patrimônio: **$995.51 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,977.49 | ⚪ **CASH** | **-3.76%** | `MACRO_BEAR` | `61%` | `+87.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,314.65 | 🟠 **HOLD SHORT** | **-3.06%** | `MACRO_BEAR` | `63%` | `+73.2 bps` | Posição SHORT ativa há 42.0h (PnL: +4.25% · Stop ATR: $1,396.25 · MACRO_BEAR) |
| **SOLUSDT** | $53.85 | ⚪ **CASH** | **-3.23%** | `MACRO_BEAR` | `60%` | `+40.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 16:45:49 UTC` | Patrimônio: **$995.82 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,707.58 | ⚪ **CASH** | **-3.69%** | `MACRO_BEAR` | `61%` | `+91.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,311.03 | 🟠 **HOLD SHORT** | **-2.94%** | `MACRO_BEAR` | `63%` | `+86.9 bps` | Posição SHORT ativa há 41.7h (PnL: +4.51% · Stop ATR: $1,396.79 · MACRO_BEAR) |
| **SOLUSDT** | $53.64 | ⚪ **CASH** | **-3.19%** | `MACRO_BEAR` | `60%` | `+52.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 16:30:47 UTC` | Patrimônio: **$995.91 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,666.52 | ⚪ **CASH** | **-3.69%** | `MACRO_BEAR` | `61%` | `+91.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,309.95 | 🟠 **HOLD SHORT** | **-2.94%** | `MACRO_BEAR` | `63%` | `+86.9 bps` | Posição SHORT ativa há 41.5h (PnL: +4.59% · Stop ATR: $1,396.74 · MACRO_BEAR) |
| **SOLUSDT** | $53.45 | ⚪ **CASH** | **-3.20%** | `MACRO_BEAR` | `60%` | `+52.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 16:15:49 UTC` | Patrimônio: **$995.54 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,697.29 | ⚪ **CASH** | **-3.69%** | `MACRO_BEAR` | `61%` | `+91.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,314.27 | 🟠 **HOLD SHORT** | **-2.93%** | `MACRO_BEAR` | `63%` | `+86.9 bps` | Posição SHORT ativa há 41.2h (PnL: +4.28% · Stop ATR: $1,400.23 · MACRO_BEAR) |
| **SOLUSDT** | $53.52 | ⚪ **CASH** | **-3.19%** | `MACRO_BEAR` | `60%` | `+52.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 16:01:08 UTC` | Patrimônio: **$995.55 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,850.01 | ⚪ **CASH** | **-3.68%** | `MACRO_BEAR` | `61%` | `+91.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,314.13 | 🟠 **HOLD SHORT** | **-2.93%** | `MACRO_BEAR` | `63%` | `+86.9 bps` | Posição SHORT ativa há 41.0h (PnL: +4.29% · Stop ATR: $1,399.82 · MACRO_BEAR) |
| **SOLUSDT** | $53.63 | ⚪ **CASH** | **-3.19%** | `MACRO_BEAR` | `60%` | `+52.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 15:45:42 UTC` | Patrimônio: **$994.89 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $42,976.32 | ⚪ **CASH** | **-3.58%** | `MACRO_BEAR` | `61%` | `+22.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,321.92 | 🟠 **HOLD SHORT** | **-2.79%** | `MACRO_BEAR` | `63%` | `+8.8 bps` | Posição SHORT ativa há 40.7h (PnL: +3.72% · Stop ATR: $1,408.21 · MACRO_BEAR) |
| **SOLUSDT** | $54.02 | ⚪ **CASH** | **-3.10%** | `MACRO_BEAR` | `60%` | `+41.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-16 15:31:13 UTC` | Patrimônio: **$994.94 USDT** (Caixa: `$872.76`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $43,074.54 | ⚪ **CASH** | **-3.57%** | `MACRO_BEAR` | `61%` | `+22.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,321.25 | 🟠 **HOLD SHORT** | **-2.79%** | `MACRO_BEAR` | `63%` | `+8.8 bps` | Posição SHORT ativa há 40.5h (PnL: +3.77% · Stop ATR: $1,407.62 · MACRO_BEAR) |
| **SOLUSDT** | $54.18 | ⚪ **CASH** | **-3.09%** | `MACRO_BEAR` | `60%` | `+41.1 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
