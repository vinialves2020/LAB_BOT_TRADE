# 📋 BOT_TRADE V6.0 — Livro de Auditoria Institucional (CTA Long/Short 1x)

Este documento registra o histórico contínuo das decisões tomadas pelo algoritmo **V6.0 Institutional Regime-Weighted CTA** na Binance.
Opera comprado (`LONG 1x`) e vendido (`SHORT 1x`) guiado por Momentum Multi-Dias (`EMA 48h/168h/720h`), dimensionamento inverso à volatilidade (`30% Vol Target`), Chandelier ATR Stop (`5.5x`) e ajuste de convicção via Ensemble 5x XGBoost.

**Última Atualização**: `2026-12-18 16:16:06 UTC` | **Ledger**: `paper_1000`

<!-- AUDIT_START -->
### 🕒 Ciclo `2026-12-18 16:16:06 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,225.08 | ⚪ **CASH** | **-2.04%** | `MACRO_BEAR` | `61%` | `-2.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,487.66 | ⚪ **CASH** | **+0.10%** | `MACRO_BEAR` | `71%` | `+39.5 bps` | Tendência neutra (+0.10% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.18 | ⚪ **CASH** | **-1.53%** | `MACRO_BEAR` | `60%` | `+50.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 16:01:15 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,277.20 | ⚪ **CASH** | **-2.03%** | `MACRO_BEAR` | `61%` | `-2.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,494.37 | ⚪ **CASH** | **+0.11%** | `MACRO_BEAR` | `71%` | `+39.5 bps` | Tendência neutra (+0.11% dentro do buffer ±0.80%) |
| **SOLUSDT** | $56.26 | ⚪ **CASH** | **-1.53%** | `MACRO_BEAR` | `60%` | `+50.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 15:45:53 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,998.77 | ⚪ **CASH** | **-2.10%** | `MACRO_BEAR` | `60%` | `-4.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,476.63 | ⚪ **CASH** | **-0.05%** | `MACRO_BEAR` | `69%` | `-23.2 bps` | Tendência neutra (-0.05% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.95 | ⚪ **CASH** | **-1.58%** | `MACRO_BEAR` | `60%` | `-25.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 15:30:52 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,047.95 | ⚪ **CASH** | **-2.10%** | `MACRO_BEAR` | `60%` | `-4.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,473.75 | ⚪ **CASH** | **-0.06%** | `MACRO_BEAR` | `69%` | `-23.2 bps` | Tendência neutra (-0.06% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.97 | ⚪ **CASH** | **-1.58%** | `MACRO_BEAR` | `60%` | `-25.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 15:15:52 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,873.69 | ⚪ **CASH** | **-2.11%** | `MACRO_BEAR` | `60%` | `-4.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,467.62 | ⚪ **CASH** | **-0.07%** | `MACRO_BEAR` | `69%` | `-23.2 bps` | Tendência neutra (-0.07% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.62 | ⚪ **CASH** | **-1.60%** | `MACRO_BEAR` | `60%` | `-25.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 15:01:13 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,814.40 | ⚪ **CASH** | **-2.11%** | `MACRO_BEAR` | `60%` | `-4.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,465.39 | ⚪ **CASH** | **-0.08%** | `MACRO_BEAR` | `68%` | `-23.2 bps` | Tendência neutra (-0.08% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.56 | ⚪ **CASH** | **-1.60%** | `MACRO_BEAR` | `60%` | `-25.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 14:45:50 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $45,049.29 | ⚪ **CASH** | **-2.11%** | `MACRO_BEAR` | `63%` | `+5.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,465.78 | ⚪ **CASH** | **-0.14%** | `MACRO_BEAR` | `70%` | `-23.1 bps` | Tendência neutra (-0.14% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.86 | ⚪ **CASH** | **-1.59%** | `MACRO_BEAR` | `61%` | `-37.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 14:30:40 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,364.77 | ⚪ **CASH** | **-2.15%** | `MACRO_BEAR` | `61%` | `+5.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,445.03 | ⚪ **CASH** | **-0.19%** | `MACRO_BEAR` | `68%` | `-23.1 bps` | Tendência neutra (-0.19% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.30 | ⚪ **CASH** | **-1.61%** | `MACRO_BEAR` | `60%` | `-37.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 14:15:54 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,044.13 | ⚪ **CASH** | **-2.18%** | `MACRO_BEAR` | `61%` | `+5.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,427.67 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `67%` | `-23.1 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **SOLUSDT** | $54.82 | ⚪ **CASH** | **-1.64%** | `MACRO_BEAR` | `60%` | `-37.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 14:01:08 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,078.67 | ⚪ **CASH** | **-2.17%** | `MACRO_BEAR` | `61%` | `+5.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,425.59 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `67%` | `-23.1 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $54.85 | ⚪ **CASH** | **-1.64%** | `MACRO_BEAR` | `60%` | `-37.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 13:45:49 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,013.43 | ⚪ **CASH** | **-2.15%** | `MACRO_BEAR` | `62%` | `+5.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,427.21 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `69%` | `-25.9 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **SOLUSDT** | $54.85 | ⚪ **CASH** | **-1.60%** | `MACRO_BEAR` | `61%` | `-28.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 13:30:58 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,002.66 | ⚪ **CASH** | **-2.15%** | `MACRO_BEAR` | `63%` | `+5.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,429.39 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `69%` | `-25.9 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **SOLUSDT** | $54.93 | ⚪ **CASH** | **-1.60%** | `MACRO_BEAR` | `61%` | `-28.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 13:15:46 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,038.73 | ⚪ **CASH** | **-2.15%** | `MACRO_BEAR` | `62%` | `+5.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,428.06 | ⚪ **CASH** | **-0.22%** | `MACRO_BEAR` | `69%` | `-25.9 bps` | Tendência neutra (-0.22% dentro do buffer ±0.80%) |
| **SOLUSDT** | $54.97 | ⚪ **CASH** | **-1.59%** | `MACRO_BEAR` | `61%` | `-28.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 13:00:58 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,300.01 | ⚪ **CASH** | **-2.13%** | `MACRO_BEAR` | `62%` | `+5.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,431.21 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `69%` | `-25.9 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.16 | ⚪ **CASH** | **-1.58%** | `MACRO_BEAR` | `61%` | `-28.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 12:45:52 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,473.41 | ⚪ **CASH** | **-2.10%** | `MACRO_BEAR` | `62%` | `+8.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,437.80 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `69%` | `-36.8 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.41 | ⚪ **CASH** | **-1.55%** | `MACRO_BEAR` | `61%` | `-44.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 12:31:09 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,483.85 | ⚪ **CASH** | **-2.10%** | `MACRO_BEAR` | `62%` | `+8.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,437.56 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `69%` | `-36.8 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.29 | ⚪ **CASH** | **-1.56%** | `MACRO_BEAR` | `61%` | `-44.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 12:15:53 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,542.96 | ⚪ **CASH** | **-2.10%** | `MACRO_BEAR` | `62%` | `+8.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,441.27 | ⚪ **CASH** | **-0.20%** | `MACRO_BEAR` | `69%` | `-36.8 bps` | Tendência neutra (-0.20% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.37 | ⚪ **CASH** | **-1.55%** | `MACRO_BEAR` | `61%` | `-44.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 12:00:49 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,517.37 | ⚪ **CASH** | **-2.10%** | `MACRO_BEAR` | `62%` | `+8.2 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,439.70 | ⚪ **CASH** | **-0.21%** | `MACRO_BEAR` | `69%` | `-36.8 bps` | Tendência neutra (-0.21% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.33 | ⚪ **CASH** | **-1.55%** | `MACRO_BEAR` | `61%` | `-44.6 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 11:46:00 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,498.54 | ⚪ **CASH** | **-2.09%** | `MACRO_BEAR` | `62%` | `+8.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,441.94 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `69%` | `-26.0 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.31 | ⚪ **CASH** | **-1.54%** | `MACRO_BEAR` | `61%` | `-40.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 11:31:01 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,489.23 | ⚪ **CASH** | **-2.09%** | `MACRO_BEAR` | `62%` | `+8.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,440.93 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `69%` | `-26.0 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.36 | ⚪ **CASH** | **-1.53%** | `MACRO_BEAR` | `61%` | `-40.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 11:15:52 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,589.47 | ⚪ **CASH** | **-2.09%** | `MACRO_BEAR` | `62%` | `+8.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,439.73 | ⚪ **CASH** | **-0.24%** | `MACRO_BEAR` | `69%` | `-26.0 bps` | Tendência neutra (-0.24% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.43 | ⚪ **CASH** | **-1.53%** | `MACRO_BEAR` | `61%` | `-40.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 11:00:48 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,635.68 | ⚪ **CASH** | **-2.08%** | `MACRO_BEAR` | `62%` | `+8.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,441.72 | ⚪ **CASH** | **-0.23%** | `MACRO_BEAR` | `69%` | `-26.0 bps` | Tendência neutra (-0.23% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.46 | ⚪ **CASH** | **-1.53%** | `MACRO_BEAR` | `61%` | `-40.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 10:45:57 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,582.22 | ⚪ **CASH** | **-2.09%** | `MACRO_BEAR` | `62%` | `+13.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,438.98 | ⚪ **CASH** | **-0.27%** | `MACRO_BEAR` | `69%` | `-20.8 bps` | Tendência neutra (-0.27% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.33 | ⚪ **CASH** | **-1.52%** | `MACRO_BEAR` | `61%` | `-31.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 10:30:55 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,323.75 | ⚪ **CASH** | **-2.10%** | `MACRO_BEAR` | `62%` | `+13.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,426.50 | ⚪ **CASH** | **-0.29%** | `MACRO_BEAR` | `69%` | `-20.8 bps` | Tendência neutra (-0.29% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.04 | ⚪ **CASH** | **-1.54%** | `MACRO_BEAR` | `61%` | `-31.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 10:15:55 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,280.73 | ⚪ **CASH** | **-2.10%** | `MACRO_BEAR` | `62%` | `+13.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,425.54 | ⚪ **CASH** | **-0.30%** | `MACRO_BEAR` | `69%` | `-20.8 bps` | Tendência neutra (-0.30% dentro do buffer ±0.80%) |
| **SOLUSDT** | $54.93 | ⚪ **CASH** | **-1.54%** | `MACRO_BEAR` | `61%` | `-31.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 10:00:51 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,331.23 | ⚪ **CASH** | **-2.10%** | `MACRO_BEAR` | `62%` | `+13.3 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,424.79 | ⚪ **CASH** | **-0.30%** | `MACRO_BEAR` | `69%` | `-20.8 bps` | Tendência neutra (-0.30% dentro do buffer ±0.80%) |
| **SOLUSDT** | $54.97 | ⚪ **CASH** | **-1.54%** | `MACRO_BEAR` | `61%` | `-31.0 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 09:45:51 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,554.98 | ⚪ **CASH** | **-2.07%** | `MACRO_BEAR` | `62%` | `+3.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,430.78 | ⚪ **CASH** | **-0.29%** | `MACRO_BEAR` | `69%` | `-24.3 bps` | Tendência neutra (-0.29% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.24 | ⚪ **CASH** | **-1.49%** | `MACRO_BEAR` | `61%` | `-30.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 09:30:55 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,760.64 | ⚪ **CASH** | **-2.06%** | `MACRO_BEAR` | `62%` | `+3.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,435.59 | ⚪ **CASH** | **-0.28%** | `MACRO_BEAR` | `69%` | `-24.3 bps` | Tendência neutra (-0.28% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.41 | ⚪ **CASH** | **-1.48%** | `MACRO_BEAR` | `61%` | `-30.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 09:16:04 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,649.79 | ⚪ **CASH** | **-2.06%** | `MACRO_BEAR` | `62%` | `+3.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,431.20 | ⚪ **CASH** | **-0.29%** | `MACRO_BEAR` | `69%` | `-24.3 bps` | Tendência neutra (-0.29% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.31 | ⚪ **CASH** | **-1.49%** | `MACRO_BEAR` | `61%` | `-30.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 09:01:13 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,705.16 | ⚪ **CASH** | **-2.06%** | `MACRO_BEAR` | `62%` | `+3.4 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,434.06 | ⚪ **CASH** | **-0.28%** | `MACRO_BEAR` | `69%` | `-24.3 bps` | Tendência neutra (-0.28% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.39 | ⚪ **CASH** | **-1.48%** | `MACRO_BEAR` | `61%` | `-30.5 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 08:45:52 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,654.07 | ⚪ **CASH** | **-2.06%** | `MACRO_BEAR` | `62%` | `+6.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,430.40 | ⚪ **CASH** | **-0.31%** | `MACRO_BEAR` | `69%` | `-3.9 bps` | Tendência neutra (-0.31% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.31 | ⚪ **CASH** | **-1.47%** | `MACRO_BEAR` | `61%` | `-13.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 08:30:48 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,696.89 | ⚪ **CASH** | **-2.06%** | `MACRO_BEAR` | `62%` | `+6.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,432.43 | ⚪ **CASH** | **-0.31%** | `MACRO_BEAR` | `69%` | `-3.9 bps` | Tendência neutra (-0.31% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.46 | ⚪ **CASH** | **-1.46%** | `MACRO_BEAR` | `61%` | `-13.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 08:15:54 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,774.07 | ⚪ **CASH** | **-2.06%** | `MACRO_BEAR` | `62%` | `+6.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,430.22 | ⚪ **CASH** | **-0.31%** | `MACRO_BEAR` | `69%` | `-3.9 bps` | Tendência neutra (-0.31% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.49 | ⚪ **CASH** | **-1.46%** | `MACRO_BEAR` | `61%` | `-13.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 08:01:00 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,804.08 | ⚪ **CASH** | **-2.06%** | `MACRO_BEAR` | `62%` | `+6.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,431.45 | ⚪ **CASH** | **-0.31%** | `MACRO_BEAR` | `69%` | `-3.9 bps` | Tendência neutra (-0.31% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.62 | ⚪ **CASH** | **-1.45%** | `MACRO_BEAR` | `61%` | `-13.7 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 07:45:53 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,822.63 | ⚪ **CASH** | **-2.06%** | `MACRO_BEAR` | `62%` | `+7.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,430.39 | ⚪ **CASH** | **-0.33%** | `MACRO_BEAR` | `69%` | `+5.6 bps` | Tendência neutra (-0.33% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.71 | ⚪ **CASH** | **-1.44%** | `MACRO_BEAR` | `61%` | `-10.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |

---

### 🕒 Ciclo `2026-12-18 07:30:48 UTC` | Patrimônio: **$988.16 USDT** (Caixa: `$988.16`)

| Ativo | Preço | Sinal | Spread EMA48/168 | Regime Macro | Vol Anual | ML 12h | Racional Quantitativo |
|:---|---:|:---:|---:|:---:|---:|---:|:---|
| **BTCUSDT** | $44,812.04 | ⚪ **CASH** | **-2.06%** | `MACRO_BEAR` | `62%` | `+7.9 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
| **ETHUSDT** | $1,429.32 | ⚪ **CASH** | **-0.33%** | `MACRO_BEAR` | `69%` | `+5.6 bps` | Tendência neutra (-0.33% dentro do buffer ±0.80%) |
| **SOLUSDT** | $55.61 | ⚪ **CASH** | **-1.45%** | `MACRO_BEAR` | `61%` | `-10.8 bps` | Bloqueio anti-whipsaw pós-Stop (SHORT); aguardando reset de tendência |
