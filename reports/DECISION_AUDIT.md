# 📋 BOT_TRADE V6.1 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.1 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x` em candle 1h fechado + Hard Stop `-10%` ao vivo), filtro assimétrico contra `LONG` em `MACRO_BEAR` e Ensemble 5x XGBoost com circuit breaker OOS.

**Última Atualização**: `2026-12-26 22:46:03 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-26 22:46:03 UTC` | Patrimônio: **$980.18 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,207.26 | 🟡 **HOLD LONG** | **+2.67%** | `MACRO_BEAR` | `60%` | `+26.1 bps` | Posição LONG ativa há 70.8h (PnL: +4.48% · Stop ATR 1h: $48,242.44 · MACRO_BEAR) |
| **ETHUSDT** | $1,574.03 | 🟡 **HOLD LONG** | **+2.09%** | `MACRO_BEAR` | `62%` | `+20.8 bps` | Posição LONG ativa há 88.8h (PnL: +3.36% · Stop ATR 1h: $1,538.03 · MACRO_BEAR) |
| **SOLUSDT** | $59.89 | 🟡 **HOLD LONG** | **+1.32%** | `MACRO_BEAR` | `66%` | `+91.4 bps` | Posição LONG ativa há 61.7h (PnL: -0.53% · Stop ATR 1h: $59.67 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 22:31:08 UTC` | Patrimônio: **$979.70 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,070.00 | 🟡 **HOLD LONG** | **+2.67%** | `MACRO_BEAR` | `60%` | `+26.1 bps` | Posição LONG ativa há 70.5h (PnL: +4.19% · Stop ATR 1h: $48,242.44 · MACRO_BEAR) |
| **ETHUSDT** | $1,569.33 | 🟡 **HOLD LONG** | **+2.09%** | `MACRO_BEAR` | `62%` | `+20.8 bps` | Posição LONG ativa há 88.5h (PnL: +3.06% · Stop ATR 1h: $1,538.03 · MACRO_BEAR) |
| **SOLUSDT** | $59.80 | 🟡 **HOLD LONG** | **+1.32%** | `MACRO_BEAR` | `66%` | `+91.4 bps` | Posição LONG ativa há 61.5h (PnL: -0.68% · Stop ATR 1h: $59.67 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 22:15:51 UTC` | Patrimônio: **$980.51 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,291.19 | 🟡 **HOLD LONG** | **+2.67%** | `MACRO_BEAR` | `60%` | `+26.1 bps` | Posição LONG ativa há 70.2h (PnL: +4.66% · Stop ATR 1h: $48,242.44 · MACRO_BEAR) |
| **ETHUSDT** | $1,575.87 | 🟡 **HOLD LONG** | **+2.09%** | `MACRO_BEAR` | `62%` | `+20.8 bps` | Posição LONG ativa há 88.2h (PnL: +3.49% · Stop ATR 1h: $1,538.03 · MACRO_BEAR) |
| **SOLUSDT** | $60.02 | 🟡 **HOLD LONG** | **+1.32%** | `MACRO_BEAR` | `66%` | `+91.4 bps` | Posição LONG ativa há 61.2h (PnL: -0.32% · Stop ATR 1h: $59.67 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 22:00:55 UTC` | Patrimônio: **$980.40 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,258.40 | 🟡 **HOLD LONG** | **+2.67%** | `MACRO_BEAR` | `60%` | `+26.1 bps` | Posição LONG ativa há 70.0h (PnL: +4.59% · Stop ATR 1h: $48,242.44 · MACRO_BEAR) |
| **ETHUSDT** | $1,574.84 | 🟡 **HOLD LONG** | **+2.09%** | `MACRO_BEAR` | `62%` | `+20.8 bps` | Posição LONG ativa há 88.0h (PnL: +3.42% · Stop ATR 1h: $1,538.03 · MACRO_BEAR) |
| **SOLUSDT** | $60.00 | 🟡 **HOLD LONG** | **+1.32%** | `MACRO_BEAR` | `66%` | `+91.4 bps` | Posição LONG ativa há 61.0h (PnL: -0.35% · Stop ATR 1h: $59.67 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 21:46:01 UTC` | Patrimônio: **$980.08 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,198.24 | 🟡 **HOLD LONG** | **+2.70%** | `MACRO_BEAR` | `60%` | `+22.8 bps` | Posição LONG ativa há 69.8h (PnL: +4.46% · Stop ATR 1h: $48,238.70 · MACRO_BEAR) |
| **ETHUSDT** | $1,572.29 | 🟡 **HOLD LONG** | **+2.11%** | `MACRO_BEAR` | `62%` | `+12.4 bps` | Posição LONG ativa há 87.8h (PnL: +3.25% · Stop ATR 1h: $1,538.08 · MACRO_BEAR) |
| **SOLUSDT** | $59.87 | 🟡 **HOLD LONG** | **+1.36%** | `MACRO_BEAR` | `66%` | `+79.8 bps` | Posição LONG ativa há 60.8h (PnL: -0.56% · Stop ATR 1h: $59.66 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 21:30:49 UTC` | Patrimônio: **$979.80 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,182.86 | 🟡 **HOLD LONG** | **+2.70%** | `MACRO_BEAR` | `60%` | `+22.8 bps` | Posição LONG ativa há 69.5h (PnL: +4.43% · Stop ATR 1h: $48,238.70 · MACRO_BEAR) |
| **ETHUSDT** | $1,569.00 | 🟡 **HOLD LONG** | **+2.11%** | `MACRO_BEAR` | `62%` | `+12.4 bps` | Posição LONG ativa há 87.5h (PnL: +3.03% · Stop ATR 1h: $1,538.08 · MACRO_BEAR) |
| **SOLUSDT** | $59.75 | 🟡 **HOLD LONG** | **+1.36%** | `MACRO_BEAR` | `66%` | `+79.8 bps` | Posição LONG ativa há 60.5h (PnL: -0.76% · Stop ATR 1h: $59.66 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 21:15:59 UTC` | Patrimônio: **$980.92 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,406.75 | 🟡 **HOLD LONG** | **+2.70%** | `MACRO_BEAR` | `60%` | `+22.8 bps` | Posição LONG ativa há 69.2h (PnL: +4.90% · Stop ATR 1h: $48,238.70 · MACRO_BEAR) |
| **ETHUSDT** | $1,577.25 | 🟡 **HOLD LONG** | **+2.11%** | `MACRO_BEAR` | `62%` | `+12.4 bps` | Posição LONG ativa há 87.2h (PnL: +3.58% · Stop ATR 1h: $1,538.08 · MACRO_BEAR) |
| **SOLUSDT** | $60.21 | 🟡 **HOLD LONG** | **+1.36%** | `MACRO_BEAR` | `66%` | `+79.8 bps` | Posição LONG ativa há 60.2h (PnL: +0.00% · Stop ATR 1h: $59.66 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 21:01:04 UTC` | Patrimônio: **$981.07 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,414.86 | 🟡 **HOLD LONG** | **+2.70%** | `MACRO_BEAR` | `60%` | `+22.8 bps` | Posição LONG ativa há 69.0h (PnL: +4.92% · Stop ATR 1h: $48,238.70 · MACRO_BEAR) |
| **ETHUSDT** | $1,578.99 | 🟡 **HOLD LONG** | **+2.11%** | `MACRO_BEAR` | `62%` | `+12.4 bps` | Posição LONG ativa há 87.0h (PnL: +3.69% · Stop ATR 1h: $1,538.08 · MACRO_BEAR) |
| **SOLUSDT** | $60.28 | 🟡 **HOLD LONG** | **+1.36%** | `MACRO_BEAR` | `66%` | `+79.8 bps` | Posição LONG ativa há 60.0h (PnL: +0.12% · Stop ATR 1h: $59.66 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 20:45:47 UTC` | Patrimônio: **$981.22 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,456.24 | 🟡 **HOLD LONG** | **+2.72%** | `MACRO_BEAR` | `60%` | `+25.5 bps` | Posição LONG ativa há 68.7h (PnL: +5.01% · Stop ATR 1h: $48,228.33 · MACRO_BEAR) |
| **ETHUSDT** | $1,580.81 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `62%` | `+13.1 bps` | Posição LONG ativa há 86.7h (PnL: +3.81% · Stop ATR 1h: $1,537.64 · MACRO_BEAR) |
| **SOLUSDT** | $60.29 | 🟡 **HOLD LONG** | **+1.38%** | `MACRO_BEAR` | `66%` | `+81.2 bps` | Posição LONG ativa há 59.7h (PnL: +0.13% · Stop ATR 1h: $59.65 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 20:30:44 UTC` | Patrimônio: **$981.05 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,440.79 | 🟡 **HOLD LONG** | **+2.72%** | `MACRO_BEAR` | `60%` | `+25.5 bps` | Posição LONG ativa há 68.5h (PnL: +4.98% · Stop ATR 1h: $48,228.33 · MACRO_BEAR) |
| **ETHUSDT** | $1,578.35 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `62%` | `+13.1 bps` | Posição LONG ativa há 86.5h (PnL: +3.65% · Stop ATR 1h: $1,537.64 · MACRO_BEAR) |
| **SOLUSDT** | $60.25 | 🟡 **HOLD LONG** | **+1.38%** | `MACRO_BEAR` | `66%` | `+81.2 bps` | Posição LONG ativa há 59.5h (PnL: +0.07% · Stop ATR 1h: $59.65 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 20:15:42 UTC` | Patrimônio: **$980.76 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,370.11 | 🟡 **HOLD LONG** | **+2.72%** | `MACRO_BEAR` | `60%` | `+25.5 bps` | Posição LONG ativa há 68.2h (PnL: +4.83% · Stop ATR 1h: $48,228.33 · MACRO_BEAR) |
| **ETHUSDT** | $1,575.89 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `62%` | `+13.1 bps` | Posição LONG ativa há 86.2h (PnL: +3.49% · Stop ATR 1h: $1,537.64 · MACRO_BEAR) |
| **SOLUSDT** | $60.16 | 🟡 **HOLD LONG** | **+1.38%** | `MACRO_BEAR` | `66%` | `+81.2 bps` | Posição LONG ativa há 59.2h (PnL: -0.08% · Stop ATR 1h: $59.65 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 20:00:47 UTC` | Patrimônio: **$981.22 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,464.39 | 🟡 **HOLD LONG** | **+2.72%** | `MACRO_BEAR` | `60%` | `+25.5 bps` | Posição LONG ativa há 68.0h (PnL: +5.03% · Stop ATR 1h: $48,228.33 · MACRO_BEAR) |
| **ETHUSDT** | $1,580.49 | 🟡 **HOLD LONG** | **+2.12%** | `MACRO_BEAR` | `62%` | `+13.1 bps` | Posição LONG ativa há 86.0h (PnL: +3.79% · Stop ATR 1h: $1,537.64 · MACRO_BEAR) |
| **SOLUSDT** | $60.30 | 🟡 **HOLD LONG** | **+1.38%** | `MACRO_BEAR` | `66%` | `+81.2 bps` | Posição LONG ativa há 59.0h (PnL: +0.15% · Stop ATR 1h: $59.65 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 19:46:02 UTC` | Patrimônio: **$981.05 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,436.99 | 🟡 **HOLD LONG** | **+2.74%** | `MACRO_BEAR` | `60%` | `+27.1 bps` | Posição LONG ativa há 67.8h (PnL: +4.97% · Stop ATR 1h: $48,225.84 · MACRO_BEAR) |
| **ETHUSDT** | $1,578.75 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `62%` | `+13.6 bps` | Posição LONG ativa há 85.8h (PnL: +3.67% · Stop ATR 1h: $1,537.66 · MACRO_BEAR) |
| **SOLUSDT** | $60.24 | 🟡 **HOLD LONG** | **+1.40%** | `MACRO_BEAR` | `66%` | `+80.5 bps` | Posição LONG ativa há 58.8h (PnL: +0.05% · Stop ATR 1h: $59.63 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 19:30:56 UTC` | Patrimônio: **$981.26 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,488.12 | 🟡 **HOLD LONG** | **+2.74%** | `MACRO_BEAR` | `60%` | `+27.1 bps` | Posição LONG ativa há 67.5h (PnL: +5.08% · Stop ATR 1h: $48,225.84 · MACRO_BEAR) |
| **ETHUSDT** | $1,580.83 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `62%` | `+13.6 bps` | Posição LONG ativa há 85.5h (PnL: +3.81% · Stop ATR 1h: $1,537.66 · MACRO_BEAR) |
| **SOLUSDT** | $60.29 | 🟡 **HOLD LONG** | **+1.40%** | `MACRO_BEAR` | `66%` | `+80.5 bps` | Posição LONG ativa há 58.5h (PnL: +0.13% · Stop ATR 1h: $59.63 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 19:15:52 UTC` | Patrimônio: **$981.19 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,499.15 | 🟡 **HOLD LONG** | **+2.74%** | `MACRO_BEAR` | `60%` | `+27.1 bps` | Posição LONG ativa há 67.2h (PnL: +5.10% · Stop ATR 1h: $48,225.84 · MACRO_BEAR) |
| **ETHUSDT** | $1,579.81 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `62%` | `+13.6 bps` | Posição LONG ativa há 85.2h (PnL: +3.74% · Stop ATR 1h: $1,537.66 · MACRO_BEAR) |
| **SOLUSDT** | $60.24 | 🟡 **HOLD LONG** | **+1.40%** | `MACRO_BEAR` | `66%` | `+80.5 bps` | Posição LONG ativa há 58.2h (PnL: +0.05% · Stop ATR 1h: $59.63 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 19:01:03 UTC` | Patrimônio: **$981.45 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,579.72 | 🟡 **HOLD LONG** | **+2.74%** | `MACRO_BEAR` | `60%` | `+27.1 bps` | Posição LONG ativa há 67.0h (PnL: +5.27% · Stop ATR 1h: $48,225.84 · MACRO_BEAR) |
| **ETHUSDT** | $1,581.55 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `62%` | `+13.6 bps` | Posição LONG ativa há 85.0h (PnL: +3.86% · Stop ATR 1h: $1,537.66 · MACRO_BEAR) |
| **SOLUSDT** | $60.32 | 🟡 **HOLD LONG** | **+1.40%** | `MACRO_BEAR` | `66%` | `+80.5 bps` | Posição LONG ativa há 58.0h (PnL: +0.18% · Stop ATR 1h: $59.63 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 18:45:57 UTC` | Patrimônio: **$981.70 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,642.66 | 🟡 **HOLD LONG** | **+2.74%** | `MACRO_BEAR` | `60%` | `+27.7 bps` | Posição LONG ativa há 66.7h (PnL: +5.41% · Stop ATR 1h: $48,237.24 · MACRO_BEAR) |
| **ETHUSDT** | $1,583.27 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `62%` | `+11.9 bps` | Posição LONG ativa há 84.7h (PnL: +3.97% · Stop ATR 1h: $1,538.17 · MACRO_BEAR) |
| **SOLUSDT** | $60.41 | 🟡 **HOLD LONG** | **+1.42%** | `MACRO_BEAR` | `66%` | `+80.1 bps` | Posição LONG ativa há 57.7h (PnL: +0.33% · Stop ATR 1h: $59.60 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 18:30:43 UTC` | Patrimônio: **$981.57 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,611.94 | 🟡 **HOLD LONG** | **+2.74%** | `MACRO_BEAR` | `60%` | `+27.7 bps` | Posição LONG ativa há 66.5h (PnL: +5.34% · Stop ATR 1h: $48,237.24 · MACRO_BEAR) |
| **ETHUSDT** | $1,583.73 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `62%` | `+11.9 bps` | Posição LONG ativa há 84.5h (PnL: +4.00% · Stop ATR 1h: $1,538.17 · MACRO_BEAR) |
| **SOLUSDT** | $60.30 | 🟡 **HOLD LONG** | **+1.42%** | `MACRO_BEAR` | `66%` | `+80.1 bps` | Posição LONG ativa há 57.5h (PnL: +0.15% · Stop ATR 1h: $59.60 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 18:15:52 UTC` | Patrimônio: **$981.52 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,592.23 | 🟡 **HOLD LONG** | **+2.74%** | `MACRO_BEAR` | `60%` | `+27.7 bps` | Posição LONG ativa há 66.2h (PnL: +5.30% · Stop ATR 1h: $48,237.24 · MACRO_BEAR) |
| **ETHUSDT** | $1,584.18 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `62%` | `+11.9 bps` | Posição LONG ativa há 84.2h (PnL: +4.03% · Stop ATR 1h: $1,538.17 · MACRO_BEAR) |
| **SOLUSDT** | $60.26 | 🟡 **HOLD LONG** | **+1.42%** | `MACRO_BEAR` | `66%` | `+80.1 bps` | Posição LONG ativa há 57.2h (PnL: +0.08% · Stop ATR 1h: $59.60 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 18:00:55 UTC` | Patrimônio: **$980.92 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,417.19 | 🟡 **HOLD LONG** | **+2.74%** | `MACRO_BEAR` | `60%` | `+27.7 bps` | Posição LONG ativa há 66.0h (PnL: +4.93% · Stop ATR 1h: $48,237.24 · MACRO_BEAR) |
| **ETHUSDT** | $1,579.37 | 🟡 **HOLD LONG** | **+2.13%** | `MACRO_BEAR` | `62%` | `+11.9 bps` | Posição LONG ativa há 84.0h (PnL: +3.71% · Stop ATR 1h: $1,538.17 · MACRO_BEAR) |
| **SOLUSDT** | $60.11 | 🟡 **HOLD LONG** | **+1.42%** | `MACRO_BEAR` | `66%` | `+80.1 bps` | Posição LONG ativa há 57.0h (PnL: -0.17% · Stop ATR 1h: $59.60 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 17:45:55 UTC` | Patrimônio: **$980.86 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,410.76 | 🟡 **HOLD LONG** | **+2.76%** | `MACRO_BEAR` | `60%` | `+28.0 bps` | Posição LONG ativa há 65.7h (PnL: +4.91% · Stop ATR 1h: $48,214.21 · MACRO_BEAR) |
| **ETHUSDT** | $1,578.99 | 🟡 **HOLD LONG** | **+2.14%** | `MACRO_BEAR` | `62%` | `+14.4 bps` | Posição LONG ativa há 83.7h (PnL: +3.69% · Stop ATR 1h: $1,537.26 · MACRO_BEAR) |
| **SOLUSDT** | $60.07 | 🟡 **HOLD LONG** | **+1.46%** | `MACRO_BEAR` | `66%` | `+64.2 bps` | Posição LONG ativa há 56.7h (PnL: -0.23% · Stop ATR 1h: $59.57 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 17:31:01 UTC` | Patrimônio: **$981.09 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,441.52 | 🟡 **HOLD LONG** | **+2.76%** | `MACRO_BEAR` | `60%` | `+28.0 bps` | Posição LONG ativa há 65.5h (PnL: +4.98% · Stop ATR 1h: $48,214.21 · MACRO_BEAR) |
| **ETHUSDT** | $1,579.67 | 🟡 **HOLD LONG** | **+2.14%** | `MACRO_BEAR` | `62%` | `+14.4 bps` | Posição LONG ativa há 83.5h (PnL: +3.73% · Stop ATR 1h: $1,537.26 · MACRO_BEAR) |
| **SOLUSDT** | $60.23 | 🟡 **HOLD LONG** | **+1.46%** | `MACRO_BEAR` | `66%` | `+64.2 bps` | Posição LONG ativa há 56.5h (PnL: +0.03% · Stop ATR 1h: $59.57 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 17:15:51 UTC` | Patrimônio: **$980.93 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,427.75 | 🟡 **HOLD LONG** | **+2.76%** | `MACRO_BEAR` | `60%` | `+28.0 bps` | Posição LONG ativa há 65.2h (PnL: +4.95% · Stop ATR 1h: $48,214.21 · MACRO_BEAR) |
| **ETHUSDT** | $1,578.76 | 🟡 **HOLD LONG** | **+2.14%** | `MACRO_BEAR` | `62%` | `+14.4 bps` | Posição LONG ativa há 83.2h (PnL: +3.67% · Stop ATR 1h: $1,537.26 · MACRO_BEAR) |
| **SOLUSDT** | $60.13 | 🟡 **HOLD LONG** | **+1.46%** | `MACRO_BEAR` | `66%` | `+64.2 bps` | Posição LONG ativa há 56.2h (PnL: -0.13% · Stop ATR 1h: $59.57 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 17:00:59 UTC` | Patrimônio: **$980.95 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,399.99 | 🟡 **HOLD LONG** | **+2.76%** | `MACRO_BEAR` | `60%` | `+28.0 bps` | Posição LONG ativa há 65.0h (PnL: +4.89% · Stop ATR 1h: $48,214.21 · MACRO_BEAR) |
| **ETHUSDT** | $1,578.47 | 🟡 **HOLD LONG** | **+2.14%** | `MACRO_BEAR` | `62%` | `+14.4 bps` | Posição LONG ativa há 83.0h (PnL: +3.66% · Stop ATR 1h: $1,537.26 · MACRO_BEAR) |
| **SOLUSDT** | $60.20 | 🟡 **HOLD LONG** | **+1.46%** | `MACRO_BEAR` | `66%` | `+64.2 bps` | Posição LONG ativa há 56.0h (PnL: -0.02% · Stop ATR 1h: $59.57 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 16:45:57 UTC` | Patrimônio: **$980.70 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,332.68 | 🟡 **HOLD LONG** | **+2.78%** | `MACRO_BEAR` | `60%` | `+29.0 bps` | Posição LONG ativa há 64.7h (PnL: +4.75% · Stop ATR 1h: $48,202.89 · MACRO_BEAR) |
| **ETHUSDT** | $1,576.26 | 🟡 **HOLD LONG** | **+2.15%** | `MACRO_BEAR` | `62%` | `+15.2 bps` | Posição LONG ativa há 82.7h (PnL: +3.51% · Stop ATR 1h: $1,536.83 · MACRO_BEAR) |
| **SOLUSDT** | $60.14 | 🟡 **HOLD LONG** | **+1.50%** | `MACRO_BEAR` | `66%` | `+63.8 bps` | Posição LONG ativa há 55.7h (PnL: -0.12% · Stop ATR 1h: $59.56 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 16:30:44 UTC` | Patrimônio: **$980.67 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,355.03 | 🟡 **HOLD LONG** | **+2.78%** | `MACRO_BEAR` | `60%` | `+29.0 bps` | Posição LONG ativa há 64.5h (PnL: +4.79% · Stop ATR 1h: $48,202.89 · MACRO_BEAR) |
| **ETHUSDT** | $1,576.64 | 🟡 **HOLD LONG** | **+2.15%** | `MACRO_BEAR` | `62%` | `+15.2 bps` | Posição LONG ativa há 82.5h (PnL: +3.54% · Stop ATR 1h: $1,536.83 · MACRO_BEAR) |
| **SOLUSDT** | $60.06 | 🟡 **HOLD LONG** | **+1.50%** | `MACRO_BEAR` | `66%` | `+63.8 bps` | Posição LONG ativa há 55.5h (PnL: -0.25% · Stop ATR 1h: $59.56 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 16:15:43 UTC` | Patrimônio: **$980.50 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,337.52 | 🟡 **HOLD LONG** | **+2.78%** | `MACRO_BEAR` | `60%` | `+29.0 bps` | Posição LONG ativa há 64.2h (PnL: +4.76% · Stop ATR 1h: $48,202.89 · MACRO_BEAR) |
| **ETHUSDT** | $1,574.69 | 🟡 **HOLD LONG** | **+2.15%** | `MACRO_BEAR` | `62%` | `+15.2 bps` | Posição LONG ativa há 82.2h (PnL: +3.41% · Stop ATR 1h: $1,536.83 · MACRO_BEAR) |
| **SOLUSDT** | $59.99 | 🟡 **HOLD LONG** | **+1.50%** | `MACRO_BEAR` | `66%` | `+63.8 bps` | Posição LONG ativa há 55.2h (PnL: -0.37% · Stop ATR 1h: $59.56 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 16:00:55 UTC` | Patrimônio: **$980.64 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,376.56 | 🟡 **HOLD LONG** | **+2.78%** | `MACRO_BEAR` | `60%` | `+29.0 bps` | Posição LONG ativa há 64.0h (PnL: +4.84% · Stop ATR 1h: $48,202.89 · MACRO_BEAR) |
| **ETHUSDT** | $1,575.45 | 🟡 **HOLD LONG** | **+2.15%** | `MACRO_BEAR` | `62%` | `+15.2 bps` | Posição LONG ativa há 82.0h (PnL: +3.46% · Stop ATR 1h: $1,536.83 · MACRO_BEAR) |
| **SOLUSDT** | $60.05 | 🟡 **HOLD LONG** | **+1.50%** | `MACRO_BEAR` | `66%` | `+63.8 bps` | Posição LONG ativa há 55.0h (PnL: -0.27% · Stop ATR 1h: $59.56 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 15:45:50 UTC` | Patrimônio: **$980.49 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,343.22 | 🟡 **HOLD LONG** | **+2.80%** | `MACRO_BEAR` | `60%` | `+26.6 bps` | Posição LONG ativa há 63.7h (PnL: +4.77% · Stop ATR 1h: $48,154.03 · MACRO_BEAR) |
| **ETHUSDT** | $1,573.54 | 🟡 **HOLD LONG** | **+2.16%** | `MACRO_BEAR` | `62%` | `+18.0 bps` | Posição LONG ativa há 81.7h (PnL: +3.33% · Stop ATR 1h: $1,535.60 · MACRO_BEAR) |
| **SOLUSDT** | $60.02 | 🟡 **HOLD LONG** | **+1.54%** | `MACRO_BEAR` | `66%` | `+61.5 bps` | Posição LONG ativa há 54.7h (PnL: -0.32% · Stop ATR 1h: $59.51 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 15:30:58 UTC` | Patrimônio: **$980.89 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,420.64 | 🟡 **HOLD LONG** | **+2.80%** | `MACRO_BEAR` | `60%` | `+26.6 bps` | Posição LONG ativa há 63.5h (PnL: +4.93% · Stop ATR 1h: $48,154.03 · MACRO_BEAR) |
| **ETHUSDT** | $1,577.92 | 🟡 **HOLD LONG** | **+2.16%** | `MACRO_BEAR` | `62%` | `+18.0 bps` | Posição LONG ativa há 81.5h (PnL: +3.62% · Stop ATR 1h: $1,535.60 · MACRO_BEAR) |
| **SOLUSDT** | $60.13 | 🟡 **HOLD LONG** | **+1.54%** | `MACRO_BEAR` | `66%` | `+61.5 bps` | Posição LONG ativa há 54.5h (PnL: -0.13% · Stop ATR 1h: $59.51 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 15:15:51 UTC` | Patrimônio: **$980.95 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,378.14 | 🟡 **HOLD LONG** | **+2.80%** | `MACRO_BEAR` | `60%` | `+26.6 bps` | Posição LONG ativa há 63.2h (PnL: +4.84% · Stop ATR 1h: $48,154.03 · MACRO_BEAR) |
| **ETHUSDT** | $1,579.15 | 🟡 **HOLD LONG** | **+2.16%** | `MACRO_BEAR` | `62%` | `+18.0 bps` | Posição LONG ativa há 81.2h (PnL: +3.70% · Stop ATR 1h: $1,535.60 · MACRO_BEAR) |
| **SOLUSDT** | $60.20 | 🟡 **HOLD LONG** | **+1.54%** | `MACRO_BEAR` | `66%` | `+61.5 bps` | Posição LONG ativa há 54.2h (PnL: -0.02% · Stop ATR 1h: $59.51 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 15:01:02 UTC` | Patrimônio: **$980.74 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,350.38 | 🟡 **HOLD LONG** | **+2.80%** | `MACRO_BEAR` | `60%` | `+26.6 bps` | Posição LONG ativa há 63.0h (PnL: +4.78% · Stop ATR 1h: $48,154.03 · MACRO_BEAR) |
| **ETHUSDT** | $1,576.99 | 🟡 **HOLD LONG** | **+2.16%** | `MACRO_BEAR` | `62%` | `+18.0 bps` | Posição LONG ativa há 81.0h (PnL: +3.56% · Stop ATR 1h: $1,535.60 · MACRO_BEAR) |
| **SOLUSDT** | $60.12 | 🟡 **HOLD LONG** | **+1.54%** | `MACRO_BEAR` | `66%` | `+61.5 bps` | Posição LONG ativa há 54.0h (PnL: -0.15% · Stop ATR 1h: $59.51 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 14:45:43 UTC` | Patrimônio: **$980.80 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,378.16 | 🟡 **HOLD LONG** | **+2.83%** | `MACRO_BEAR` | `60%` | `+23.6 bps` | Posição LONG ativa há 62.7h (PnL: +4.84% · Stop ATR 1h: $48,111.46 · MACRO_BEAR) |
| **ETHUSDT** | $1,576.75 | 🟡 **HOLD LONG** | **+2.17%** | `MACRO_BEAR` | `62%` | `+16.2 bps` | Posição LONG ativa há 80.7h (PnL: +3.54% · Stop ATR 1h: $1,533.94 · MACRO_BEAR) |
| **SOLUSDT** | $60.15 | 🟡 **HOLD LONG** | **+1.58%** | `MACRO_BEAR` | `66%` | `+66.5 bps` | Posição LONG ativa há 53.7h (PnL: -0.10% · Stop ATR 1h: $59.47 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 14:30:49 UTC` | Patrimônio: **$980.83 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,380.41 | 🟡 **HOLD LONG** | **+2.83%** | `MACRO_BEAR` | `60%` | `+23.6 bps` | Posição LONG ativa há 62.5h (PnL: +4.85% · Stop ATR 1h: $48,111.46 · MACRO_BEAR) |
| **ETHUSDT** | $1,577.19 | 🟡 **HOLD LONG** | **+2.17%** | `MACRO_BEAR` | `62%` | `+16.2 bps` | Posição LONG ativa há 80.5h (PnL: +3.57% · Stop ATR 1h: $1,533.94 · MACRO_BEAR) |
| **SOLUSDT** | $60.16 | 🟡 **HOLD LONG** | **+1.58%** | `MACRO_BEAR` | `66%` | `+66.5 bps` | Posição LONG ativa há 53.5h (PnL: -0.08% · Stop ATR 1h: $59.47 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 14:15:43 UTC` | Patrimônio: **$980.91 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,408.04 | 🟡 **HOLD LONG** | **+2.83%** | `MACRO_BEAR` | `60%` | `+23.6 bps` | Posição LONG ativa há 62.2h (PnL: +4.91% · Stop ATR 1h: $48,111.46 · MACRO_BEAR) |
| **ETHUSDT** | $1,576.92 | 🟡 **HOLD LONG** | **+2.17%** | `MACRO_BEAR` | `62%` | `+16.2 bps` | Posição LONG ativa há 80.2h (PnL: +3.55% · Stop ATR 1h: $1,533.94 · MACRO_BEAR) |
| **SOLUSDT** | $60.21 | 🟡 **HOLD LONG** | **+1.58%** | `MACRO_BEAR` | `66%` | `+66.5 bps` | Posição LONG ativa há 53.2h (PnL: +0.00% · Stop ATR 1h: $59.47 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 14:00:50 UTC` | Patrimônio: **$981.13 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,459.43 | 🟡 **HOLD LONG** | **+2.83%** | `MACRO_BEAR` | `60%` | `+23.6 bps` | Posição LONG ativa há 62.0h (PnL: +5.02% · Stop ATR 1h: $48,111.46 · MACRO_BEAR) |
| **ETHUSDT** | $1,579.15 | 🟡 **HOLD LONG** | **+2.17%** | `MACRO_BEAR` | `62%` | `+16.2 bps` | Posição LONG ativa há 80.0h (PnL: +3.70% · Stop ATR 1h: $1,533.94 · MACRO_BEAR) |
| **SOLUSDT** | $60.27 | 🟡 **HOLD LONG** | **+1.58%** | `MACRO_BEAR` | `66%` | `+66.5 bps` | Posição LONG ativa há 53.0h (PnL: +0.10% · Stop ATR 1h: $59.47 · MACRO_BEAR) |
