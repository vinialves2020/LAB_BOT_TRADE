---
name: bot-performance-audit
description: >-
  Performs a quantitative and forensic performance evaluation of the LAB_BOT_TRADE
  paper trading bot over a rolling N-day window (e.g., 7d, 15d, 30d) using
  reports/decisions.jsonl, reports/paper_state.json, and live engine code. Use
  when the user asks to evaluate bot performance, audit recent trades, diagnose
  drawdowns, or inspect live ML/CTA signal quality.
---

# Bot Performance Audit (LAB_BOT_TRADE)

Runbook estruturado para auditoria quantitativa e forense do motor de paper trading.

## Passos Obrigatórios

1. **Coleta e Segmentação por Versão de Motor**
   - Carregar `reports/decisions.jsonl` (ordenado por timestamp UTC) e `reports/paper_state.json`.
   - Separar explicitamente a janela solicitada (ex.: últimos 15 dias), a era completa do `engine_version` atual (ex.: `V6.0-CTA-LS1x`) e motores legados (`V5`), reportando se o `LIVE_DASHBOARD.md` mistura eras.
   - Validar SLA operacional: taxa de cobertura de ciclos (vs cadência esperada de 15 min), gaps > 20 min / > 60 min, execuções quase duplicadas (< 5 min) e linhas fora de ordem.

2. **Benchmark de Mercado e Regime**
   - Calcular retorno Buy & Hold por ativo (`BTCUSDT`, `ETHUSDT`, `SOLUSDT`), Equal-Weight B&H, Equal-Weight Short & Hold, amplitude máxima/mínima, volatilidade horária realizada anualizada e **Kaufman Efficiency Ratio (KER)** para classificar o regime (tendência vs *whipsaw*/lateralização).
   - Comparar com retorno do bot, Max Drawdown, Sharpe/Sortino diários (365d), tempo investido e capital médio alocado.

3. **Autópsia Trade-a-Trade (Fechados + Abertos)**
   - Para cada operação na janela e na era atual, extrair do `decisions.jsonl`:
     - Alinhamento com o regime macro (`ALIGNED` vs `COUNTER-MACRO`);
     - Contexto de entrada (`trend_spread_pct`, `close_to_ema_168`, `close_to_ema_24`, `ann_vol_pct`, `pred_mean_bps`, `flow_bps`, distância inicial do stop);
     - Excursões: **MFE**, **MAE**, **Giveback (`MFE - Gross Realizado`)**, motivo de saída e retorno pós-saída em `+6h/+12h/+24h/+48h`.

4. **Auditoria Forense de Bugs e Integridade do Motor**
   - **Paridade de candle fechado**: medir `|Δtrend_spread|` e direção de variação do `atr_stop_price` agrupados por transição de minuto (`:45→:00`, `:00→:15`, `:15→:30`, `:30→:45`) para detectar dupla contagem de EMA ou dente-de-serra no ATR.
   - **Máquina de estados (`stop_locked`)**: medir `%` do tempo bloqueado por ativo, segmentos contínuos de bloqueio e movimentos direcionais perdidos durante travas.
   - **Avaliação OOS do ML ONNX**: amostrar 1 previsão por hora e cruzar `pred_mean_bps(t)` com retorno real de 12h futuro (`price(t+12h)/price(t) - 1`), reportando Pearson, **Spearman IC**, Hit Rate, viés médio (bps) e retorno médio nos baldes de convicção (`>= +15 bps` / `<= -15 bps`) onde `ml_tilt` atua.
   - **Inspeção de código e infra**: conferir `src/bottrade/v5/paper.py`, `src/bottrade/v4/features.py`, `tests/v5/test_v5_pipeline.py` e `.github/workflows/paper_trade_cron.yml`.

5. **Contrafactuais & Disciplina Anti-Overfitting**
   - Simular intervenções candidatas tanto na janela recente quanto em **toda a era atual do motor**, verificando explicitamente se alguma mudança corta o principal trade vencedor de cauda direita.
   - Separar claramente **correções P0 (bugs objetivos / modelo quebrado)** de **hipóteses P1 (parâmetros estratégicos que exigem backtest multi-ano antes de produção)**.

## Validação de Qualidade da Auditoria
- Todos os números reportados devem ser verificados por script (preferir Python stdlib se o ambiente não tiver `numpy`/`pandas` pré-instalado).
- Citar arquivos e linhas exatas (`file://...#Lx-Ly`) para todo bug ou recomendação de código.
