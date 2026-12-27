# 📋 BOT_TRADE V6.1 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.1 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x` em candle 1h fechado + Hard Stop `-10%` ao vivo), filtro assimétrico contra `LONG` em `MACRO_BEAR` e Ensemble 5x XGBoost com circuit breaker OOS.

**Última Atualização**: `2026-12-27 03:01:04 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-27 03:01:04 UTC` | Patrimônio: **$979.66 USDT** (Caixa: `$843.58`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,149.25 | 🟡 **HOLD LONG** | **+2.53%** | `MACRO_BEAR` | `60%` | `+12.0 bps` | Posição LONG ativa há 75.0h (PnL: +4.36% · Stop ATR 1h: $48,248.38 · MACRO_BEAR) |
| **ETHUSDT** | $1,574.17 | 🟡 **HOLD LONG** | **+2.03%** | `MACRO_BEAR` | `61%` | `+4.0 bps` | Posição LONG ativa há 93.0h (PnL: +3.37% · Stop ATR 1h: $1,539.95 · MACRO_BEAR) |
| **SOLUSDT** | $59.48 | 🚪 **CLOSE** | **+1.10%** | `MACRO_BEAR` | `65%` | `+44.7 bps` | Chandelier ATR(5.5x) LONG acionado [1h fechado] (stop $59.70 · melhor +3.62% · realizou -1.21%) |

---

### 🕒 Ciclo `2026-12-27 02:46:08 UTC` | Patrimônio: **$980.12 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,232.98 | 🟡 **HOLD LONG** | **+2.56%** | `MACRO_BEAR` | `60%` | `+21.0 bps` | Posição LONG ativa há 74.8h (PnL: +4.54% · Stop ATR 1h: $48,256.83 · MACRO_BEAR) |
| **ETHUSDT** | $1,577.98 | 🟡 **HOLD LONG** | **+2.04%** | `MACRO_BEAR` | `62%` | `+6.7 bps` | Posição LONG ativa há 92.8h (PnL: +3.62% · Stop ATR 1h: $1,540.20 · MACRO_BEAR) |
| **SOLUSDT** | $59.62 | 🟡 **HOLD LONG** | **+1.15%** | `MACRO_BEAR` | `66%` | `+78.7 bps` | Posição LONG ativa há 65.8h (PnL: -0.98% · Stop ATR 1h: $59.73 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-27 02:31:02 UTC` | Patrimônio: **$979.81 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,170.24 | 🟡 **HOLD LONG** | **+2.56%** | `MACRO_BEAR` | `60%` | `+21.0 bps` | Posição LONG ativa há 74.5h (PnL: +4.40% · Stop ATR 1h: $48,256.83 · MACRO_BEAR) |
| **ETHUSDT** | $1,575.56 | 🟡 **HOLD LONG** | **+2.04%** | `MACRO_BEAR` | `62%` | `+6.7 bps` | Posição LONG ativa há 92.5h (PnL: +3.46% · Stop ATR 1h: $1,540.20 · MACRO_BEAR) |
| **SOLUSDT** | $59.50 | 🟡 **HOLD LONG** | **+1.15%** | `MACRO_BEAR` | `66%` | `+78.7 bps` | Posição LONG ativa há 65.5h (PnL: -1.18% · Stop ATR 1h: $59.73 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-27 02:15:55 UTC` | Patrimônio: **$980.32 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,268.53 | 🟡 **HOLD LONG** | **+2.56%** | `MACRO_BEAR` | `60%` | `+21.0 bps` | Posição LONG ativa há 74.2h (PnL: +4.61% · Stop ATR 1h: $48,256.83 · MACRO_BEAR) |
| **ETHUSDT** | $1,579.91 | 🟡 **HOLD LONG** | **+2.04%** | `MACRO_BEAR` | `62%` | `+6.7 bps` | Posição LONG ativa há 92.2h (PnL: +3.75% · Stop ATR 1h: $1,540.20 · MACRO_BEAR) |
| **SOLUSDT** | $59.69 | 🟡 **HOLD LONG** | **+1.15%** | `MACRO_BEAR` | `66%` | `+78.7 bps` | Posição LONG ativa há 65.2h (PnL: -0.86% · Stop ATR 1h: $59.73 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-27 02:00:55 UTC` | Patrimônio: **$980.68 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,333.00 | 🟡 **HOLD LONG** | **+2.56%** | `MACRO_BEAR` | `60%` | `+21.0 bps` | Posição LONG ativa há 74.0h (PnL: +4.75% · Stop ATR 1h: $48,256.83 · MACRO_BEAR) |
| **ETHUSDT** | $1,581.89 | 🟡 **HOLD LONG** | **+2.04%** | `MACRO_BEAR` | `62%` | `+6.7 bps` | Posição LONG ativa há 92.0h (PnL: +3.88% · Stop ATR 1h: $1,540.20 · MACRO_BEAR) |
| **SOLUSDT** | $59.88 | 🟡 **HOLD LONG** | **+1.15%** | `MACRO_BEAR` | `66%` | `+78.7 bps` | Posição LONG ativa há 65.0h (PnL: -0.55% · Stop ATR 1h: $59.73 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-27 01:45:58 UTC` | Patrimônio: **$980.44 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,262.13 | 🟡 **HOLD LONG** | **+2.59%** | `MACRO_BEAR` | `60%` | `+25.3 bps` | Posição LONG ativa há 73.7h (PnL: +4.60% · Stop ATR 1h: $48,245.69 · MACRO_BEAR) |
| **ETHUSDT** | $1,580.05 | 🟡 **HOLD LONG** | **+2.05%** | `MACRO_BEAR` | `62%` | `+8.4 bps` | Posição LONG ativa há 91.7h (PnL: +3.76% · Stop ATR 1h: $1,539.73 · MACRO_BEAR) |
| **SOLUSDT** | $59.81 | 🟡 **HOLD LONG** | **+1.19%** | `MACRO_BEAR` | `66%` | `+75.2 bps` | Posição LONG ativa há 64.7h (PnL: -0.66% · Stop ATR 1h: $59.72 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-27 01:31:02 UTC` | Patrimônio: **$980.68 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,332.73 | 🟡 **HOLD LONG** | **+2.59%** | `MACRO_BEAR` | `60%` | `+25.3 bps` | Posição LONG ativa há 73.5h (PnL: +4.75% · Stop ATR 1h: $48,245.69 · MACRO_BEAR) |
| **ETHUSDT** | $1,581.96 | 🟡 **HOLD LONG** | **+2.05%** | `MACRO_BEAR` | `62%` | `+8.4 bps` | Posição LONG ativa há 91.5h (PnL: +3.88% · Stop ATR 1h: $1,539.73 · MACRO_BEAR) |
| **SOLUSDT** | $59.87 | 🟡 **HOLD LONG** | **+1.19%** | `MACRO_BEAR` | `66%` | `+75.2 bps` | Posição LONG ativa há 64.5h (PnL: -0.56% · Stop ATR 1h: $59.72 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-27 01:16:02 UTC` | Patrimônio: **$980.12 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,196.53 | 🟡 **HOLD LONG** | **+2.59%** | `MACRO_BEAR` | `60%` | `+25.3 bps` | Posição LONG ativa há 73.3h (PnL: +4.46% · Stop ATR 1h: $48,245.69 · MACRO_BEAR) |
| **ETHUSDT** | $1,576.86 | 🟡 **HOLD LONG** | **+2.05%** | `MACRO_BEAR` | `62%` | `+8.4 bps` | Posição LONG ativa há 91.3h (PnL: +3.55% · Stop ATR 1h: $1,539.73 · MACRO_BEAR) |
| **SOLUSDT** | $59.72 | 🟡 **HOLD LONG** | **+1.19%** | `MACRO_BEAR` | `66%` | `+75.2 bps` | Posição LONG ativa há 64.2h (PnL: -0.81% · Stop ATR 1h: $59.72 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-27 01:01:03 UTC` | Patrimônio: **$980.16 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,210.93 | 🟡 **HOLD LONG** | **+2.59%** | `MACRO_BEAR` | `60%` | `+25.3 bps` | Posição LONG ativa há 73.0h (PnL: +4.49% · Stop ATR 1h: $48,245.69 · MACRO_BEAR) |
| **ETHUSDT** | $1,576.97 | 🟡 **HOLD LONG** | **+2.05%** | `MACRO_BEAR` | `62%` | `+8.4 bps` | Posição LONG ativa há 91.0h (PnL: +3.56% · Stop ATR 1h: $1,539.73 · MACRO_BEAR) |
| **SOLUSDT** | $59.73 | 🟡 **HOLD LONG** | **+1.19%** | `MACRO_BEAR` | `66%` | `+75.2 bps` | Posição LONG ativa há 64.0h (PnL: -0.80% · Stop ATR 1h: $59.72 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-27 00:45:56 UTC` | Patrimônio: **$980.73 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,364.58 | 🟡 **HOLD LONG** | **+2.62%** | `MACRO_BEAR` | `60%` | `+27.8 bps` | Posição LONG ativa há 72.7h (PnL: +4.82% · Stop ATR 1h: $48,242.46 · MACRO_BEAR) |
| **ETHUSDT** | $1,580.82 | 🟡 **HOLD LONG** | **+2.07%** | `MACRO_BEAR` | `62%` | `+14.1 bps` | Posição LONG ativa há 90.7h (PnL: +3.81% · Stop ATR 1h: $1,539.35 · MACRO_BEAR) |
| **SOLUSDT** | $59.93 | 🟡 **HOLD LONG** | **+1.24%** | `MACRO_BEAR` | `65%` | `+79.2 bps` | Posição LONG ativa há 63.7h (PnL: -0.47% · Stop ATR 1h: $59.72 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-27 00:31:02 UTC` | Patrimônio: **$980.96 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,422.28 | 🟡 **HOLD LONG** | **+2.62%** | `MACRO_BEAR` | `60%` | `+27.8 bps` | Posição LONG ativa há 72.5h (PnL: +4.94% · Stop ATR 1h: $48,242.46 · MACRO_BEAR) |
| **ETHUSDT** | $1,582.01 | 🟡 **HOLD LONG** | **+2.07%** | `MACRO_BEAR` | `62%` | `+14.1 bps` | Posição LONG ativa há 90.5h (PnL: +3.89% · Stop ATR 1h: $1,539.35 · MACRO_BEAR) |
| **SOLUSDT** | $60.03 | 🟡 **HOLD LONG** | **+1.24%** | `MACRO_BEAR` | `65%` | `+79.2 bps` | Posição LONG ativa há 63.5h (PnL: -0.30% · Stop ATR 1h: $59.72 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-27 00:15:43 UTC` | Patrimônio: **$980.88 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,412.49 | 🟡 **HOLD LONG** | **+2.62%** | `MACRO_BEAR` | `60%` | `+27.8 bps` | Posição LONG ativa há 72.2h (PnL: +4.92% · Stop ATR 1h: $48,242.46 · MACRO_BEAR) |
| **ETHUSDT** | $1,580.67 | 🟡 **HOLD LONG** | **+2.07%** | `MACRO_BEAR` | `62%` | `+14.1 bps` | Posição LONG ativa há 90.2h (PnL: +3.80% · Stop ATR 1h: $1,539.35 · MACRO_BEAR) |
| **SOLUSDT** | $60.02 | 🟡 **HOLD LONG** | **+1.24%** | `MACRO_BEAR` | `65%` | `+79.2 bps` | Posição LONG ativa há 63.2h (PnL: -0.32% · Stop ATR 1h: $59.72 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-27 00:01:00 UTC` | Patrimônio: **$980.61 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,326.83 | 🟡 **HOLD LONG** | **+2.62%** | `MACRO_BEAR` | `60%` | `+27.8 bps` | Posição LONG ativa há 72.0h (PnL: +4.73% · Stop ATR 1h: $48,242.46 · MACRO_BEAR) |
| **ETHUSDT** | $1,578.97 | 🟡 **HOLD LONG** | **+2.07%** | `MACRO_BEAR` | `62%` | `+14.1 bps` | Posição LONG ativa há 90.0h (PnL: +3.69% · Stop ATR 1h: $1,539.35 · MACRO_BEAR) |
| **SOLUSDT** | $59.94 | 🟡 **HOLD LONG** | **+1.24%** | `MACRO_BEAR` | `65%` | `+79.2 bps` | Posição LONG ativa há 63.0h (PnL: -0.45% · Stop ATR 1h: $59.72 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 23:45:45 UTC` | Patrimônio: **$980.68 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,315.32 | 🟡 **HOLD LONG** | **+2.64%** | `MACRO_BEAR` | `60%` | `+24.2 bps` | Posição LONG ativa há 71.7h (PnL: +4.71% · Stop ATR 1h: $48,234.88 · MACRO_BEAR) |
| **ETHUSDT** | $1,579.40 | 🟡 **HOLD LONG** | **+2.08%** | `MACRO_BEAR` | `62%` | `+20.2 bps` | Posição LONG ativa há 89.7h (PnL: +3.72% · Stop ATR 1h: $1,538.86 · MACRO_BEAR) |
| **SOLUSDT** | $60.01 | 🟡 **HOLD LONG** | **+1.28%** | `MACRO_BEAR` | `65%` | `+81.2 bps` | Posição LONG ativa há 62.7h (PnL: -0.33% · Stop ATR 1h: $59.69 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 23:31:00 UTC` | Patrimônio: **$980.69 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,317.69 | 🟡 **HOLD LONG** | **+2.64%** | `MACRO_BEAR` | `60%` | `+24.2 bps` | Posição LONG ativa há 71.5h (PnL: +4.72% · Stop ATR 1h: $48,234.88 · MACRO_BEAR) |
| **ETHUSDT** | $1,578.87 | 🟡 **HOLD LONG** | **+2.08%** | `MACRO_BEAR` | `62%` | `+20.2 bps` | Posição LONG ativa há 89.5h (PnL: +3.68% · Stop ATR 1h: $1,538.86 · MACRO_BEAR) |
| **SOLUSDT** | $60.04 | 🟡 **HOLD LONG** | **+1.28%** | `MACRO_BEAR` | `65%` | `+81.2 bps` | Posição LONG ativa há 62.5h (PnL: -0.28% · Stop ATR 1h: $59.69 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 23:16:00 UTC` | Patrimônio: **$980.48 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,298.77 | 🟡 **HOLD LONG** | **+2.64%** | `MACRO_BEAR` | `60%` | `+24.2 bps` | Posição LONG ativa há 71.3h (PnL: +4.68% · Stop ATR 1h: $48,234.88 · MACRO_BEAR) |
| **ETHUSDT** | $1,576.00 | 🟡 **HOLD LONG** | **+2.08%** | `MACRO_BEAR` | `62%` | `+20.2 bps` | Posição LONG ativa há 89.3h (PnL: +3.49% · Stop ATR 1h: $1,538.86 · MACRO_BEAR) |
| **SOLUSDT** | $59.97 | 🟡 **HOLD LONG** | **+1.28%** | `MACRO_BEAR` | `65%` | `+81.2 bps` | Posição LONG ativa há 62.3h (PnL: -0.40% · Stop ATR 1h: $59.69 · MACRO_BEAR) |

---

### 🕒 Ciclo `2026-12-26 23:01:03 UTC` | Patrimônio: **$980.66 USDT** (Caixa: `$785.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $49,315.11 | 🟡 **HOLD LONG** | **+2.64%** | `MACRO_BEAR` | `60%` | `+24.2 bps` | Posição LONG ativa há 71.0h (PnL: +4.71% · Stop ATR 1h: $48,234.88 · MACRO_BEAR) |
| **ETHUSDT** | $1,577.87 | 🟡 **HOLD LONG** | **+2.08%** | `MACRO_BEAR` | `62%` | `+20.2 bps` | Posição LONG ativa há 89.0h (PnL: +3.62% · Stop ATR 1h: $1,538.86 · MACRO_BEAR) |
| **SOLUSDT** | $60.05 | 🟡 **HOLD LONG** | **+1.28%** | `MACRO_BEAR` | `65%` | `+81.2 bps` | Posição LONG ativa há 62.0h (PnL: -0.27% · Stop ATR 1h: $59.69 · MACRO_BEAR) |

---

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
