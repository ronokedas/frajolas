# Frajola Quant Desk

Aplicação web local para cálculos operacionais do dólar futuro WDO com base no vídeo de referência e em três abas da planilha original.

## Escopo fixo
1. Paridade e Variação PTAX.
2. Extremo.
3. Vtc.

A versão não implementará DI ponderado, superfície Delta, painel macro global, WIN ou DOL.

## Documentação
- EXCEL_LOGIC_MAP.md — 27 fórmulas e valores em cache das três abas.
- PROJECT_SPEC.md — escopo, arquitetura, API, dados e critérios de aceitação.
- VIDEO_ANALYSIS.md — regras observadas, timestamps, hipóteses e itens desconhecidos.
- UI_DESIGN_SPEC.md — experiência dark institucional mobile-first.
- PROGRESS.md — fases, dependências e gates do desenvolvimento.
- tools/extract_excel_logic_map.py — mapa reproduzível das três abas.
- tools/extract_excel_reference_fixtures.py — fixture JSON dos inputs e valores em cache do Excel.
- tests/fixtures/excel_reference_values.json — referência histórica para os testes.

## Regenerar mapa e fixtures Excel
No Windows com Python e openpyxl disponíveis:

    python tools/extract_excel_logic_map.py
    python tools/extract_excel_reference_fixtures.py

Os scripts leem C:\temp\planilha_frajola.xlsx com data_only=False e data_only=True e não alteram o original.

## Regras importantes
- O vídeo define a rotina de uso; o Excel é a fonte das expressões matemáticas.
- Os suportes VTC são corrigidos em produção para permanecer positivos; as fórmulas originais ficam registradas para auditoria.
- FRP0 usa o último candle M5 fechado antes das 10h15.
- Dados indisponíveis ou sem permissão de coleta têm fallback manual/CSV.
- Cada input guarda fonte, horário e histórico de edição.
- O sistema não envia ordens nem promete retorno financeiro.

## Repositório
https://github.com/ronokedas/frajolas

## Estado
Planejamento técnico revisado. A implementação de runtime começa após aprovação do plano e resolução da ativação nativa do Taskplane.
