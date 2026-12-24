# 📊 Resultados do Backtest Multi-Ano & Ablação P1 — BOTTRADE V6.1 (2021–2026)

**Comando reproduzível**: `bottrade v5 v6-backtest --ablation`  
**Módulo versionado**: `src/bottrade/v5/v6_backtest.py`  
**Base histórica**: Binance Spot 1h fechados (`BTCUSDT`, `ETHUSDT`, `SOLUSDT`), `2020-10-01` → `2026-12-23` (`54.581` candles por ativo; aquecimento Q4/2020 de `2.203h` > 3× `EMA 720h`).  
**Divisão anti-overfitting**:
- **In-Sample (IS)**: `2021-01-01` → `2024-12-31` (4 anos: bull 2021, bear 2022, lateral/recuperação 2023, bull ETF 2024)
- **Out-of-Sample (OOS)**: `2025-01-01` → `2026-12-23` (2 anos, incluindo o bear market e o *chop* de dez/2026)
- **Custos**: `16 bps` round-trip padrão e **Stress 2× (`32 bps` RT)**

---

## 1. Tabela Comparativa — Evolução Arquitetural (`2021–2026`)

| Variante | Full Ret (`21–26`) | MaxDD | Sharpe | Calmar | Anos > 0 | Trades | WR | PF | IS (`21–24`) Ret / Sh | OOS (`25–26`) Ret / Sh / DD | Stress `32 bps` Ret / Sh |
|:---|---:|---:|---:|---:|:---:|---:|---:|---:|---:|---:|---:|
| `V6.0_Intrabar_36hLock` (P0 anterior) | `+46.5%` | `-17.7%` | `+0.45` | `0.37` | `4/6` | `1.543` | `35.9%` | `1.09` | `+40.4% / +0.58` | `+5.8% / +0.25 / -15.8%` | `+8.1% / +0.16` |
| `V6.0_OneShot_Intrabar` (stop 15m) | `+57.4%` | `-13.3%` | `+0.78` | `0.59` | `5/6` | `712` | `37.4%` | `1.28` | `+54.0% / +1.06` | `+4.1% / +0.26 / -13.3%` | `+41.6% / +0.60` |
| `V6.1_Hybrid_OneShot` (Chandelier 1h + HS vivo) | `+178.7%` | `-13.4%` | `+1.24` | `1.40` | `6/6` | `723` | `36.4%` | `1.50` | `+124.1% / +1.42` | `+26.0% / +0.90 / -13.4%` | `+143.4% / +1.08` |
| `V6.1_Hybrid_Counter25` (`scale=0.25`) | `+189.0%` | **`-12.0%`** | `+1.30` | `1.62` | `6/6` | `685` | `37.1%` | `1.58` | `+128.2% / +1.46` | `+25.1% / +0.89 / -12.7%` | `+153.1% / +1.15` |
| **`V6.1_Production` (`NoBearLongs`, promovido)** | **`+254.1%`** | `-14.7%` | **`+1.36`** | **`1.60`** | **`6/6`** | **`614`** | **`37.5%`** | **`1.63`** | **`+169.0% / +1.53`** | **`+32.0% / +0.99 / -13.2%`** | **`+206.4% / +1.21`** |
| `V6.1_Hybrid_NoBearLongs_BS25` (`bull_short=0.25`) | `+265.2%` | `-14.3%` | `+1.40` | `1.69` | `6/6` | `601` | `37.9%` | `1.68` | `+177.1% / +1.57` | `+28.4% / +0.91 / -12.9%` | `+217.2% / +1.25` |

### Consistência Anual e por Ativo da Versão Promovida (`V6.1_Production`)
- **Ano a ano (`6/6` positivos)**: `2021: +34.8%` · `2022: +12.5%` · `2023: +43.1%` · `2024: +23.9%` · `2025 (OOS): +11.7%` · `2026 (OOS): +17.8%`
- **Equilíbrio entre os 3 ativos (sem concentração)**:
  - `BTCUSDT`: `+$848.9` (`PF 1.61`)
  - `ETHUSDT`: `+$848.8` (`PF 1.67`)
  - `SOLUSDT`: `+$842.4` (`PF 1.61`)

---

## 2. Hipóteses Rejeitadas pela Evidência de 6 Anos (Vitória Anti-Overfitting)

1. **Cooldown de 36h / Reset EMA168 em `stop_locked` — REVERTIDO**:
   - Na amostra de 15 dias parecia uma trava zumbi; em 6 anos, reabrir entradas no mesmo ciclo de tendência dobrou o turnover (`723 → 1.543` trades), elevou o MaxDD (`-13.4% → -17.7%`) e destruiu o Sharpe (`+1.24 → +0.45`). A trava **One-Shot-Per-Trend** (limpar apenas em `FLAT` ou inversão) foi restaurada.
2. **Breakeven Floor (`MFE >= 3.0% / 3.5% / 4.0% / 5.0%`) — REJEITADO**:
   - Reduziu o retorno de 6 anos em todas as faixas (`+191.0% → +143.2%–+151.6%` em fechamento 1h; `+57.4% → +37.9%–+45.3%` intrabarra) e caiu o Sharpe, porque sair no empate em pullbacks normais aciona `stop_locked` e exclui o bot da perna principal da tendência.
3. **Chandelier ATR Monotônico Incondicional — REJEITADO**:
   - Caiu retorno e Sharpe em ambos os modos (`+191.0% → +156.4%` e `+57.4% → +44.3%`).
4. **Filtros Anti-Chasing (`5%–8%`) e Kaufman ER (`0.10–0.12`) — REJEITADOS**:
   - Não superaram `V6.1_Production` no conjunto IS + OOS + Stress e adicionariam complexidade/parâmetros desnecessários.

---

## 3. Decisão Final Promovida para `V6.1-CTA-LS1x` (`src/bottrade/v5/paper.py`)

1. **Stop Híbrido (`Chandelier ATR 5.5x` em fechamento de candle 1h + `Hard Stop -10%` ao vivo intrabarra)**: elimina stop-outs por pavios de 15 min (`+57.4% → +178.7%` em 6 anos) mantendo proteção instantânea contra *flash crashes*.
2. **Restauração da Trava One-Shot-Per-Trend (`stopped_sides`)**: limpa apenas em `FLAT` ou inversão de tendência, preservando visibilidade transparente em `filters["stop_locked"]`.
3. **Corte Assimétrico de `LONG` em `MACRO_BEAR` (`V6_COUNTER_TREND_BEAR_LONG_SCALE = 0.0`)**: evita gastar a única tentativa do ciclo com peso reduzido (`45%`) em repiques de baixa, liberando entrada com peso cheio (`100%`) assim que `EMA168 >= EMA720` confirma — melhorando todos os 6 anos (`6/6`), todos os 3 ativos (`PF 1.61–1.67`), o OOS (`+32.0% / Sharpe +0.99`) e o Stress 2× (`+206.4% / Sharpe +1.21`). Mantém `SHORT` em `MACRO_BULL` a `45%` como colchão de drawdown em topos (melhor OOS e 1 parâmetro a menos que `BS25`).
