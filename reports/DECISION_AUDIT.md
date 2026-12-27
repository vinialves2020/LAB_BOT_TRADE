# 📋 BOT_TRADE V6.1 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.1 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x` em candle 1h fechado + Hard Stop `-10%` ao vivo), filtro assimétrico contra `LONG` em `MACRO_BEAR` e Ensemble 5x XGBoost com circuit breaker OOS.

**Última Atualização**: `2026-12-27 23:00:49 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-27 23:00:49 UTC` | Patrimônio: **$980.83 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,590.84 | 🟡 **HOLD LONG** | **+2.39%** | `MACRO_BEAR` | `57%` | `+33.8 bps` | Posição LONG ativa há 95.0h (PnL: +5.30% · Stop ATR 1h: $48,475.37 · MACRO_BEAR) |
| **ETHUSDT** | $1,587.13 | 🟡 **HOLD LONG** | **+2.07%** | `MACRO_BEAR` | `59%` | `+38.6 bps` | Posição LONG ativa há 113.0h (PnL: +4.22% · Stop ATR 1h: $1,546.36 · MACRO_BEAR) |
| **SOLUSDT** | $60.18 | ⚪ **CASH** | **+0.96%** | `MACRO_BEAR` | `61%` | `+52.8 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 22:45:50 UTC` | Patrimônio: **$980.20 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,382.92 | 🟡 **HOLD LONG** | **+2.42%** | `MACRO_BEAR` | `58%` | `+23.3 bps` | Posição LONG ativa há 94.7h (PnL: +4.85% · Stop ATR 1h: $48,445.86 · MACRO_BEAR) |
| **ETHUSDT** | $1,579.06 | 🟡 **HOLD LONG** | **+2.09%** | `MACRO_BEAR` | `59%` | `+35.3 bps` | Posição LONG ativa há 112.7h (PnL: +3.69% · Stop ATR 1h: $1,546.03 · MACRO_BEAR) |
| **SOLUSDT** | $59.88 | ⚪ **CASH** | **+0.99%** | `MACRO_BEAR` | `62%` | `+56.0 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 22:30:50 UTC` | Patrimônio: **$980.68 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,566.42 | 🟡 **HOLD LONG** | **+2.42%** | `MACRO_BEAR` | `58%` | `+23.3 bps` | Posição LONG ativa há 94.5h (PnL: +5.24% · Stop ATR 1h: $48,445.86 · MACRO_BEAR) |
| **ETHUSDT** | $1,584.32 | 🟡 **HOLD LONG** | **+2.09%** | `MACRO_BEAR` | `59%` | `+35.3 bps` | Posição LONG ativa há 112.5h (PnL: +4.04% · Stop ATR 1h: $1,546.03 · MACRO_BEAR) |
| **SOLUSDT** | $60.16 | ⚪ **CASH** | **+0.99%** | `MACRO_BEAR` | `62%` | `+56.0 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 22:15:42 UTC` | Patrimônio: **$981.36 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,829.18 | 🟡 **HOLD LONG** | **+2.42%** | `MACRO_BEAR` | `58%` | `+23.3 bps` | Posição LONG ativa há 94.2h (PnL: +5.80% · Stop ATR 1h: $48,445.86 · MACRO_BEAR) |
| **ETHUSDT** | $1,591.64 | 🟡 **HOLD LONG** | **+2.09%** | `MACRO_BEAR` | `59%` | `+35.3 bps` | Posição LONG ativa há 112.2h (PnL: +4.52% · Stop ATR 1h: $1,546.03 · MACRO_BEAR) |
| **SOLUSDT** | $60.46 | ⚪ **CASH** | **+0.99%** | `MACRO_BEAR` | `62%` | `+56.0 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 22:00:56 UTC` | Patrimônio: **$980.88 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,665.16 | 🟡 **HOLD LONG** | **+2.42%** | `MACRO_BEAR` | `58%` | `+23.3 bps` | Posição LONG ativa há 94.0h (PnL: +5.45% · Stop ATR 1h: $48,445.86 · MACRO_BEAR) |
| **ETHUSDT** | $1,585.68 | 🟡 **HOLD LONG** | **+2.09%** | `MACRO_BEAR` | `59%` | `+35.3 bps` | Posição LONG ativa há 112.0h (PnL: +4.13% · Stop ATR 1h: $1,546.03 · MACRO_BEAR) |
| **SOLUSDT** | $60.28 | ⚪ **CASH** | **+0.99%** | `MACRO_BEAR` | `62%` | `+56.0 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 21:45:52 UTC` | Patrimônio: **$980.58 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,537.63 | 🟡 **HOLD LONG** | **+2.44%** | `MACRO_BEAR` | `58%` | `+28.0 bps` | Posição LONG ativa há 93.7h (PnL: +5.18% · Stop ATR 1h: $48,462.07 · MACRO_BEAR) |
| **ETHUSDT** | $1,582.87 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `59%` | `+29.7 bps` | Posição LONG ativa há 111.7h (PnL: +3.94% · Stop ATR 1h: $1,546.40 · MACRO_BEAR) |
| **SOLUSDT** | $60.18 | ⚪ **CASH** | **+1.01%** | `MACRO_BEAR` | `63%` | `+73.0 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 21:31:03 UTC` | Patrimônio: **$981.09 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,708.95 | 🟡 **HOLD LONG** | **+2.44%** | `MACRO_BEAR` | `58%` | `+28.0 bps` | Posição LONG ativa há 93.5h (PnL: +5.55% · Stop ATR 1h: $48,462.07 · MACRO_BEAR) |
| **ETHUSDT** | $1,589.21 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `59%` | `+29.7 bps` | Posição LONG ativa há 111.5h (PnL: +4.36% · Stop ATR 1h: $1,546.40 · MACRO_BEAR) |
| **SOLUSDT** | $60.49 | ⚪ **CASH** | **+1.01%** | `MACRO_BEAR` | `63%` | `+73.0 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 21:15:52 UTC` | Patrimônio: **$981.46 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,861.93 | 🟡 **HOLD LONG** | **+2.44%** | `MACRO_BEAR` | `58%` | `+28.0 bps` | Posição LONG ativa há 93.2h (PnL: +5.87% · Stop ATR 1h: $48,462.07 · MACRO_BEAR) |
| **ETHUSDT** | $1,592.97 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `59%` | `+29.7 bps` | Posição LONG ativa há 111.2h (PnL: +4.61% · Stop ATR 1h: $1,546.40 · MACRO_BEAR) |
| **SOLUSDT** | $60.57 | ⚪ **CASH** | **+1.01%** | `MACRO_BEAR` | `63%` | `+73.0 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 21:01:01 UTC` | Patrimônio: **$981.34 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,812.73 | 🟡 **HOLD LONG** | **+2.44%** | `MACRO_BEAR` | `58%` | `+28.0 bps` | Posição LONG ativa há 93.0h (PnL: +5.77% · Stop ATR 1h: $48,462.07 · MACRO_BEAR) |
| **ETHUSDT** | $1,591.77 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `59%` | `+29.7 bps` | Posição LONG ativa há 111.0h (PnL: +4.53% · Stop ATR 1h: $1,546.40 · MACRO_BEAR) |
| **SOLUSDT** | $60.50 | ⚪ **CASH** | **+1.01%** | `MACRO_BEAR` | `63%` | `+73.0 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 20:46:04 UTC` | Patrimônio: **$981.90 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,988.71 | 🟡 **HOLD LONG** | **+2.45%** | `MACRO_BEAR` | `58%` | `+21.5 bps` | Posição LONG ativa há 92.8h (PnL: +6.14% · Stop ATR 1h: $48,477.16 · MACRO_BEAR) |
| **ETHUSDT** | $1,598.99 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `59%` | `+35.4 bps` | Posição LONG ativa há 110.8h (PnL: +5.00% · Stop ATR 1h: $1,546.52 · MACRO_BEAR) |
| **SOLUSDT** | $60.71 | ⚪ **CASH** | **+1.02%** | `MACRO_BEAR` | `62%` | `+34.9 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 20:31:01 UTC` | Patrimônio: **$982.78 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,290.51 | 🟡 **HOLD LONG** | **+2.45%** | `MACRO_BEAR` | `58%` | `+21.5 bps` | Posição LONG ativa há 92.5h (PnL: +6.78% · Stop ATR 1h: $48,477.16 · MACRO_BEAR) |
| **ETHUSDT** | $1,609.72 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `59%` | `+35.4 bps` | Posição LONG ativa há 110.5h (PnL: +5.71% · Stop ATR 1h: $1,546.52 · MACRO_BEAR) |
| **SOLUSDT** | $61.06 | ⚪ **CASH** | **+1.02%** | `MACRO_BEAR` | `62%` | `+34.9 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 20:15:56 UTC` | Patrimônio: **$982.33 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,099.48 | 🟡 **HOLD LONG** | **+2.45%** | `MACRO_BEAR` | `58%` | `+21.5 bps` | Posição LONG ativa há 92.2h (PnL: +6.38% · Stop ATR 1h: $48,477.16 · MACRO_BEAR) |
| **ETHUSDT** | $1,605.55 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `59%` | `+35.4 bps` | Posição LONG ativa há 110.2h (PnL: +5.43% · Stop ATR 1h: $1,546.52 · MACRO_BEAR) |
| **SOLUSDT** | $60.89 | ⚪ **CASH** | **+1.02%** | `MACRO_BEAR` | `62%` | `+34.9 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 20:00:56 UTC` | Patrimônio: **$982.24 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,080.32 | 🟡 **HOLD LONG** | **+2.45%** | `MACRO_BEAR` | `58%` | `+21.5 bps` | Posição LONG ativa há 92.0h (PnL: +6.33% · Stop ATR 1h: $48,477.16 · MACRO_BEAR) |
| **ETHUSDT** | $1,604.10 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `59%` | `+35.4 bps` | Posição LONG ativa há 110.0h (PnL: +5.34% · Stop ATR 1h: $1,546.52 · MACRO_BEAR) |
| **SOLUSDT** | $60.96 | ⚪ **CASH** | **+1.02%** | `MACRO_BEAR` | `62%` | `+34.9 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 19:45:55 UTC` | Patrimônio: **$982.60 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,197.96 | 🟡 **HOLD LONG** | **+2.44%** | `MACRO_BEAR` | `58%` | `+30.6 bps` | Posição LONG ativa há 91.7h (PnL: +6.58% · Stop ATR 1h: $48,456.80 · MACRO_BEAR) |
| **ETHUSDT** | $1,608.61 | 🟡 **HOLD LONG** | **+2.11%** | `MACRO_BEAR` | `59%` | `+33.4 bps` | Posição LONG ativa há 109.7h (PnL: +5.64% · Stop ATR 1h: $1,545.75 · MACRO_BEAR) |
| **SOLUSDT** | $61.13 | ⚪ **CASH** | **+1.00%** | `MACRO_BEAR` | `62%` | `+31.5 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 19:31:00 UTC` | Patrimônio: **$982.62 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,196.62 | 🟡 **HOLD LONG** | **+2.44%** | `MACRO_BEAR` | `58%` | `+30.6 bps` | Posição LONG ativa há 91.5h (PnL: +6.58% · Stop ATR 1h: $48,456.80 · MACRO_BEAR) |
| **ETHUSDT** | $1,609.16 | 🟡 **HOLD LONG** | **+2.11%** | `MACRO_BEAR` | `59%` | `+33.4 bps` | Posição LONG ativa há 109.5h (PnL: +5.67% · Stop ATR 1h: $1,545.75 · MACRO_BEAR) |
| **SOLUSDT** | $61.22 | ⚪ **CASH** | **+1.00%** | `MACRO_BEAR` | `62%` | `+31.5 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 19:15:59 UTC` | Patrimônio: **$982.53 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,154.76 | 🟡 **HOLD LONG** | **+2.44%** | `MACRO_BEAR` | `58%` | `+30.6 bps` | Posição LONG ativa há 91.3h (PnL: +6.49% · Stop ATR 1h: $48,456.80 · MACRO_BEAR) |
| **ETHUSDT** | $1,608.40 | 🟡 **HOLD LONG** | **+2.11%** | `MACRO_BEAR` | `59%` | `+33.4 bps` | Posição LONG ativa há 109.3h (PnL: +5.62% · Stop ATR 1h: $1,545.75 · MACRO_BEAR) |
| **SOLUSDT** | $61.12 | ⚪ **CASH** | **+1.00%** | `MACRO_BEAR` | `62%` | `+31.5 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 19:01:18 UTC` | Patrimônio: **$982.58 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,195.09 | 🟡 **HOLD LONG** | **+2.44%** | `MACRO_BEAR` | `58%` | `+30.6 bps` | Posição LONG ativa há 91.0h (PnL: +6.58% · Stop ATR 1h: $48,456.80 · MACRO_BEAR) |
| **ETHUSDT** | $1,608.27 | 🟡 **HOLD LONG** | **+2.11%** | `MACRO_BEAR` | `59%` | `+33.4 bps` | Posição LONG ativa há 109.0h (PnL: +5.61% · Stop ATR 1h: $1,545.75 · MACRO_BEAR) |
| **SOLUSDT** | $61.13 | ⚪ **CASH** | **+1.00%** | `MACRO_BEAR` | `62%` | `+31.5 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 18:45:58 UTC` | Patrimônio: **$982.50 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,176.34 | 🟡 **HOLD LONG** | **+2.43%** | `MACRO_BEAR` | `58%` | `+35.7 bps` | Posição LONG ativa há 90.7h (PnL: +6.54% · Stop ATR 1h: $48,389.73 · MACRO_BEAR) |
| **ETHUSDT** | $1,606.96 | 🟡 **HOLD LONG** | **+2.09%** | `MACRO_BEAR` | `59%` | `+22.6 bps` | Posição LONG ativa há 108.7h (PnL: +5.53% · Stop ATR 1h: $1,543.67 · MACRO_BEAR) |
| **SOLUSDT** | $61.05 | ⚪ **CASH** | **+0.97%** | `MACRO_BEAR` | `62%` | `+55.0 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 18:31:04 UTC` | Patrimônio: **$982.34 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,124.31 | 🟡 **HOLD LONG** | **+2.43%** | `MACRO_BEAR` | `58%` | `+35.7 bps` | Posição LONG ativa há 90.5h (PnL: +6.43% · Stop ATR 1h: $48,389.73 · MACRO_BEAR) |
| **ETHUSDT** | $1,604.87 | 🟡 **HOLD LONG** | **+2.09%** | `MACRO_BEAR` | `59%` | `+22.6 bps` | Posição LONG ativa há 108.5h (PnL: +5.39% · Stop ATR 1h: $1,543.67 · MACRO_BEAR) |
| **SOLUSDT** | $61.00 | ⚪ **CASH** | **+0.97%** | `MACRO_BEAR` | `62%` | `+55.0 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 18:15:56 UTC` | Patrimônio: **$982.66 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,220.22 | 🟡 **HOLD LONG** | **+2.43%** | `MACRO_BEAR` | `58%` | `+35.7 bps` | Posição LONG ativa há 90.2h (PnL: +6.63% · Stop ATR 1h: $48,389.73 · MACRO_BEAR) |
| **ETHUSDT** | $1,609.37 | 🟡 **HOLD LONG** | **+2.09%** | `MACRO_BEAR` | `59%` | `+22.6 bps` | Posição LONG ativa há 108.2h (PnL: +5.68% · Stop ATR 1h: $1,543.67 · MACRO_BEAR) |
| **SOLUSDT** | $61.19 | ⚪ **CASH** | **+0.97%** | `MACRO_BEAR` | `62%` | `+55.0 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 18:01:01 UTC` | Patrimônio: **$982.63 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,171.07 | 🟡 **HOLD LONG** | **+2.43%** | `MACRO_BEAR` | `58%` | `+35.7 bps` | Posição LONG ativa há 90.0h (PnL: +6.53% · Stop ATR 1h: $48,389.73 · MACRO_BEAR) |
| **ETHUSDT** | $1,610.26 | 🟡 **HOLD LONG** | **+2.09%** | `MACRO_BEAR` | `59%` | `+22.6 bps` | Posição LONG ativa há 108.0h (PnL: +5.74% · Stop ATR 1h: $1,543.67 · MACRO_BEAR) |
| **SOLUSDT** | $61.01 | ⚪ **CASH** | **+0.97%** | `MACRO_BEAR` | `62%` | `+55.0 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 17:45:53 UTC` | Patrimônio: **$981.88 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,979.99 | 🟡 **HOLD LONG** | **+2.41%** | `MACRO_BEAR` | `58%` | `+35.0 bps` | Posição LONG ativa há 89.7h (PnL: +6.12% · Stop ATR 1h: $48,396.88 · MACRO_BEAR) |
| **ETHUSDT** | $1,599.04 | 🟡 **HOLD LONG** | **+2.06%** | `MACRO_BEAR` | `59%` | `+26.9 bps` | Posição LONG ativa há 107.7h (PnL: +5.01% · Stop ATR 1h: $1,543.95 · MACRO_BEAR) |
| **SOLUSDT** | $60.66 | ⚪ **CASH** | **+0.95%** | `MACRO_BEAR` | `62%` | `+35.3 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 17:30:49 UTC` | Patrimônio: **$981.73 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,911.16 | 🟡 **HOLD LONG** | **+2.41%** | `MACRO_BEAR` | `58%` | `+35.0 bps` | Posição LONG ativa há 89.5h (PnL: +5.98% · Stop ATR 1h: $48,396.88 · MACRO_BEAR) |
| **ETHUSDT** | $1,597.57 | 🟡 **HOLD LONG** | **+2.06%** | `MACRO_BEAR` | `59%` | `+26.9 bps` | Posição LONG ativa há 107.5h (PnL: +4.91% · Stop ATR 1h: $1,543.95 · MACRO_BEAR) |
| **SOLUSDT** | $60.58 | ⚪ **CASH** | **+0.95%** | `MACRO_BEAR` | `62%` | `+35.3 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 17:15:59 UTC` | Patrimônio: **$981.67 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,926.52 | 🟡 **HOLD LONG** | **+2.41%** | `MACRO_BEAR` | `58%` | `+35.0 bps` | Posição LONG ativa há 89.2h (PnL: +6.01% · Stop ATR 1h: $48,396.88 · MACRO_BEAR) |
| **ETHUSDT** | $1,595.81 | 🟡 **HOLD LONG** | **+2.06%** | `MACRO_BEAR` | `59%` | `+26.9 bps` | Posição LONG ativa há 107.2h (PnL: +4.79% · Stop ATR 1h: $1,543.95 · MACRO_BEAR) |
| **SOLUSDT** | $60.58 | ⚪ **CASH** | **+0.95%** | `MACRO_BEAR` | `62%` | `+35.3 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 17:00:57 UTC` | Patrimônio: **$981.58 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,892.86 | 🟡 **HOLD LONG** | **+2.41%** | `MACRO_BEAR` | `58%` | `+35.0 bps` | Posição LONG ativa há 89.0h (PnL: +5.94% · Stop ATR 1h: $48,396.88 · MACRO_BEAR) |
| **ETHUSDT** | $1,594.81 | 🟡 **HOLD LONG** | **+2.06%** | `MACRO_BEAR` | `59%` | `+26.9 bps` | Posição LONG ativa há 107.0h (PnL: +4.73% · Stop ATR 1h: $1,543.95 · MACRO_BEAR) |
| **SOLUSDT** | $60.64 | ⚪ **CASH** | **+0.95%** | `MACRO_BEAR` | `62%` | `+35.3 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 16:46:01 UTC` | Patrimônio: **$981.66 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,912.42 | 🟡 **HOLD LONG** | **+2.41%** | `MACRO_BEAR` | `58%` | `+21.8 bps` | Posição LONG ativa há 88.8h (PnL: +5.98% · Stop ATR 1h: $48,365.60 · MACRO_BEAR) |
| **ETHUSDT** | $1,596.00 | 🟡 **HOLD LONG** | **+2.06%** | `MACRO_BEAR` | `59%` | `+16.4 bps` | Posição LONG ativa há 106.8h (PnL: +4.81% · Stop ATR 1h: $1,543.37 · MACRO_BEAR) |
| **SOLUSDT** | $60.62 | ⚪ **CASH** | **+0.95%** | `MACRO_BEAR` | `62%` | `+37.5 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 16:30:46 UTC` | Patrimônio: **$981.60 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,879.62 | 🟡 **HOLD LONG** | **+2.41%** | `MACRO_BEAR` | `58%` | `+21.8 bps` | Posição LONG ativa há 88.5h (PnL: +5.91% · Stop ATR 1h: $48,365.60 · MACRO_BEAR) |
| **ETHUSDT** | $1,595.68 | 🟡 **HOLD LONG** | **+2.06%** | `MACRO_BEAR` | `59%` | `+16.4 bps` | Posição LONG ativa há 106.5h (PnL: +4.79% · Stop ATR 1h: $1,543.37 · MACRO_BEAR) |
| **SOLUSDT** | $60.60 | ⚪ **CASH** | **+0.95%** | `MACRO_BEAR` | `62%` | `+37.5 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 16:15:55 UTC` | Patrimônio: **$981.91 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,984.76 | 🟡 **HOLD LONG** | **+2.41%** | `MACRO_BEAR` | `58%` | `+21.8 bps` | Posição LONG ativa há 88.2h (PnL: +6.13% · Stop ATR 1h: $48,365.60 · MACRO_BEAR) |
| **ETHUSDT** | $1,599.50 | 🟡 **HOLD LONG** | **+2.06%** | `MACRO_BEAR` | `59%` | `+16.4 bps` | Posição LONG ativa há 106.2h (PnL: +5.04% · Stop ATR 1h: $1,543.37 · MACRO_BEAR) |
| **SOLUSDT** | $60.89 | ⚪ **CASH** | **+0.95%** | `MACRO_BEAR` | `62%` | `+37.5 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 16:00:47 UTC` | Patrimônio: **$981.84 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,944.07 | 🟡 **HOLD LONG** | **+2.41%** | `MACRO_BEAR` | `58%` | `+21.8 bps` | Posição LONG ativa há 88.0h (PnL: +6.05% · Stop ATR 1h: $48,365.60 · MACRO_BEAR) |
| **ETHUSDT** | $1,599.30 | 🟡 **HOLD LONG** | **+2.06%** | `MACRO_BEAR` | `59%` | `+16.4 bps` | Posição LONG ativa há 106.0h (PnL: +5.02% · Stop ATR 1h: $1,543.37 · MACRO_BEAR) |
| **SOLUSDT** | $60.79 | ⚪ **CASH** | **+0.95%** | `MACRO_BEAR` | `62%` | `+37.5 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 15:46:00 UTC` | Patrimônio: **$981.60 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,889.50 | 🟡 **HOLD LONG** | **+2.41%** | `MACRO_BEAR` | `58%` | `+36.6 bps` | Posição LONG ativa há 87.7h (PnL: +5.93% · Stop ATR 1h: $48,315.08 · MACRO_BEAR) |
| **ETHUSDT** | $1,595.33 | 🟡 **HOLD LONG** | **+2.04%** | `MACRO_BEAR` | `59%` | `+12.8 bps` | Posição LONG ativa há 105.7h (PnL: +4.76% · Stop ATR 1h: $1,541.27 · MACRO_BEAR) |
| **SOLUSDT** | $60.68 | ⚪ **CASH** | **+0.93%** | `MACRO_BEAR` | `62%` | `+43.6 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 15:30:48 UTC` | Patrimônio: **$981.83 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,973.84 | 🟡 **HOLD LONG** | **+2.41%** | `MACRO_BEAR` | `58%` | `+36.6 bps` | Posição LONG ativa há 87.5h (PnL: +6.11% · Stop ATR 1h: $48,315.08 · MACRO_BEAR) |
| **ETHUSDT** | $1,597.99 | 🟡 **HOLD LONG** | **+2.04%** | `MACRO_BEAR` | `59%` | `+12.8 bps` | Posição LONG ativa há 105.5h (PnL: +4.94% · Stop ATR 1h: $1,541.27 · MACRO_BEAR) |
| **SOLUSDT** | $60.72 | ⚪ **CASH** | **+0.93%** | `MACRO_BEAR` | `62%` | `+43.6 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 15:15:54 UTC` | Patrimônio: **$981.52 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,854.55 | 🟡 **HOLD LONG** | **+2.41%** | `MACRO_BEAR` | `58%` | `+36.6 bps` | Posição LONG ativa há 87.2h (PnL: +5.86% · Stop ATR 1h: $48,315.08 · MACRO_BEAR) |
| **ETHUSDT** | $1,594.63 | 🟡 **HOLD LONG** | **+2.04%** | `MACRO_BEAR` | `59%` | `+12.8 bps` | Posição LONG ativa há 105.2h (PnL: +4.72% · Stop ATR 1h: $1,541.27 · MACRO_BEAR) |
| **SOLUSDT** | $60.52 | ⚪ **CASH** | **+0.93%** | `MACRO_BEAR` | `62%` | `+43.6 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 15:00:53 UTC` | Patrimônio: **$981.46 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,827.63 | 🟡 **HOLD LONG** | **+2.41%** | `MACRO_BEAR` | `58%` | `+36.6 bps` | Posição LONG ativa há 87.0h (PnL: +5.80% · Stop ATR 1h: $48,315.08 · MACRO_BEAR) |
| **ETHUSDT** | $1,594.17 | 🟡 **HOLD LONG** | **+2.04%** | `MACRO_BEAR` | `59%` | `+12.8 bps` | Posição LONG ativa há 105.0h (PnL: +4.69% · Stop ATR 1h: $1,541.27 · MACRO_BEAR) |
| **SOLUSDT** | $60.44 | ⚪ **CASH** | **+0.93%** | `MACRO_BEAR` | `62%` | `+43.6 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 14:45:48 UTC` | Patrimônio: **$981.70 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,913.27 | 🟡 **HOLD LONG** | **+2.41%** | `MACRO_BEAR` | `60%` | `+30.8 bps` | Posição LONG ativa há 86.7h (PnL: +5.98% · Stop ATR 1h: $48,282.58 · MACRO_BEAR) |
| **ETHUSDT** | $1,596.94 | 🟡 **HOLD LONG** | **+2.04%** | `MACRO_BEAR` | `62%` | `-10.1 bps` | Posição LONG ativa há 104.7h (PnL: +4.87% · Stop ATR 1h: $1,540.80 · MACRO_BEAR) |
| **SOLUSDT** | $60.58 | ⚪ **CASH** | **+0.94%** | `MACRO_BEAR` | `64%` | `+32.1 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 14:30:50 UTC` | Patrimônio: **$981.52 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,803.21 | 🟡 **HOLD LONG** | **+2.41%** | `MACRO_BEAR` | `60%` | `+30.8 bps` | Posição LONG ativa há 86.5h (PnL: +5.75% · Stop ATR 1h: $48,282.58 · MACRO_BEAR) |
| **ETHUSDT** | $1,596.36 | 🟡 **HOLD LONG** | **+2.04%** | `MACRO_BEAR` | `62%` | `-10.1 bps` | Posição LONG ativa há 104.5h (PnL: +4.83% · Stop ATR 1h: $1,540.80 · MACRO_BEAR) |
| **SOLUSDT** | $60.52 | ⚪ **CASH** | **+0.94%** | `MACRO_BEAR` | `64%` | `+32.1 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |

---

### 🕒 Ciclo `2026-12-27 14:15:52 UTC` | Patrimônio: **$981.32 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,792.37 | 🟡 **HOLD LONG** | **+2.41%** | `MACRO_BEAR` | `60%` | `+30.8 bps` | Posição LONG ativa há 86.2h (PnL: +5.72% · Stop ATR 1h: $48,282.58 · MACRO_BEAR) |
| **ETHUSDT** | $1,592.01 | 🟡 **HOLD LONG** | **+2.04%** | `MACRO_BEAR` | `62%` | `-10.1 bps` | Posição LONG ativa há 104.2h (PnL: +4.54% · Stop ATR 1h: $1,540.80 · MACRO_BEAR) |
| **SOLUSDT** | $60.38 | ⚪ **CASH** | **+0.94%** | `MACRO_BEAR` | `64%` | `+32.1 bps` | Bloqueio anti-whipsaw pós-Stop (LONG); aguardando neutralização (FLAT) ou reversão de tendência |
