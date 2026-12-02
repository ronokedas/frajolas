# Frajola Quant Desk — Product Scope & Technical Specification

**Versão:** 0.2 — escopo restrito às três abas autorizadas
**Data:** 02/12/2026
**Repositório:** https://github.com/ronokedas/frajolas
**Checkout local:** C:\frajola-quant-desk
**Status:** planejamento revisado; implementação ainda não iniciada

## 1. Objetivo

Construir uma aplicação web moderna, mobile-first e local para substituir o preenchimento manual de somente três abas da planilha:
1. Paridade e Variação PTAX.
2. Extremo.
3. Vtc.

O vídeo video_comprimido.mp4 define a sequência operacional e o uso dos níveis. A planilha C:\temp\planilha_frajola.xlsx define as expressões matemáticas e exemplos de referência.

Nenhuma função de DI ponderado, superfície Delta, painel macroeconômico amplo, WIN, DOL ou outras abas será implementada nesta versão.

## 2. Escopo funcional

### 2.1 Paridade e Variação PTAX

Inputs identificados na planilha:
- Fechamento do dia anterior do dólar (F3).
- Variação do DXY em percentual (F4).
- Taxa DI anual (F5).
- Dólar comercial (F6).
- Dias até o vencimento DI (F7).
- Dias úteis do ano (F9, exemplo 253).
- Stress da paridade (F10).
- PTAX à vista das janelas 10h, 11h, 12h e 13h (I3, I5, I7 e I9).

Fórmulas originais principais:
- C3 Abertura Paridade: =F3*(1+(F4/100)).
- C4 Taxa Over: =(((F5+1)^(1/F9))-1)*F7.
- C5 Preço Justo: =F6*(1+(F8/100)).
- C6 Máxima de paridade: =C3*(1+(F8/100))+F10.
- C7 Mínima de paridade: =C3*(1+(F8/100))-F10.
- F8 Taxa Over aplicada: =C4.
- K3/K4: máxima/mínima derivadas da PTAX 10h, usando I3, taxa over e stress.
- K5/K6: máxima/mínima derivadas da PTAX 11h, usando I5.
- K7/K8: máxima/mínima derivadas da PTAX 12h, usando I7.
- K9/K10: máxima/mínima derivadas da PTAX 13h, usando I9.
- I11 média dos registros de PTAX: =AVERAGE(I3:I10).

Fórmulas completas por célula estão em EXCEL_LOGIC_MAP.md. A fórmula K9 contém constante fixa +24, ao contrário de K3/K5/K7, que utilizam F10. Esse comportamento será preservado no modo compatibilidade e sinalizado como regra legada; não será generalizado ou corrigido sem decisão adicional.

### 2.2 Extremo

Inputs: máxima do dia anterior (B2) e mínima do dia anterior (C2).

Cálculos:
- Extremo 1: máxima = B2 − 7; mínima = C2 + 7.
- Extremo 2: máxima = B2 + 11; mínima = C2 − 11.
- Extremo 3: máxima = B2 + 14,5; mínima = C2 − 14,5.

Os seis resultados mantêm precisão interna e são formatados conforme tick válido do instrumento para exibição e cópia.

### 2.3 VTC

Inputs:
- PTAX 1 à vista (E5).
- Fechamento FRP0 em candle de 5 minutos (E6), último candle completamente encerrado antes das 10h15.
- Stress (E9).
- Delta baixa volatilidade (E12; exemplo 0,45%).
- Delta alta volatilidade (E13; exemplo 0,50%).

Fórmulas:
- Trava VTC (E8): =E6+E5.
- Trava com stress (E10): =E8+E9.
- Resistência baixa (E16): =(E8*E12)+E8.
- Resistência alta (E17): =(E10*E13)+E10.
- Suporte baixa corrigido (E20): =E8-(E8*E12).
- Suporte alta corrigido (E21): =E10-(E10*E13).

As fórmulas originais E20/E21, que geravam números negativos, são preservadas no mapa e nos testes de compatibilidade. O motor de produção adota a correção aprovada pelo usuário, mantendo preços positivos.

Validação FRP0:
- Timeframe de 5 minutos.
- Somente candle fechado.
- Timestamp de fechamento estritamente anterior ao corte de 10:15 no fuso America/Sao_Paulo.
- Se não houver candle válido de origem autorizada, exigir entrada manual/importação; nunca estimar.

## 3. Operação assistida e atualização

- Preparação principal às 08h30 (America/Sao_Paulo).
- Atualização pré-mercado às 08h55.
- PTAX: consultar o serviço oficial do Banco Central para os boletins disponíveis; guardar tipo, hora, compra, venda e data.
- DXY, dólar comercial, máxima/mínima anterior e FRP0: integrar somente provedores com permissão de automação; caso contrário, edição manual.
- Cada valor exibe fonte, horário observado, horário recebido e estado (atual, atrasado, manual, indisponível).
- Edição manual recalcula imediatamente todos os outputs dependentes e registra valor anterior, novo valor, horário e motivo.
- Nenhum dado antigo pode parecer cotação atual.
- Superfície Delta e coleta DI1 não fazem parte do produto.

## 4. Interpretação dos gatilhos

Camada separada do motor matemático, usando somente preço WDO e níveis das três abas:
- aproximação de nível;
- toque da região;
- rejeição candidata;
- rompimento candidato;
- quebra de estrutura confirmada;
- fechamento de confirmação;
- invalidação do cenário.

Os parâmetros que o vídeo não quantifica (tolerância de toque, lookback de pivô, buffer, regra wick/body, stop e parcial) serão configuráveis e identificados como hipóteses. Só candles fechados podem confirmar eventos; nenhum repaint ou uso de dados futuros. Não enviar ordens.

## 5. UX e telas

Navegação: Visão Geral, Paridade/PTAX, Extremo, VTC, Gatilhos e Configurações.

A Visão Geral apresenta preço WDO, qualidade das fontes, preço justo e níveis mais próximos das três abas. As telas dos módulos oferecem edição inline e botão Copiar Marcações. Gatilhos apresenta evidência e timeframe de confirmação. Não haverá dashboard DI, superfície Delta ou termômetro macro amplo.

## 6. Arquitetura

- Frontend: Next.js, React, TypeScript, Tailwind CSS e shadcn/ui.
- Backend: Python, FastAPI e Pydantic.
- Cálculos: funções puras, Decimal, versão das fórmulas e testes determinísticos.
- Persistência: SQLite com volume Docker persistente.
- Scheduler: APScheduler, uma única instância, timezone America/Sao_Paulo.
- Docker Compose: frontend e backend separados; extra_hosts host.docker.internal:host-gateway.
- Segredos em .env, não versionados.
- CORS limitado à origem local do frontend.
- Logs estruturados, auditoria e backup do banco.
- Nenhuma instalação global do Windows.

## 7. API proposta

- GET /api/v1/health
- GET /api/v1/dashboard/snapshot
- GET /api/v1/sources/status
- POST /api/v1/market-data/refresh
- POST /api/v1/market-data/manual
- GET /api/v1/ptax?date=YYYY-MM-DD
- POST /api/v1/ptax/refresh
- POST /api/v1/ptax/manual
- GET /api/v1/calculations/latest
- POST /api/v1/calculations/recalculate
- GET /api/v1/levels
- GET /api/v1/parity
- PUT /api/v1/parity/inputs
- GET /api/v1/extremes
- PUT /api/v1/extremes/inputs
- GET /api/v1/vtc
- PUT /api/v1/vtc/inputs
- GET /api/v1/signals
- POST /api/v1/signals/evaluate
- GET /api/v1/settings
- PUT /api/v1/settings
- GET /api/v1/export/marks.txt
- GET /api/v1/export/marks.csv

## 8. Modelo de dados mínimo

- trading_sessions: pregão, instrumento, contrato, vencimento e estado.
- market_inputs: valor, unidade, fonte, timestamp, qualidade e flag manual.
- ptax_fixings: tipo do boletim, hora, compra/venda, campo usado e fonte.
- calculation_runs: versão da fórmula, snapshot dos inputs, outputs e status.
- price_levels: código, módulo, lado, preço, célula de origem e fórmula.
- manual_overrides: valor anterior/novo, motivo, autor e horário.
- signal_events: timeframe, nível, estado, evidência, versão da regra e horário.
- scheduler_runs: job, horário programado, execução e erro.
- app_settings: configurações operacionais.

## 9. Diagrama

~~~mermaid
flowchart TD
  UI[Next.js Mobile First] --> API[FastAPI]
  API --> CALC[Motor Decimal]
  API --> DB[(SQLite persistente)]
  API --> SRC[Adaptadores de dados]
  SRC --> BCB[BCB PTAX OData]
  SRC --> FREE[Provedor permitido para mercado]
  SRC --> MAN[Inline edit e CSV]
  SCHED[APScheduler America/Sao_Paulo] --> SRC
  CALC --> PAR[Paridade e Variação PTAX]
  CALC --> EXT[Extremo]
  CALC --> VTC[VTC corrigida]
  PAR --> LEVELS[Níveis WDO]
  EXT --> LEVELS
  VTC --> LEVELS
  LEVELS --> SIG[Interpretação de gatilhos]
  SIG --> UI
  DB --> API
~~~

## 10. Critérios de aceitação

1. O mapa Excel contém exatamente as 27 fórmulas das três abas selecionadas e os seus valores em cache.
2. Os outputs das 27 fórmulas, em modo compatibilidade, reproduzem os caches do Excel com as mesmas entradas.
3. Os suportes VTC de produção são positivos e correspondem à correção aprovada; a fórmula original continua auditável.
4. Inputs ausentes, desatualizados ou manuais têm estados explícitos.
5. Alterar qualquer input atualiza todos os outputs dependentes.
6. FRP0 nunca utiliza candle em formação nem candle encerrado após o corte.
7. Exportação contém nome, lado e preço de todos os níveis habilitados em formato brasileiro.
8. Em 390×844, nenhuma tela principal tem rolagem horizontal; alvos primários têm ao menos 44×44 px.
9. Testes backend, build frontend, API e Docker passam antes da entrega.
10. Gatilhos usam somente candles fechados e evidenciam o critério cumprido.

## 11. Não objetivos

- DI ponderado/contratos DI1.
- Superfície Delta/volatilidade implícita B3.
- Painel macro global ou score DXY/MXN/EUR.
- Scraping não autorizado do Yahoo, B3, MOSCCA ou outros sites.
- Robô de execução de ordens ou promessa de rentabilidade.
- Módulos para WIN, DOL ou outros ativos.

## 12. Plano de construção

Ver PROGRESS.md: tarefas atômicas, dependências, arquivos, testes e gates.
