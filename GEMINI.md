---
description: Guardrails quantitativos, de paridade candle-fechado, governança de ML e integridade stateful para o repositório LAB_BOT_TRADE.
---

# LAB_BOT_TRADE — Guardrails de Engenharia Quantitativa e Paper Trading

Estas regras foram destiladas de incidentes reais auditados em produção no motor `V6.0-CTA-LS1x` e aplicam-se a toda alteração em `src/bottrade/`, `config/`, `tests/` e `.github/workflows/`.

## 1. Paridade de Candle Fechado (Closed-Candle Invariant)
- **Indicadores apenas em barras fechadas**: Todo cálculo de indicador baseado em klines horários (`EMA`, `ATR`, volatilidade realizada, `CVD`, features de ML) DEVE filtrar `is_closed == True` antes do cálculo — exatamente como `_normalise_market` em `src/bottrade/v4/features.py`.
- **Uso restrito do preço em tempo real**: Em ciclos sub-horários (ex.: cron de 15 min), o preço live da barra em formação pode ser usado **apenas** para marcação a mercado (equity), checagem de acionamento de stop/take-profit e preço de execução simulada — **nunca** anexado à série de cálculo de EMA/ATR (evita dupla contagem de EMA na virada `:45 → :00` e efeito dente-de-serra no ATR quando `TR ≈ 0` no início da hora).
- **Warm-up suficiente**: Ao buscar klines via REST para EMAs longas (ex.: `EMA 720h`), garantir histórico de aquecimento adequado (idealmente ≥ 2× o span) ou documentar o viés residual de inicialização.

## 2. Governança de Modelos ML (`*.onnx`) em Produção
- **Circuit breaker de obsolescência e IC**: Nenhum modelo offline (`artifacts/*/champion/*.onnx`) pode ajustar tamanho de posição (`ml_tilt`) ou filtrar entradas sem validação contínua de performance out-of-sample (rolling IC Spearman e viés direcional nos últimos 30 dias em `reports/decisions.jsonl`).
- **Fail-safe neutro**: Se o modelo estiver obsoleto (sem retreinamento no regime atual) ou apresentar Spearman IC ≤ 0 em janela recente, neutralizar automaticamente o tilt (`ml_tilt = 1.0`) mantendo apenas telemetria passiva até retreinamento walk-forward aprovado.

## 3. Higiene de Máquina de Estados e Gestão de Risco
- **Trava One-Shot-Per-Trend (`stopped_sides`) validada em 6 anos**: Após stop em um ativo, manter o bloqueio naquela direção até neutralização (`FLAT`) ou reversão da tendência (validado em 2021–2026: cooldowns curtos como 36h dobraram trades de 723 para 1.543 e cortaram o Sharpe pela metade). Nunca permitir que `raw_dir is None` oculte um bloqueio persistido na telemetria (`filters["stop_locked"]`).
- **Paridade de stop híbrido sem cortar a cauda direita**: Avaliar o `Chandelier ATR(5.5x)` e `peak`/`trough` estritamente em **fechamento de candle 1h** (evitando stops por pavios intrabarra de 15 min, que custaram >120 p.p. em 6 anos), mantendo apenas o **Hard Stop catastrófico (`-10%`)** monitorado ao vivo intrabarra. Evitar pisos de breakeven (`MFE >= 3%–5%`) e monotonicidade incondicional no `Chandelier ATR` — ambos reduziram o retorno e o Sharpe em 6 anos ao cortar vencedores de cauda direita em pullbacks normais.

## 4. Disciplina Anti-Overfitting & Backtest-First
- **Sem parâmetros hardcoded sem backtest reproduzível**: Toda estratégia promovida para `paper.py` deve possuir script/módulo de backtest versionado no repositório que reproduza suas métricas multi-ano (incluindo custos e slippage).
- **Humildade amostral**: Nunca otimizar ou calibrar hiperparâmetros de estratégia com base em amostras pequenas de paper trading (`n < 30` trades fechados). Correções de bugs objetivos (paridade de dados, travas zumbis, modelos quebrados) podem ser aplicadas com testes unitários; mudanças de regra estratégica exigem validação walk-forward multi-ano antes de produção.
- **Testes obrigatórios de máquina de estados**: Toda mudança no motor de paper trading exige testes automatizados cobrindo `execute_cycle`, filtragem de `is_closed`, transições de `stopped_sides`, cálculo de stop/saída e persistência de `paper_state.json`.

## 5. Integridade de Workflows Stateful e Telemetria
- **Sem cancelamento destrutivo no cron**: Workflows que persistem estado (`reports/paper_state.json`, `reports/decisions.jsonl`) não devem usar `cancel-in-progress: true` nem sobrescrever estado após `git reset --hard` sem merge seguro.
- **Métricas segregadas por versão de motor**: Painéis (`LIVE_DASHBOARD.md`) e relatórios devem separar PnL, Win Rate e Drawdown por `engine_version` (nunca misturar resultados de motores legados como V5 e V6 sem explicitar o corte).
