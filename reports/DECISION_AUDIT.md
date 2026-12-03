# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-03 18:45:47 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-03 18:45:47 UTC` | Patrimônio: **$977.26 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,016.48 | 🟠 **HOLD SHORT** | **-3.43%** | `MACRO_BEAR` | `77%` | `+208.4 bps` | Posição SHORT ativa há 12.5h (PnL: +7.98% · Stop ATR: $54,923.60 · MACRO_BEAR) |
| **ETHUSDT** | $1,579.74 | ⚪ **CASH** | **-2.10%** | `MACRO_BEAR` | `72%` | `+77.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.32 | ⚪ **CASH** | **-1.98%** | `MACRO_BEAR` | `75%` | `+108.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-03 18:30:48 UTC` | Patrimônio: **$977.96 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,793.78 | 🟠 **HOLD SHORT** | **-3.44%** | `MACRO_BEAR` | `78%` | `+208.4 bps` | Posição SHORT ativa há 12.3h (PnL: +8.38% · Stop ATR: $54,923.60 · MACRO_BEAR) |
| **ETHUSDT** | $1,577.26 | ⚪ **CASH** | **-2.10%** | `MACRO_BEAR` | `72%` | `+77.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $66.71 | ⚪ **CASH** | **-2.00%** | `MACRO_BEAR` | `75%` | `+108.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-03 18:15:48 UTC` | Patrimônio: **$977.26 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,015.00 | 🟠 **HOLD SHORT** | **-3.43%** | `MACRO_BEAR` | `77%` | `+208.4 bps` | Posição SHORT ativa há 12.0h (PnL: +7.99% · Stop ATR: $54,892.80 · MACRO_BEAR) |
| **ETHUSDT** | $1,585.33 | ⚪ **CASH** | **-2.09%** | `MACRO_BEAR` | `71%` | `+77.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $66.92 | ⚪ **CASH** | **-2.00%** | `MACRO_BEAR` | `75%` | `+108.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-03 18:00:55 UTC` | Patrimônio: **$974.76 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,811.17 | 🟠 **HOLD SHORT** | **-3.39%** | `MACRO_BEAR` | `77%` | `+208.4 bps` | Posição SHORT ativa há 11.8h (PnL: +6.58% · Stop ATR: $54,824.10 · MACRO_BEAR) |
| **ETHUSDT** | $1,598.79 | ⚪ **CASH** | **-2.06%** | `MACRO_BEAR` | `71%` | `+77.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.76 | ⚪ **CASH** | **-1.96%** | `MACRO_BEAR` | `75%` | `+108.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-03 17:45:52 UTC` | Patrimônio: **$973.57 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $53,188.24 | 🟠 **HOLD SHORT** | **-3.18%** | `MACRO_BEAR` | `76%` | `+199.4 bps` | Posição SHORT ativa há 11.5h (PnL: +5.91% · Stop ATR: $54,842.94 · MACRO_BEAR) |
| **ETHUSDT** | $1,604.76 | ⚪ **CASH** | **-2.02%** | `MACRO_BEAR` | `71%` | `+99.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $68.14 | ⚪ **CASH** | **-1.88%** | `MACRO_BEAR` | `74%` | `+110.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-03 17:30:54 UTC` | Patrimônio: **$972.65 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $53,480.31 | 🟠 **HOLD SHORT** | **-3.17%** | `MACRO_BEAR` | `75%` | `+199.4 bps` | Posição SHORT ativa há 11.3h (PnL: +5.39% · Stop ATR: $54,818.03 · MACRO_BEAR) |
| **ETHUSDT** | $1,606.24 | ⚪ **CASH** | **-2.02%** | `MACRO_BEAR` | `71%` | `+99.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $68.22 | ⚪ **CASH** | **-1.88%** | `MACRO_BEAR` | `74%` | `+110.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-03 17:15:41 UTC` | Patrimônio: **$971.52 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $53,838.67 | 🟠 **HOLD SHORT** | **-3.15%** | `MACRO_BEAR` | `75%` | `+199.4 bps` | Posição SHORT ativa há 11.0h (PnL: +4.76% · Stop ATR: $54,800.78 · MACRO_BEAR) |
| **ETHUSDT** | $1,609.83 | ⚪ **CASH** | **-2.02%** | `MACRO_BEAR` | `71%` | `+99.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.98 | ⚪ **CASH** | **-1.89%** | `MACRO_BEAR` | `74%` | `+110.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-03 17:01:09 UTC` | Patrimônio: **$970.71 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $54,096.68 | 🟠 **HOLD SHORT** | **-3.14%** | `MACRO_BEAR` | `75%` | `+199.4 bps` | Posição SHORT ativa há 10.8h (PnL: +4.30% · Stop ATR: $54,764.17 · MACRO_BEAR) |
| **ETHUSDT** | $1,614.53 | ⚪ **CASH** | **-2.01%** | `MACRO_BEAR` | `71%` | `+99.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $68.50 | ⚪ **CASH** | **-1.87%** | `MACRO_BEAR` | `74%` | `+110.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-03 16:45:45 UTC` | Patrimônio: **$969.85 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $54,368.50 | 🟠 **HOLD SHORT** | **-2.99%** | `MACRO_BEAR` | `74%` | `+111.7 bps` | Posição SHORT ativa há 10.5h (PnL: +3.82% · Stop ATR: $54,789.71 · MACRO_BEAR) |
| **ETHUSDT** | $1,619.10 | ⚪ **CASH** | **-2.00%** | `MACRO_BEAR` | `71%` | `+99.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $68.70 | ⚪ **CASH** | **-1.83%** | `MACRO_BEAR` | `74%` | `+83.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-03 16:31:14 UTC` | Patrimônio: **$969.51 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $54,476.93 | 🟠 **HOLD SHORT** | **-2.98%** | `MACRO_BEAR` | `74%` | `+111.7 bps` | Posição SHORT ativa há 10.3h (PnL: +3.63% · Stop ATR: $54,789.71 · MACRO_BEAR) |
| **ETHUSDT** | $1,622.32 | ⚪ **CASH** | **-1.99%** | `MACRO_BEAR` | `71%` | `+99.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $69.00 | ⚪ **CASH** | **-1.82%** | `MACRO_BEAR` | `75%` | `+83.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-03 16:15:43 UTC` | Patrimônio: **$969.17 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $54,584.98 | 🟠 **HOLD SHORT** | **-2.98%** | `MACRO_BEAR` | `74%` | `+111.7 bps` | Posição SHORT ativa há 10.0h (PnL: +3.44% · Stop ATR: $54,781.03 · MACRO_BEAR) |
| **ETHUSDT** | $1,619.37 | ⚪ **CASH** | **-2.00%** | `MACRO_BEAR` | `71%` | `+99.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $68.81 | ⚪ **CASH** | **-1.82%** | `MACRO_BEAR` | `75%` | `+83.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-03 16:01:03 UTC` | Patrimônio: **$969.03 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $54,630.07 | 🟠 **HOLD SHORT** | **-2.98%** | `MACRO_BEAR` | `74%` | `+111.7 bps` | Posição SHORT ativa há 9.8h (PnL: +3.36% · Stop ATR: $54,735.25 · MACRO_BEAR) |
| **ETHUSDT** | $1,611.72 | ⚪ **CASH** | **-2.01%** | `MACRO_BEAR` | `71%` | `+99.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $68.25 | ⚪ **CASH** | **-1.85%** | `MACRO_BEAR` | `74%` | `+83.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-03 15:45:38 UTC` | Patrimônio: **$970.02 USDT** (Caixa: `$784.99`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $54,315.61 | 🟠 **HOLD SHORT** | **-2.88%** | `MACRO_BEAR` | `73%` | `+196.4 bps` | Posição SHORT ativa há 9.5h (PnL: +3.92% · Stop ATR: $54,739.28 · MACRO_BEAR) |
| **ETHUSDT** | $1,601.37 | ⚪ **CASH** | **-2.02%** | `MACRO_BEAR` | `70%` | `-10.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **SOLUSDT** | $67.49 | 🚪 **CLOSE** | **-1.83%** | `MACRO_BEAR` | `72%` | `+51.3 bps` | Chandelier ATR(5.5x) SHORT acionado (stop $67.43 · melhor +3.78% · realizou -3.29%) |

---

### 🕒 Ciclo `2026-12-03 15:30:49 UTC` | Patrimônio: **$972.70 USDT** (Caixa: `$639.62`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $53,784.37 | 🟠 **HOLD SHORT** | **-2.91%** | `MACRO_BEAR` | `71%` | `+196.4 bps` | Posição SHORT ativa há 9.3h (PnL: +4.86% · Stop ATR: $54,702.61 · MACRO_BEAR) |
| **ETHUSDT** | $1,597.86 | 🚪 **CLOSE** | **-2.03%** | `MACRO_BEAR` | `70%` | `-10.5 bps` | Chandelier ATR(5.5x) SHORT acionado (stop $1,595.26 · melhor +5.55% · realizou -1.25%) |
| **SOLUSDT** | $67.10 | 🟠 **HOLD SHORT** | **-1.85%** | `MACRO_BEAR` | `72%` | `+51.3 bps` | Posição SHORT ativa há 5.5h (PnL: -2.69% · Stop ATR: $67.39 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 15:15:45 UTC` | Patrimônio: **$976.57 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $53,093.39 | 🟠 **HOLD SHORT** | **-2.94%** | `MACRO_BEAR` | `70%` | `+196.4 bps` | Posição SHORT ativa há 9.0h (PnL: +6.08% · Stop ATR: $54,635.28 · MACRO_BEAR) |
| **ETHUSDT** | $1,592.76 | 🟠 **HOLD SHORT** | **-2.04%** | `MACRO_BEAR` | `69%` | `-10.5 bps` | Posição SHORT ativa há 7.7h (PnL: -0.93% · Stop ATR: $1,594.11 · MACRO_BEAR) |
| **SOLUSDT** | $66.68 | 🟠 **HOLD SHORT** | **-1.86%** | `MACRO_BEAR` | `71%` | `+51.3 bps` | Posição SHORT ativa há 5.2h (PnL: -2.05% · Stop ATR: $67.34 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 15:01:02 UTC` | Patrimônio: **$981.58 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,820.70 | 🟠 **HOLD SHORT** | **-2.95%** | `MACRO_BEAR` | `70%` | `+196.4 bps` | Posição SHORT ativa há 8.8h (PnL: +6.56% · Stop ATR: $54,603.58 · MACRO_BEAR) |
| **ETHUSDT** | $1,567.67 | 🟠 **HOLD SHORT** | **-2.08%** | `MACRO_BEAR` | `68%` | `-10.5 bps` | Posição SHORT ativa há 7.5h (PnL: +0.66% · Stop ATR: $1,592.30 · MACRO_BEAR) |
| **SOLUSDT** | $66.11 | 🟠 **HOLD SHORT** | **-1.89%** | `MACRO_BEAR` | `71%` | `+51.3 bps` | Posição SHORT ativa há 5.0h (PnL: -1.18% · Stop ATR: $67.30 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 14:45:45 UTC` | Patrimônio: **$982.11 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,614.70 | 🟠 **HOLD SHORT** | **-2.75%** | `MACRO_BEAR` | `70%` | `+241.6 bps` | Posição SHORT ativa há 8.5h (PnL: +6.93% · Stop ATR: $54,624.91 · MACRO_BEAR) |
| **ETHUSDT** | $1,563.26 | 🟠 **HOLD SHORT** | **-2.01%** | `MACRO_BEAR` | `68%` | `+7.6 bps` | Posição SHORT ativa há 7.2h (PnL: +0.94% · Stop ATR: $1,593.47 · MACRO_BEAR) |
| **SOLUSDT** | $66.38 | 🟠 **HOLD SHORT** | **-1.74%** | `MACRO_BEAR` | `71%` | `+82.3 bps` | Posição SHORT ativa há 4.7h (PnL: -1.59% · Stop ATR: $67.33 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 14:31:07 UTC` | Patrimônio: **$978.90 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $53,175.46 | 🟠 **HOLD SHORT** | **-2.72%** | `MACRO_BEAR` | `70%` | `+241.6 bps` | Posição SHORT ativa há 8.3h (PnL: +5.93% · Stop ATR: $54,604.55 · MACRO_BEAR) |
| **ETHUSDT** | $1,573.59 | 🟠 **HOLD SHORT** | **-1.99%** | `MACRO_BEAR` | `69%` | `+7.6 bps` | Posição SHORT ativa há 7.0h (PnL: +0.29% · Stop ATR: $1,593.11 · MACRO_BEAR) |
| **SOLUSDT** | $66.50 | 🟠 **HOLD SHORT** | **-1.74%** | `MACRO_BEAR` | `72%` | `+82.3 bps` | Posição SHORT ativa há 4.5h (PnL: -1.78% · Stop ATR: $67.32 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 14:15:50 UTC` | Patrimônio: **$978.44 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $53,316.63 | 🟠 **HOLD SHORT** | **-2.72%** | `MACRO_BEAR` | `71%` | `+241.6 bps` | Posição SHORT ativa há 8.0h (PnL: +5.68% · Stop ATR: $54,604.55 · MACRO_BEAR) |
| **ETHUSDT** | $1,573.70 | 🟠 **HOLD SHORT** | **-1.99%** | `MACRO_BEAR` | `69%` | `+7.6 bps` | Posição SHORT ativa há 6.8h (PnL: +0.28% · Stop ATR: $1,593.11 · MACRO_BEAR) |
| **SOLUSDT** | $66.50 | 🟠 **HOLD SHORT** | **-1.74%** | `MACRO_BEAR` | `72%` | `+82.3 bps` | Posição SHORT ativa há 4.2h (PnL: -1.78% · Stop ATR: $67.32 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 14:01:02 UTC` | Patrimônio: **$984.80 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,636.43 | 🟠 **HOLD SHORT** | **-2.75%** | `MACRO_BEAR` | `70%` | `+241.6 bps` | Posição SHORT ativa há 7.8h (PnL: +6.89% · Stop ATR: $54,537.87 · MACRO_BEAR) |
| **ETHUSDT** | $1,552.91 | 🟠 **HOLD SHORT** | **-2.03%** | `MACRO_BEAR` | `68%` | `+7.6 bps` | Posição SHORT ativa há 6.5h (PnL: +1.60% · Stop ATR: $1,590.79 · MACRO_BEAR) |
| **SOLUSDT** | $65.69 | 🟠 **HOLD SHORT** | **-1.77%** | `MACRO_BEAR` | `71%` | `+82.3 bps` | Posição SHORT ativa há 4.0h (PnL: -0.54% · Stop ATR: $67.22 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 13:45:54 UTC` | Patrimônio: **$988.83 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,281.11 | 🟠 **HOLD SHORT** | **-2.53%** | `MACRO_BEAR` | `69%` | `+252.1 bps` | Posição SHORT ativa há 7.5h (PnL: +7.52% · Stop ATR: $54,566.24 · MACRO_BEAR) |
| **ETHUSDT** | $1,548.75 | 🟠 **HOLD SHORT** | **-1.91%** | `MACRO_BEAR` | `68%` | `+31.0 bps` | Posição SHORT ativa há 6.3h (PnL: +1.86% · Stop ATR: $1,592.49 · MACRO_BEAR) |
| **SOLUSDT** | $64.63 | 🟠 **HOLD SHORT** | **-1.64%** | `MACRO_BEAR` | `68%` | `+80.1 bps` | Posição SHORT ativa há 3.7h (PnL: +1.09% · Stop ATR: $67.22 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 13:30:53 UTC` | Patrimônio: **$993.11 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,976.19 | 🟠 **HOLD SHORT** | **-2.54%** | `MACRO_BEAR` | `68%` | `+252.1 bps` | Posição SHORT ativa há 7.3h (PnL: +8.06% · Stop ATR: $54,560.19 · MACRO_BEAR) |
| **ETHUSDT** | $1,531.22 | 🟠 **HOLD SHORT** | **-1.94%** | `MACRO_BEAR` | `66%` | `+31.0 bps` | Posição SHORT ativa há 6.0h (PnL: +2.97% · Stop ATR: $1,591.12 · MACRO_BEAR) |
| **SOLUSDT** | $64.05 | 🟠 **HOLD SHORT** | **-1.66%** | `MACRO_BEAR` | `67%` | `+80.1 bps` | Posição SHORT ativa há 3.5h (PnL: +1.97% · Stop ATR: $67.17 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 13:15:44 UTC` | Patrimônio: **$991.51 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,336.67 | 🟠 **HOLD SHORT** | **-2.52%** | `MACRO_BEAR` | `69%` | `+252.1 bps` | Posição SHORT ativa há 7.0h (PnL: +7.42% · Stop ATR: $54,557.48 · MACRO_BEAR) |
| **ETHUSDT** | $1,532.90 | 🟠 **HOLD SHORT** | **-1.94%** | `MACRO_BEAR` | `66%` | `+31.0 bps` | Posição SHORT ativa há 5.7h (PnL: +2.87% · Stop ATR: $1,591.03 · MACRO_BEAR) |
| **SOLUSDT** | $64.17 | 🟠 **HOLD SHORT** | **-1.66%** | `MACRO_BEAR` | `67%` | `+80.1 bps` | Posição SHORT ativa há 3.2h (PnL: +1.79% · Stop ATR: $67.17 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 13:00:58 UTC` | Patrimônio: **$997.97 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,484.82 | 🟠 **HOLD SHORT** | **-2.57%** | `MACRO_BEAR` | `68%` | `+252.1 bps` | Posição SHORT ativa há 6.8h (PnL: +8.92% · Stop ATR: $54,504.58 · MACRO_BEAR) |
| **ETHUSDT** | $1,511.80 | 🟠 **HOLD SHORT** | **-1.98%** | `MACRO_BEAR` | `65%` | `+31.0 bps` | Posição SHORT ativa há 5.5h (PnL: +4.20% · Stop ATR: $1,589.58 · MACRO_BEAR) |
| **SOLUSDT** | $63.57 | 🟠 **HOLD SHORT** | **-1.68%** | `MACRO_BEAR` | `67%` | `+80.1 bps` | Posição SHORT ativa há 3.0h (PnL: +2.71% · Stop ATR: $67.13 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 12:45:38 UTC` | Patrimônio: **$999.25 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,444.31 | 🟠 **HOLD SHORT** | **-2.26%** | `MACRO_BEAR` | `68%` | `+225.2 bps` | Posição SHORT ativa há 6.5h (PnL: +9.00% · Stop ATR: $54,515.25 · MACRO_BEAR) |
| **ETHUSDT** | $1,509.34 | 🟠 **HOLD SHORT** | **-1.78%** | `MACRO_BEAR` | `65%` | `+28.6 bps` | Posição SHORT ativa há 5.2h (PnL: +4.36% · Stop ATR: $1,590.95 · MACRO_BEAR) |
| **SOLUSDT** | $63.19 | 🟠 **HOLD SHORT** | **-1.43%** | `MACRO_BEAR` | `67%` | `+18.4 bps` | Posição SHORT ativa há 2.7h (PnL: +3.29% · Stop ATR: $67.17 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 12:30:52 UTC` | Patrimônio: **$997.46 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,898.76 | 🟠 **HOLD SHORT** | **-2.24%** | `MACRO_BEAR` | `67%` | `+225.2 bps` | Posição SHORT ativa há 6.3h (PnL: +8.19% · Stop ATR: $54,515.25 · MACRO_BEAR) |
| **ETHUSDT** | $1,511.84 | 🟠 **HOLD SHORT** | **-1.78%** | `MACRO_BEAR` | `65%` | `+28.6 bps` | Posição SHORT ativa há 5.0h (PnL: +4.20% · Stop ATR: $1,590.95 · MACRO_BEAR) |
| **SOLUSDT** | $63.22 | 🟠 **HOLD SHORT** | **-1.43%** | `MACRO_BEAR` | `67%` | `+18.4 bps` | Posição SHORT ativa há 2.5h (PnL: +3.24% · Stop ATR: $67.17 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 12:15:50 UTC` | Patrimônio: **$1,002.95 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $51,177.94 | 🟠 **HOLD SHORT** | **-2.28%** | `MACRO_BEAR` | `69%` | `+225.2 bps` | Posição SHORT ativa há 6.0h (PnL: +9.47% · Stop ATR: $54,509.09 · MACRO_BEAR) |
| **ETHUSDT** | $1,490.62 | 🟠 **HOLD SHORT** | **-1.82%** | `MACRO_BEAR` | `66%` | `+28.6 bps` | Posição SHORT ativa há 4.8h (PnL: +5.55% · Stop ATR: $1,590.95 · MACRO_BEAR) |
| **SOLUSDT** | $62.87 | 🟠 **HOLD SHORT** | **-1.45%** | `MACRO_BEAR` | `68%` | `+18.4 bps` | Posição SHORT ativa há 2.2h (PnL: +3.78% · Stop ATR: $67.17 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 12:00:56 UTC` | Patrimônio: **$992.61 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,503.78 | 🟠 **HOLD SHORT** | **-2.21%** | `MACRO_BEAR` | `66%` | `+225.2 bps` | Posição SHORT ativa há 5.8h (PnL: +7.12% · Stop ATR: $55,727.81 · MACRO_BEAR) |
| **ETHUSDT** | $1,519.99 | 🟠 **HOLD SHORT** | **-1.76%** | `MACRO_BEAR` | `65%` | `+28.6 bps` | Posição SHORT ativa há 4.5h (PnL: +3.69% · Stop ATR: $1,617.25 · MACRO_BEAR) |
| **SOLUSDT** | $64.10 | 🟠 **HOLD SHORT** | **-1.40%** | `MACRO_BEAR` | `66%` | `+18.4 bps` | Posição SHORT ativa há 2.0h (PnL: +1.90% · Stop ATR: $68.27 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 11:45:42 UTC` | Patrimônio: **$988.92 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,948.24 | 🟠 **HOLD SHORT** | **-1.92%** | `MACRO_BEAR` | `66%` | `+224.3 bps` | Posição SHORT ativa há 5.5h (PnL: +6.34% · Stop ATR: $56,032.40 · MACRO_BEAR) |
| **ETHUSDT** | $1,529.25 | 🟠 **HOLD SHORT** | **-1.56%** | `MACRO_BEAR` | `65%` | `+23.5 bps` | Posição SHORT ativa há 4.2h (PnL: +3.10% · Stop ATR: $1,620.77 · MACRO_BEAR) |
| **SOLUSDT** | $64.64 | 🟠 **HOLD SHORT** | **-1.13%** | `MACRO_BEAR` | `66%` | `+30.1 bps` | Posição SHORT ativa há 1.7h (PnL: +1.07% · Stop ATR: $68.74 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 11:30:52 UTC` | Patrimônio: **$990.59 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,756.07 | 🟠 **HOLD SHORT** | **-1.93%** | `MACRO_BEAR` | `66%` | `+224.3 bps` | Posição SHORT ativa há 5.3h (PnL: +6.68% · Stop ATR: $56,023.63 · MACRO_BEAR) |
| **ETHUSDT** | $1,522.70 | 🟠 **HOLD SHORT** | **-1.57%** | `MACRO_BEAR` | `65%` | `+23.5 bps` | Posição SHORT ativa há 4.0h (PnL: +3.51% · Stop ATR: $1,620.77 · MACRO_BEAR) |
| **SOLUSDT** | $64.50 | 🟠 **HOLD SHORT** | **-1.13%** | `MACRO_BEAR` | `66%` | `+30.1 bps` | Posição SHORT ativa há 1.5h (PnL: +1.29% · Stop ATR: $68.73 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 11:15:48 UTC` | Patrimônio: **$989.43 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $53,010.03 | 🟠 **HOLD SHORT** | **-1.92%** | `MACRO_BEAR` | `66%` | `+224.3 bps` | Posição SHORT ativa há 5.0h (PnL: +6.23% · Stop ATR: $56,119.91 · MACRO_BEAR) |
| **ETHUSDT** | $1,525.47 | 🟠 **HOLD SHORT** | **-1.56%** | `MACRO_BEAR` | `65%` | `+23.5 bps` | Posição SHORT ativa há 3.8h (PnL: +3.34% · Stop ATR: $1,620.43 · MACRO_BEAR) |
| **SOLUSDT** | $64.52 | 🟠 **HOLD SHORT** | **-1.13%** | `MACRO_BEAR` | `66%` | `+30.1 bps` | Posição SHORT ativa há 1.2h (PnL: +1.25% · Stop ATR: $68.73 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 11:01:05 UTC` | Patrimônio: **$990.19 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,916.60 | 🟠 **HOLD SHORT** | **-1.92%** | `MACRO_BEAR` | `66%` | `+224.3 bps` | Posição SHORT ativa há 4.8h (PnL: +6.39% · Stop ATR: $56,091.19 · MACRO_BEAR) |
| **ETHUSDT** | $1,521.71 | 🟠 **HOLD SHORT** | **-1.57%** | `MACRO_BEAR` | `65%` | `+23.5 bps` | Posição SHORT ativa há 3.5h (PnL: +3.58% · Stop ATR: $1,619.63 · MACRO_BEAR) |
| **SOLUSDT** | $64.50 | 🟠 **HOLD SHORT** | **-1.13%** | `MACRO_BEAR` | `66%` | `+30.1 bps` | Posição SHORT ativa há 1.0h (PnL: +1.29% · Stop ATR: $68.69 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 10:45:42 UTC` | Patrimônio: **$989.14 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $52,854.53 | 🟠 **HOLD SHORT** | **-1.66%** | `MACRO_BEAR` | `66%` | `+169.7 bps` | Posição SHORT ativa há 4.5h (PnL: +6.50% · Stop ATR: $56,114.12 · MACRO_BEAR) |
| **ETHUSDT** | $1,526.64 | 🟠 **HOLD SHORT** | **-1.36%** | `MACRO_BEAR` | `65%` | `+10.8 bps` | Posição SHORT ativa há 3.2h (PnL: +3.26% · Stop ATR: $1,625.13 · MACRO_BEAR) |
| **SOLUSDT** | $64.80 | 🟠 **HOLD SHORT** | **-0.87%** | `MACRO_BEAR` | `66%` | `+86.2 bps` | Posição SHORT ativa há 0.7h (PnL: +0.83% · Stop ATR: $69.03 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 10:30:57 UTC` | Patrimônio: **$984.27 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $53,600.72 | 🟠 **HOLD SHORT** | **-1.62%** | `MACRO_BEAR` | `67%` | `+169.7 bps` | Posição SHORT ativa há 4.3h (PnL: +5.18% · Stop ATR: $56,346.17 · MACRO_BEAR) |
| **ETHUSDT** | $1,534.03 | 🟠 **HOLD SHORT** | **-1.35%** | `MACRO_BEAR` | `65%` | `+10.8 bps` | Posição SHORT ativa há 3.0h (PnL: +2.80% · Stop ATR: $1,630.32 · MACRO_BEAR) |
| **SOLUSDT** | $65.53 | 🟠 **HOLD SHORT** | **-0.84%** | `MACRO_BEAR` | `66%` | `+86.2 bps` | Posição SHORT ativa há 0.5h (PnL: -0.29% · Stop ATR: $69.54 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 10:15:47 UTC` | Patrimônio: **$984.02 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $53,690.85 | 🟠 **HOLD SHORT** | **-1.62%** | `MACRO_BEAR` | `67%` | `+169.7 bps` | Posição SHORT ativa há 4.0h (PnL: +5.02% · Stop ATR: $56,346.17 · MACRO_BEAR) |
| **ETHUSDT** | $1,532.74 | 🟠 **HOLD SHORT** | **-1.35%** | `MACRO_BEAR` | `65%` | `+10.8 bps` | Posição SHORT ativa há 2.7h (PnL: +2.88% · Stop ATR: $1,630.32 · MACRO_BEAR) |
| **SOLUSDT** | $65.58 | 🟠 **HOLD SHORT** | **-0.84%** | `MACRO_BEAR` | `66%` | `+86.2 bps` | Posição SHORT ativa há 0.2h (PnL: -0.37% · Stop ATR: $69.54 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-03 10:01:01 UTC` | Patrimônio: **$986.56 USDT** (Caixa: `$463.17`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $53,086.58 | 🟠 **HOLD SHORT** | **-1.65%** | `MACRO_BEAR` | `66%` | `+169.7 bps` | Posição SHORT ativa há 3.8h (PnL: +6.09% · Stop ATR: $56,274.41 · MACRO_BEAR) |
| **ETHUSDT** | $1,531.97 | 🟠 **HOLD SHORT** | **-1.35%** | `MACRO_BEAR` | `65%` | `+10.8 bps` | Posição SHORT ativa há 2.5h (PnL: +2.93% · Stop ATR: $1,629.34 · MACRO_BEAR) |
| **SOLUSDT** | $65.34 | 🔴 **SHORT** | **-0.85%** | `MACRO_BEAR` | `66%` | `+86.2 bps` | Entrada CTA SHORT 1x [A Favor do Macro] · Spread EMA48/168: -0.85% · Peso: 15.2% · Stop ATR: $69.49 |
