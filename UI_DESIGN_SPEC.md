# UI_DESIGN_SPEC — Frajola Quant Desk

**Estilo:** Dark Mode Institucional, visual limpo de terminal profissional.
**Mobile-first:** 375–430 px; desktop adaptativo.
**Escopo:** Paridade/PTAX, Extremo, VTC e apoio de gatilhos.

## 1. Hierarquia e navegação

A pergunta principal é: “Quais são os níveis operacionais válidos para o WDO hoje e quais estão mais próximos do preço?”

Navegação: Visão Geral, Paridade/PTAX, Extremo, VTC, Gatilhos e Configurações.

Não incluir cartões DI, superfície Delta ou termômetro macroeconômico.

## 2. Direção visual

- Fundo #0B1220.
- Superfícies #111827 e #172033.
- Bordas #293449.
- Texto #E5E7EB e secundário #94A3B8.
- Ação/foco #38BDF8.
- Suporte #22C55E.
- Resistência #F87171.
- Alerta/fonte atrasada/manual #FBBF24.

Validar contraste na implementação: texto normal >= 4,5:1 e componentes/gráficos >= 3:1. Não depender somente da cor para diferenciar suporte e resistência.

Tipografia: Inter ou stack system sans-serif; valores com números tabulares; escala 12, 14, 16, 20, 24 e 32 px; preço WDO principal de 28–36 px.

## 3. Visão Geral

Ordem mobile:
1. Pregão, contrato WDO, data e estado das fontes.
2. Preço atual WDO, variação, origem e idade da cotação.
3. Card Paridade/PTAX: abertura, taxa over, preço justo, máximas/mínimas e PTAX projetada.
4. Card Extremo: três pares de níveis.
5. Card VTC: trava, trava com stress, resistências e suportes corrigidos.
6. Próximos níveis ordenados por distância ao preço atual.
7. Estado de gatilho e botão Copiar Marcações.

Valores de exemplo são didáticos, nunca cotações atuais.

## 4. Tela Paridade e Variação PTAX

Agrupar inputs:
- Referência anterior: fechamento anterior e variação DXY.
- Juros: DI anual, dias até vencimento e dias úteis do ano.
- Dólar comercial e stress.
- PTAX à vista por boletim (10h, 11h, 12h e 13h).

Inputs editáveis inline, com unidade e timestamp. Fórmula/descrição em painel expansível “Como foi calculado”. Resultados em cards: Abertura Paridade, Taxa Over, Preço Justo, Máxima/Mínima de paridade, Máxima/Mínima por janela PTAX e média PTAX.

K9 com constante +24 recebe indicação “regra legada”, sem correção silenciosa.

## 5. Tela Extremo

Inputs: máxima e mínima do pregão anterior.
Três cards empilhados: Extremo 1, Extremo 2 e Extremo 3, cada um com máxima/mínima. Permitir edição rápida, timestamp e copiar níveis.

## 6. Tela VTC

Inputs: PTAX 1 à vista, FRP0 M5 (fechamento do último candle concluído antes das 10h15), stress, delta baixa e delta alta.

Mostrar origem e horário do FRP0; sinalizar valor manual/atrasado. Resultados: trava VTC, trava + stress, resistência baixa/alta e suporte baixa/alta, sempre positivo pela regra corrigida. Fórmula original em área de auditoria.

## 7. Tela Gatilhos

Cards por nível próximo: distância, estado, timeframe, candle fechado que gerou evidência, regra/versão e invalidação.

Estados: aproximação, toque, rejeição candidata, rompimento candidato, estrutura confirmada, fechamento confirmado e invalidado.

Thresholds não definidos no vídeo são parâmetros configuráveis e hipóteses, nunca regras exatas atribuídas ao autor. Não produzir sinais repaint ou probabilidades sem calibração.

## 8. Fontes e edição

Cada valor mostra provedor, timestamp observado/recebido, idade/atraso e estado: atual, atrasado, manual, indisponível ou erro.

Salvar edição inline preserva valor anterior e motivo, recalcula e mostra selo MANUAL.

## 9. Exportação

Botões “Copiar Marcações” e exportar CSV. Uma linha por nível, com nome, lado e preço formatado em pt-BR. Exportar os níveis habilitados, nunca exemplos fixos.

## 10. Responsividade e acessibilidade

- 375–430 px: uma coluna, Bottom Bar, cards empilhados.
- 768–1023 px: duas colunas se houver espaço útil.
- 1024+ px: sidebar e grid.
- Alvos primários >= 44×44 px.
- Foco visível, labels explícitos e teclado.
- Texto a 200%, movimento reduzido e zero overflow horizontal nas telas operacionais mobile.
