# 📋 BOT_TRADE V6.1 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.1 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x` em candle 1h fechado + Hard Stop `-10%` ao vivo), filtro assimétrico contra `LONG` em `MACRO_BEAR` e Ensemble 5x XGBoost com circuit breaker OOS.

**Última Atualização**: `2026-12-25 16:45:43 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-25 16:45:43 UTC` | Patrimônio: **$981.54 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,371.37 | 🟡 **HOLD LONG** | **+3.12%** | `MACRO_BEAR` | `61%` | `+27.5 bps` | Posição LONG ativa há 40.7h (PnL: +4.83% · Stop ATR 1h: $47,730.32 · MACRO_BEAR) |
| **ETHUSDT** | $1,575.81 | 🟡 **HOLD LONG** | **+2.46%** | `MACRO_BEAR` | `65%` | `-7.1 bps` | Posição LONG ativa há 58.7h (PnL: +3.48% · Stop ATR 1h: $1,523.42 · MACRO_BEAR) |
| **SOLUSDT** | $60.96 | 🟡 **HOLD LONG** | **+2.34%** | `MACRO_BEAR` | `70%` | `+27.5 bps` | Posição LONG ativa há 31.7h (PnL: +1.25% · Stop ATR 1h: $58.77 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 16:30:48 UTC` | Patrimônio: **$981.63 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,436.37 | 🟡 **HOLD LONG** | **+3.12%** | `MACRO_BEAR` | `61%` | `+27.5 bps` | Posição LONG ativa há 40.5h (PnL: +4.97% · Stop ATR 1h: $47,730.32 · MACRO_BEAR) |
| **ETHUSDT** | $1,576.21 | 🟡 **HOLD LONG** | **+2.46%** | `MACRO_BEAR` | `65%` | `-7.1 bps` | Posição LONG ativa há 58.5h (PnL: +3.51% · Stop ATR 1h: $1,523.42 · MACRO_BEAR) |
| **SOLUSDT** | $60.94 | 🟡 **HOLD LONG** | **+2.34%** | `MACRO_BEAR` | `70%` | `+27.5 bps` | Posição LONG ativa há 31.5h (PnL: +1.21% · Stop ATR 1h: $58.77 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 16:15:55 UTC` | Patrimônio: **$981.64 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,440.34 | 🟡 **HOLD LONG** | **+3.12%** | `MACRO_BEAR` | `61%` | `+27.5 bps` | Posição LONG ativa há 40.2h (PnL: +4.98% · Stop ATR 1h: $47,730.32 · MACRO_BEAR) |
| **ETHUSDT** | $1,574.48 | 🟡 **HOLD LONG** | **+2.46%** | `MACRO_BEAR` | `65%` | `-7.1 bps` | Posição LONG ativa há 58.2h (PnL: +3.39% · Stop ATR 1h: $1,523.42 · MACRO_BEAR) |
| **SOLUSDT** | $61.01 | 🟡 **HOLD LONG** | **+2.34%** | `MACRO_BEAR` | `70%` | `+27.5 bps` | Posição LONG ativa há 31.2h (PnL: +1.33% · Stop ATR 1h: $58.77 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 16:01:07 UTC` | Patrimônio: **$981.37 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,380.93 | 🟡 **HOLD LONG** | **+3.12%** | `MACRO_BEAR` | `61%` | `+27.5 bps` | Posição LONG ativa há 40.0h (PnL: +4.85% · Stop ATR 1h: $47,730.32 · MACRO_BEAR) |
| **ETHUSDT** | $1,572.07 | 🟡 **HOLD LONG** | **+2.46%** | `MACRO_BEAR` | `65%` | `-7.1 bps` | Posição LONG ativa há 58.0h (PnL: +3.24% · Stop ATR 1h: $1,523.42 · MACRO_BEAR) |
| **SOLUSDT** | $60.93 | 🟡 **HOLD LONG** | **+2.34%** | `MACRO_BEAR` | `70%` | `+27.5 bps` | Posição LONG ativa há 31.0h (PnL: +1.20% · Stop ATR 1h: $58.77 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 15:46:00 UTC` | Patrimônio: **$980.73 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,227.75 | 🟡 **HOLD LONG** | **+3.12%** | `MACRO_BEAR` | `61%` | `+25.5 bps` | Posição LONG ativa há 39.8h (PnL: +4.52% · Stop ATR 1h: $47,733.15 · MACRO_BEAR) |
| **ETHUSDT** | $1,566.59 | 🟡 **HOLD LONG** | **+2.46%** | `MACRO_BEAR` | `67%` | `-4.2 bps` | Posição LONG ativa há 57.8h (PnL: +2.88% · Stop ATR 1h: $1,523.10 · MACRO_BEAR) |
| **SOLUSDT** | $60.73 | 🟡 **HOLD LONG** | **+2.35%** | `MACRO_BEAR` | `71%` | `+26.4 bps` | Posição LONG ativa há 30.8h (PnL: +0.86% · Stop ATR 1h: $58.77 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 15:31:01 UTC` | Patrimônio: **$980.99 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,264.33 | 🟡 **HOLD LONG** | **+3.12%** | `MACRO_BEAR` | `61%` | `+25.5 bps` | Posição LONG ativa há 39.5h (PnL: +4.60% · Stop ATR 1h: $47,733.15 · MACRO_BEAR) |
| **ETHUSDT** | $1,568.21 | 🟡 **HOLD LONG** | **+2.46%** | `MACRO_BEAR` | `67%` | `-4.2 bps` | Posição LONG ativa há 57.5h (PnL: +2.98% · Stop ATR 1h: $1,523.10 · MACRO_BEAR) |
| **SOLUSDT** | $60.88 | 🟡 **HOLD LONG** | **+2.35%** | `MACRO_BEAR` | `71%` | `+26.4 bps` | Posição LONG ativa há 30.5h (PnL: +1.11% · Stop ATR 1h: $58.77 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 15:16:08 UTC` | Patrimônio: **$981.11 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,279.42 | 🟡 **HOLD LONG** | **+3.12%** | `MACRO_BEAR` | `61%` | `+25.5 bps` | Posição LONG ativa há 39.3h (PnL: +4.63% · Stop ATR 1h: $47,733.15 · MACRO_BEAR) |
| **ETHUSDT** | $1,569.05 | 🟡 **HOLD LONG** | **+2.46%** | `MACRO_BEAR` | `67%` | `-4.2 bps` | Posição LONG ativa há 57.3h (PnL: +3.04% · Stop ATR 1h: $1,523.10 · MACRO_BEAR) |
| **SOLUSDT** | $60.94 | 🟡 **HOLD LONG** | **+2.35%** | `MACRO_BEAR` | `71%` | `+26.4 bps` | Posição LONG ativa há 30.3h (PnL: +1.21% · Stop ATR 1h: $58.77 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 15:00:58 UTC` | Patrimônio: **$981.70 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,438.09 | 🟡 **HOLD LONG** | **+3.12%** | `MACRO_BEAR` | `61%` | `+25.5 bps` | Posição LONG ativa há 39.0h (PnL: +4.97% · Stop ATR 1h: $47,733.15 · MACRO_BEAR) |
| **ETHUSDT** | $1,574.74 | 🟡 **HOLD LONG** | **+2.46%** | `MACRO_BEAR` | `67%` | `-4.2 bps` | Posição LONG ativa há 57.0h (PnL: +3.41% · Stop ATR 1h: $1,523.10 · MACRO_BEAR) |
| **SOLUSDT** | $61.07 | 🟡 **HOLD LONG** | **+2.35%** | `MACRO_BEAR` | `71%` | `+26.4 bps` | Posição LONG ativa há 30.0h (PnL: +1.43% · Stop ATR 1h: $58.77 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 14:45:58 UTC` | Patrimônio: **$982.06 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,469.11 | 🟡 **HOLD LONG** | **+3.11%** | `MACRO_BEAR` | `62%` | `+22.5 bps` | Posição LONG ativa há 38.7h (PnL: +5.04% · Stop ATR 1h: $47,743.22 · MACRO_BEAR) |
| **ETHUSDT** | $1,578.26 | 🟡 **HOLD LONG** | **+2.46%** | `MACRO_BEAR` | `69%` | `+8.0 bps` | Posição LONG ativa há 56.7h (PnL: +3.64% · Stop ATR 1h: $1,523.59 · MACRO_BEAR) |
| **SOLUSDT** | $61.24 | 🟡 **HOLD LONG** | **+2.36%** | `MACRO_BEAR` | `71%` | `+45.6 bps` | Posição LONG ativa há 29.7h (PnL: +1.71% · Stop ATR 1h: $58.79 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 14:31:20 UTC` | Patrimônio: **$983.11 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,666.31 | 🟡 **HOLD LONG** | **+3.11%** | `MACRO_BEAR` | `62%` | `+22.5 bps` | Posição LONG ativa há 38.5h (PnL: +5.46% · Stop ATR 1h: $47,743.22 · MACRO_BEAR) |
| **ETHUSDT** | $1,587.26 | 🟡 **HOLD LONG** | **+2.46%** | `MACRO_BEAR` | `69%` | `+8.0 bps` | Posição LONG ativa há 56.5h (PnL: +4.23% · Stop ATR 1h: $1,523.59 · MACRO_BEAR) |
| **SOLUSDT** | $61.64 | 🟡 **HOLD LONG** | **+2.36%** | `MACRO_BEAR` | `71%` | `+45.6 bps` | Posição LONG ativa há 29.5h (PnL: +2.38% · Stop ATR 1h: $58.79 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 14:15:49 UTC` | Patrimônio: **$983.59 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,805.96 | 🟡 **HOLD LONG** | **+3.11%** | `MACRO_BEAR` | `62%` | `+22.5 bps` | Posição LONG ativa há 38.2h (PnL: +5.75% · Stop ATR 1h: $47,743.22 · MACRO_BEAR) |
| **ETHUSDT** | $1,591.65 | 🟡 **HOLD LONG** | **+2.46%** | `MACRO_BEAR` | `69%` | `+8.0 bps` | Posição LONG ativa há 56.2h (PnL: +4.52% · Stop ATR 1h: $1,523.59 · MACRO_BEAR) |
| **SOLUSDT** | $61.73 | 🟡 **HOLD LONG** | **+2.36%** | `MACRO_BEAR` | `71%` | `+45.6 bps` | Posição LONG ativa há 29.2h (PnL: +2.52% · Stop ATR 1h: $58.79 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 14:01:06 UTC` | Patrimônio: **$983.35 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,771.44 | 🟡 **HOLD LONG** | **+3.11%** | `MACRO_BEAR` | `62%` | `+22.5 bps` | Posição LONG ativa há 38.0h (PnL: +5.68% · Stop ATR 1h: $47,743.22 · MACRO_BEAR) |
| **ETHUSDT** | $1,589.19 | 🟡 **HOLD LONG** | **+2.46%** | `MACRO_BEAR` | `69%` | `+8.0 bps` | Posição LONG ativa há 56.0h (PnL: +4.36% · Stop ATR 1h: $1,523.59 · MACRO_BEAR) |
| **SOLUSDT** | $61.65 | 🟡 **HOLD LONG** | **+2.36%** | `MACRO_BEAR` | `71%` | `+45.6 bps` | Posição LONG ativa há 29.0h (PnL: +2.39% · Stop ATR 1h: $58.79 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 13:45:56 UTC` | Patrimônio: **$982.87 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,645.91 | 🟡 **HOLD LONG** | **+3.08%** | `MACRO_BEAR` | `62%` | `+23.4 bps` | Posição LONG ativa há 37.7h (PnL: +5.41% · Stop ATR 1h: $47,792.67 · MACRO_BEAR) |
| **ETHUSDT** | $1,585.89 | 🟡 **HOLD LONG** | **+2.43%** | `MACRO_BEAR` | `68%` | `+22.4 bps` | Posição LONG ativa há 55.7h (PnL: +4.14% · Stop ATR 1h: $1,525.03 · MACRO_BEAR) |
| **SOLUSDT** | $61.48 | 🟡 **HOLD LONG** | **+2.34%** | `MACRO_BEAR` | `71%` | `+25.6 bps` | Posição LONG ativa há 28.7h (PnL: +2.11% · Stop ATR 1h: $58.84 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 13:31:15 UTC` | Patrimônio: **$982.92 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,625.69 | 🟡 **HOLD LONG** | **+3.08%** | `MACRO_BEAR` | `62%` | `+23.4 bps` | Posição LONG ativa há 37.5h (PnL: +5.37% · Stop ATR 1h: $47,792.67 · MACRO_BEAR) |
| **ETHUSDT** | $1,588.03 | 🟡 **HOLD LONG** | **+2.43%** | `MACRO_BEAR` | `68%` | `+22.4 bps` | Posição LONG ativa há 55.5h (PnL: +4.28% · Stop ATR 1h: $1,525.03 · MACRO_BEAR) |
| **SOLUSDT** | $61.47 | 🟡 **HOLD LONG** | **+2.34%** | `MACRO_BEAR` | `71%` | `+25.6 bps` | Posição LONG ativa há 28.5h (PnL: +2.09% · Stop ATR 1h: $58.84 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 13:15:55 UTC` | Patrimônio: **$982.75 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,545.39 | 🟡 **HOLD LONG** | **+3.08%** | `MACRO_BEAR` | `62%` | `+23.4 bps` | Posição LONG ativa há 37.2h (PnL: +5.20% · Stop ATR 1h: $47,792.67 · MACRO_BEAR) |
| **ETHUSDT** | $1,586.15 | 🟡 **HOLD LONG** | **+2.43%** | `MACRO_BEAR` | `68%` | `+22.4 bps` | Posição LONG ativa há 55.2h (PnL: +4.16% · Stop ATR 1h: $1,525.03 · MACRO_BEAR) |
| **SOLUSDT** | $61.49 | 🟡 **HOLD LONG** | **+2.34%** | `MACRO_BEAR` | `71%` | `+25.6 bps` | Posição LONG ativa há 28.2h (PnL: +2.13% · Stop ATR 1h: $58.84 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 13:01:11 UTC` | Patrimônio: **$985.08 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,178.63 | 🟡 **HOLD LONG** | **+3.08%** | `MACRO_BEAR` | `62%` | `+23.4 bps` | Posição LONG ativa há 37.0h (PnL: +6.54% · Stop ATR 1h: $47,792.67 · MACRO_BEAR) |
| **ETHUSDT** | $1,605.51 | 🟡 **HOLD LONG** | **+2.43%** | `MACRO_BEAR` | `68%` | `+22.4 bps` | Posição LONG ativa há 55.0h (PnL: +5.43% · Stop ATR 1h: $1,525.03 · MACRO_BEAR) |
| **SOLUSDT** | $62.12 | 🟡 **HOLD LONG** | **+2.34%** | `MACRO_BEAR` | `71%` | `+25.6 bps` | Posição LONG ativa há 28.0h (PnL: +3.17% · Stop ATR 1h: $58.84 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 12:45:42 UTC` | Patrimônio: **$985.60 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,312.21 | 🟡 **HOLD LONG** | **+3.02%** | `MACRO_BEAR` | `62%` | `+14.6 bps` | Posição LONG ativa há 36.7h (PnL: +6.83% · Stop ATR 1h: $47,784.72 · MACRO_BEAR) |
| **ETHUSDT** | $1,609.18 | 🟡 **HOLD LONG** | **+2.36%** | `MACRO_BEAR` | `69%` | `+28.7 bps` | Posição LONG ativa há 54.7h (PnL: +5.67% · Stop ATR 1h: $1,524.74 · MACRO_BEAR) |
| **SOLUSDT** | $62.30 | 🟡 **HOLD LONG** | **+2.28%** | `MACRO_BEAR` | `71%` | `+12.7 bps` | Posição LONG ativa há 27.7h (PnL: +3.47% · Stop ATR 1h: $58.83 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 12:31:08 UTC` | Patrimônio: **$985.83 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,366.33 | 🟡 **HOLD LONG** | **+3.02%** | `MACRO_BEAR` | `62%` | `+14.6 bps` | Posição LONG ativa há 36.5h (PnL: +6.94% · Stop ATR 1h: $47,784.72 · MACRO_BEAR) |
| **ETHUSDT** | $1,611.96 | 🟡 **HOLD LONG** | **+2.36%** | `MACRO_BEAR` | `69%` | `+28.7 bps` | Posição LONG ativa há 54.5h (PnL: +5.86% · Stop ATR 1h: $1,524.74 · MACRO_BEAR) |
| **SOLUSDT** | $62.33 | 🟡 **HOLD LONG** | **+2.28%** | `MACRO_BEAR` | `71%` | `+12.7 bps` | Posição LONG ativa há 27.5h (PnL: +3.52% · Stop ATR 1h: $58.83 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 12:15:44 UTC` | Patrimônio: **$985.65 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,273.29 | 🟡 **HOLD LONG** | **+3.02%** | `MACRO_BEAR` | `62%` | `+14.6 bps` | Posição LONG ativa há 36.2h (PnL: +6.74% · Stop ATR 1h: $47,784.72 · MACRO_BEAR) |
| **ETHUSDT** | $1,611.25 | 🟡 **HOLD LONG** | **+2.36%** | `MACRO_BEAR` | `69%` | `+28.7 bps` | Posição LONG ativa há 54.2h (PnL: +5.81% · Stop ATR 1h: $1,524.74 · MACRO_BEAR) |
| **SOLUSDT** | $62.32 | 🟡 **HOLD LONG** | **+2.28%** | `MACRO_BEAR` | `71%` | `+12.7 bps` | Posição LONG ativa há 27.2h (PnL: +3.50% · Stop ATR 1h: $58.83 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 12:01:03 UTC` | Patrimônio: **$985.76 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,353.87 | 🟡 **HOLD LONG** | **+3.02%** | `MACRO_BEAR` | `62%` | `+14.6 bps` | Posição LONG ativa há 36.0h (PnL: +6.92% · Stop ATR 1h: $47,784.72 · MACRO_BEAR) |
| **ETHUSDT** | $1,609.72 | 🟡 **HOLD LONG** | **+2.36%** | `MACRO_BEAR` | `69%` | `+28.7 bps` | Posição LONG ativa há 54.0h (PnL: +5.71% · Stop ATR 1h: $1,524.74 · MACRO_BEAR) |
| **SOLUSDT** | $62.38 | 🟡 **HOLD LONG** | **+2.28%** | `MACRO_BEAR` | `71%` | `+12.7 bps` | Posição LONG ativa há 27.0h (PnL: +3.60% · Stop ATR 1h: $58.83 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 11:45:43 UTC` | Patrimônio: **$985.59 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,326.91 | 🟡 **HOLD LONG** | **+2.94%** | `MACRO_BEAR` | `62%` | `+19.2 bps` | Posição LONG ativa há 35.7h (PnL: +6.86% · Stop ATR 1h: $47,779.01 · MACRO_BEAR) |
| **ETHUSDT** | $1,607.59 | 🟡 **HOLD LONG** | **+2.29%** | `MACRO_BEAR` | `69%` | `+20.4 bps` | Posição LONG ativa há 53.7h (PnL: +5.57% · Stop ATR 1h: $1,524.49 · MACRO_BEAR) |
| **SOLUSDT** | $62.33 | 🟡 **HOLD LONG** | **+2.22%** | `MACRO_BEAR` | `71%` | `+20.8 bps` | Posição LONG ativa há 26.7h (PnL: +3.52% · Stop ATR 1h: $58.78 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 11:30:57 UTC` | Patrimônio: **$985.30 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,230.78 | 🟡 **HOLD LONG** | **+2.94%** | `MACRO_BEAR` | `62%` | `+19.2 bps` | Posição LONG ativa há 35.5h (PnL: +6.65% · Stop ATR 1h: $47,779.01 · MACRO_BEAR) |
| **ETHUSDT** | $1,604.67 | 🟡 **HOLD LONG** | **+2.29%** | `MACRO_BEAR` | `69%` | `+20.4 bps` | Posição LONG ativa há 53.5h (PnL: +5.38% · Stop ATR 1h: $1,524.49 · MACRO_BEAR) |
| **SOLUSDT** | $62.30 | 🟡 **HOLD LONG** | **+2.22%** | `MACRO_BEAR` | `71%` | `+20.8 bps` | Posição LONG ativa há 26.5h (PnL: +3.47% · Stop ATR 1h: $58.78 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 11:15:45 UTC` | Patrimônio: **$985.28 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,191.79 | 🟡 **HOLD LONG** | **+2.94%** | `MACRO_BEAR` | `62%` | `+19.2 bps` | Posição LONG ativa há 35.2h (PnL: +6.57% · Stop ATR 1h: $47,779.01 · MACRO_BEAR) |
| **ETHUSDT** | $1,607.11 | 🟡 **HOLD LONG** | **+2.29%** | `MACRO_BEAR` | `69%` | `+20.4 bps` | Posição LONG ativa há 53.2h (PnL: +5.54% · Stop ATR 1h: $1,524.49 · MACRO_BEAR) |
| **SOLUSDT** | $62.23 | 🟡 **HOLD LONG** | **+2.22%** | `MACRO_BEAR` | `71%` | `+20.8 bps` | Posição LONG ativa há 26.2h (PnL: +3.35% · Stop ATR 1h: $58.78 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 11:01:10 UTC` | Patrimônio: **$985.96 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,400.01 | 🟡 **HOLD LONG** | **+2.94%** | `MACRO_BEAR` | `62%` | `+19.2 bps` | Posição LONG ativa há 35.0h (PnL: +7.01% · Stop ATR 1h: $47,779.01 · MACRO_BEAR) |
| **ETHUSDT** | $1,613.04 | 🟡 **HOLD LONG** | **+2.29%** | `MACRO_BEAR` | `69%` | `+20.4 bps` | Posição LONG ativa há 53.0h (PnL: +5.93% · Stop ATR 1h: $1,524.49 · MACRO_BEAR) |
| **SOLUSDT** | $62.37 | 🟡 **HOLD LONG** | **+2.22%** | `MACRO_BEAR` | `71%` | `+20.8 bps` | Posição LONG ativa há 26.0h (PnL: +3.59% · Stop ATR 1h: $58.78 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 10:45:50 UTC` | Patrimônio: **$986.74 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,580.02 | 🟡 **HOLD LONG** | **+2.86%** | `MACRO_BEAR` | `62%` | `+17.4 bps` | Posição LONG ativa há 34.7h (PnL: +7.40% · Stop ATR 1h: $47,734.52 · MACRO_BEAR) |
| **ETHUSDT** | $1,618.94 | 🟡 **HOLD LONG** | **+2.20%** | `MACRO_BEAR` | `69%` | `+54.3 bps` | Posição LONG ativa há 52.7h (PnL: +6.31% · Stop ATR 1h: $1,510.48 · MACRO_BEAR) |
| **SOLUSDT** | $62.65 | 🟡 **HOLD LONG** | **+2.15%** | `MACRO_BEAR` | `71%` | `+17.3 bps` | Posição LONG ativa há 25.7h (PnL: +4.05% · Stop ATR 1h: $58.48 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 10:30:52 UTC` | Patrimônio: **$986.20 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,487.86 | 🟡 **HOLD LONG** | **+2.86%** | `MACRO_BEAR` | `62%` | `+17.4 bps` | Posição LONG ativa há 34.5h (PnL: +7.20% · Stop ATR 1h: $47,734.52 · MACRO_BEAR) |
| **ETHUSDT** | $1,614.25 | 🟡 **HOLD LONG** | **+2.20%** | `MACRO_BEAR` | `69%` | `+54.3 bps` | Posição LONG ativa há 52.5h (PnL: +6.01% · Stop ATR 1h: $1,510.48 · MACRO_BEAR) |
| **SOLUSDT** | $62.44 | 🟡 **HOLD LONG** | **+2.15%** | `MACRO_BEAR` | `71%` | `+17.3 bps` | Posição LONG ativa há 25.5h (PnL: +3.70% · Stop ATR 1h: $58.48 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 10:15:53 UTC` | Patrimônio: **$985.00 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,372.97 | 🟡 **HOLD LONG** | **+2.86%** | `MACRO_BEAR` | `62%` | `+17.4 bps` | Posição LONG ativa há 34.2h (PnL: +6.96% · Stop ATR 1h: $47,734.52 · MACRO_BEAR) |
| **ETHUSDT** | $1,597.58 | 🟡 **HOLD LONG** | **+2.20%** | `MACRO_BEAR` | `69%` | `+54.3 bps` | Posição LONG ativa há 52.2h (PnL: +4.91% · Stop ATR 1h: $1,510.48 · MACRO_BEAR) |
| **SOLUSDT** | $62.09 | 🟡 **HOLD LONG** | **+2.15%** | `MACRO_BEAR` | `71%` | `+17.3 bps` | Posição LONG ativa há 25.2h (PnL: +3.12% · Stop ATR 1h: $58.48 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 10:01:03 UTC` | Patrimônio: **$985.13 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,419.92 | 🟡 **HOLD LONG** | **+2.86%** | `MACRO_BEAR` | `62%` | `+17.4 bps` | Posição LONG ativa há 34.0h (PnL: +7.06% · Stop ATR 1h: $47,734.52 · MACRO_BEAR) |
| **ETHUSDT** | $1,598.68 | 🟡 **HOLD LONG** | **+2.20%** | `MACRO_BEAR` | `69%` | `+54.3 bps` | Posição LONG ativa há 52.0h (PnL: +4.98% · Stop ATR 1h: $1,510.48 · MACRO_BEAR) |
| **SOLUSDT** | $62.11 | 🟡 **HOLD LONG** | **+2.15%** | `MACRO_BEAR` | `71%` | `+17.3 bps` | Posição LONG ativa há 25.0h (PnL: +3.16% · Stop ATR 1h: $58.48 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 09:45:56 UTC` | Patrimônio: **$985.15 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,278.64 | 🟡 **HOLD LONG** | **+2.77%** | `MACRO_BEAR` | `62%` | `+18.2 bps` | Posição LONG ativa há 33.7h (PnL: +6.76% · Stop ATR 1h: $47,443.68 · MACRO_BEAR) |
| **ETHUSDT** | $1,600.27 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `69%` | `+49.2 bps` | Posição LONG ativa há 51.7h (PnL: +5.09% · Stop ATR 1h: $1,506.60 · MACRO_BEAR) |
| **SOLUSDT** | $62.27 | 🟡 **HOLD LONG** | **+2.09%** | `MACRO_BEAR` | `71%` | `-2.4 bps` | Posição LONG ativa há 24.7h (PnL: +3.42% · Stop ATR 1h: $58.47 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 09:30:46 UTC` | Patrimônio: **$984.46 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,103.36 | 🟡 **HOLD LONG** | **+2.77%** | `MACRO_BEAR` | `62%` | `+18.2 bps` | Posição LONG ativa há 33.5h (PnL: +6.38% · Stop ATR 1h: $47,443.68 · MACRO_BEAR) |
| **ETHUSDT** | $1,596.85 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `69%` | `+49.2 bps` | Posição LONG ativa há 51.5h (PnL: +4.86% · Stop ATR 1h: $1,506.60 · MACRO_BEAR) |
| **SOLUSDT** | $61.97 | 🟡 **HOLD LONG** | **+2.09%** | `MACRO_BEAR` | `71%` | `-2.4 bps` | Posição LONG ativa há 24.5h (PnL: +2.92% · Stop ATR 1h: $58.47 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 09:15:55 UTC` | Patrimônio: **$984.21 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,038.31 | 🟡 **HOLD LONG** | **+2.77%** | `MACRO_BEAR` | `62%` | `+18.2 bps` | Posição LONG ativa há 33.2h (PnL: +6.25% · Stop ATR 1h: $47,443.68 · MACRO_BEAR) |
| **ETHUSDT** | $1,594.29 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `69%` | `+49.2 bps` | Posição LONG ativa há 51.2h (PnL: +4.69% · Stop ATR 1h: $1,506.60 · MACRO_BEAR) |
| **SOLUSDT** | $61.92 | 🟡 **HOLD LONG** | **+2.09%** | `MACRO_BEAR` | `71%` | `-2.4 bps` | Posição LONG ativa há 24.2h (PnL: +2.84% · Stop ATR 1h: $58.47 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 09:00:53 UTC` | Patrimônio: **$984.30 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $50,043.58 | 🟡 **HOLD LONG** | **+2.77%** | `MACRO_BEAR` | `62%` | `+18.2 bps` | Posição LONG ativa há 33.0h (PnL: +6.26% · Stop ATR 1h: $47,443.68 · MACRO_BEAR) |
| **ETHUSDT** | $1,593.81 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `69%` | `+49.2 bps` | Posição LONG ativa há 51.0h (PnL: +4.66% · Stop ATR 1h: $1,506.60 · MACRO_BEAR) |
| **SOLUSDT** | $62.02 | 🟡 **HOLD LONG** | **+2.09%** | `MACRO_BEAR` | `71%` | `-2.4 bps` | Posição LONG ativa há 24.0h (PnL: +3.01% · Stop ATR 1h: $58.47 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 08:45:50 UTC` | Patrimônio: **$983.83 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,897.03 | 🟡 **HOLD LONG** | **+2.70%** | `MACRO_BEAR` | `62%` | `+11.6 bps` | Posição LONG ativa há 32.7h (PnL: +5.95% · Stop ATR 1h: $47,202.28 · MACRO_BEAR) |
| **ETHUSDT** | $1,589.14 | 🟡 **HOLD LONG** | **+2.07%** | `MACRO_BEAR` | `68%` | `+38.8 bps` | Posição LONG ativa há 50.7h (PnL: +4.36% · Stop ATR 1h: $1,504.53 · MACRO_BEAR) |
| **SOLUSDT** | $61.95 | 🟡 **HOLD LONG** | **+2.03%** | `MACRO_BEAR` | `71%` | `+28.4 bps` | Posição LONG ativa há 23.7h (PnL: +2.89% · Stop ATR 1h: $58.26 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 08:30:51 UTC` | Patrimônio: **$983.51 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,885.14 | 🟡 **HOLD LONG** | **+2.70%** | `MACRO_BEAR` | `62%` | `+11.6 bps` | Posição LONG ativa há 32.5h (PnL: +5.92% · Stop ATR 1h: $47,202.28 · MACRO_BEAR) |
| **ETHUSDT** | $1,583.64 | 🟡 **HOLD LONG** | **+2.07%** | `MACRO_BEAR` | `68%` | `+38.8 bps` | Posição LONG ativa há 50.5h (PnL: +4.00% · Stop ATR 1h: $1,504.53 · MACRO_BEAR) |
| **SOLUSDT** | $61.88 | 🟡 **HOLD LONG** | **+2.03%** | `MACRO_BEAR` | `71%` | `+28.4 bps` | Posição LONG ativa há 23.5h (PnL: +2.77% · Stop ATR 1h: $58.26 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 08:15:43 UTC` | Patrimônio: **$983.09 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,807.65 | 🟡 **HOLD LONG** | **+2.70%** | `MACRO_BEAR` | `62%` | `+11.6 bps` | Posição LONG ativa há 32.2h (PnL: +5.76% · Stop ATR 1h: $47,202.28 · MACRO_BEAR) |
| **ETHUSDT** | $1,579.22 | 🟡 **HOLD LONG** | **+2.07%** | `MACRO_BEAR` | `68%` | `+38.8 bps` | Posição LONG ativa há 50.2h (PnL: +3.71% · Stop ATR 1h: $1,504.53 · MACRO_BEAR) |
| **SOLUSDT** | $61.75 | 🟡 **HOLD LONG** | **+2.03%** | `MACRO_BEAR` | `71%` | `+28.4 bps` | Posição LONG ativa há 23.2h (PnL: +2.56% · Stop ATR 1h: $58.26 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-25 08:01:03 UTC` | Patrimônio: **$983.06 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,777.75 | 🟡 **HOLD LONG** | **+2.70%** | `MACRO_BEAR` | `62%` | `+11.6 bps` | Posição LONG ativa há 32.0h (PnL: +5.69% · Stop ATR 1h: $47,202.28 · MACRO_BEAR) |
| **ETHUSDT** | $1,576.67 | 🟡 **HOLD LONG** | **+2.07%** | `MACRO_BEAR` | `68%` | `+38.8 bps` | Posição LONG ativa há 50.0h (PnL: +3.54% · Stop ATR 1h: $1,504.53 · MACRO_BEAR) |
| **SOLUSDT** | $61.88 | 🟡 **HOLD LONG** | **+2.03%** | `MACRO_BEAR` | `71%` | `+28.4 bps` | Posição LONG ativa há 23.0h (PnL: +2.77% · Stop ATR 1h: $58.26 · MACRO_BEAR) |
