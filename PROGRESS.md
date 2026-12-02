# PROGRESS — Frajola Quant Desk

**Escopo:** somente Paridade e Variação PTAX, Extremo e Vtc.
**Repo:** https://github.com/ronokedas/frajolas
**Checkout:** C:\frajola-quant-desk
**Status:** plano técnico documentado; implementação ainda não iniciada.

## Gate atual
- [x] Repositório remoto confirmado: público, branch padrão main, permissão administrativa de push.
- [x] Pasta local existente e inventariada.
- [x] Checkout conectado ao origin correto e branch alinhada em main.
- [x] 27 fórmulas confirmadas nas três abas (15 + 6 + 6).
- [x] Extrator limitado às três abas e aos intervalos operacionais.
- [x] Fixture JSON gerada com inputs e valores em cache.
- [x] Correção dos suportes VTC aprovada, preservando fórmulas originais.
- [x] Interpretação de níveis/gatilhos incluída no escopo.
- [x] DI ponderado, superfície Delta e painel macro retirados do escopo.
- [x] Especificação de produto, análise do vídeo e UX ajustadas às três abas.
- [x] Commits e push da documentação: cd03960 e 86d9d91 em main; head remoto 86d9d91 confirmado via GitHub.
- [ ] Taskplane flow nativo ativado no checkout (flow/tp.py não encontrado no Windows; requer resolução do runtime).
- [ ] Aprovação explícita deste plano antes do Build.

## Fase 0 — Especificação e preparação
1. Restringir extrator Excel às três abas autorizadas. **Concluído.**
2. Regenerar EXCEL_LOGIC_MAP.md e confirmar 27 fórmulas. **Concluído.**
3. Gerar fixtures a partir dos inputs/cache das três abas. **Concluído.**
4. Publicar PROJECT_SPEC.md, VIDEO_ANALYSIS.md e UI_DESIGN_SPEC.md restritos ao escopo. **Concluído localmente.**
5. Conectar checkout ao repositório correto e alinhar branch main. **Concluído.**
6. Fazer commits documentais e conferir árvore/remote. **Concluído (cd03960, 86d9d91).**

Critério de saída: diff revisado, documentação no GitHub e escopo inequívoco.

## Fase 1 — Docker e persistência
1. Verificar docker info e portas disponíveis.
2. Criar Compose com backend, frontend e volume SQLite.
3. Configurar host.docker.internal:host-gateway, healthchecks e CORS local.
4. Validar docker compose config, build e inicialização.
5. Documentar início e recuperação.

Critério: serviços healthy, banco persiste após restart e nenhum serviço depende de instalação global no Windows.

## Fase 2 — Motor matemático e validação do Excel
1. Implementar tipos Decimal, arredondamento e unidades.
2. Implementar paridade/over/preço justo/PTAX com referências de célula.
3. Implementar as seis fórmulas Extremo.
4. Implementar fórmulas VTC; modo compatibilidade e suportes corrigidos em produção.
5. Testar equivalência de fórmulas originais e resultados corrigidos.
6. Testar limites, unidades, precisão e dias úteis.

Critério: 27/27 expressões reconciliadas; diferenças justificadas somente para E20/E21 corrigidas; sem arredondamento prematuro.

## Fase 3 — Fontes, edição e scheduler
1. Integrar BCB PTAX OData e mapear tipo/horário/compra/venda.
2. Implementar adaptadores de DXY e dólar comercial apenas com fornecedor que permita automação.
3. Criar campos editáveis para DXY, dólar, máxima/mínima anterior, FRP0, stress, deltas e dias até vencimento.
4. Importar FRP0 por CSV/manual enquanto não houver feed autorizado; validar candle M5 antes de 10h15.
5. Agendar 08h30, 08h55 e janelas PTAX em America/Sao_Paulo.
6. Criar auditoria e indicador de dados atrasados/ausentes.

Critério: falha de fonte não derruba aplicação; override recalcula; nenhum scraping de fonte proibida.

## Fase 4 — Frontend Mobile-First
1. Implementar layout, Bottom Bar e tokens dark.
2. Construir Visão Geral.
3. Construir Paridade/PTAX com edição inline.
4. Construir Extremo e VTC.
5. Construir Gatilhos com estados baseados em candle fechado.
6. Construir exportação copiar/texto/CSV.
7. Construir estados loading/empty/stale/manual/error e acessibilidade.

Critério: telas utilizáveis em 375/390/430 px, sem overflow horizontal.

## Fase 5 — Integração, avaliação e auditoria
1. Testes API de inputs manuais e recálculo.
2. Testes da coleta PTAX em datas válidas e sem boletim.
3. Testes das 27 fórmulas.
4. Teste FRP0 no limite temporal e timezone.
5. Teste de exportação.
6. Teste Playwright mobile 390×844 e desktop; console e overflow.
7. Build Docker, docker compose ps e logs.
8. Criar Pull Request; só então executar GH Review Loop com reviewer configurado.
9. Corrigir findings, repetir testes e solicitar re-review conforme limite do plugin.

Critério: testes obrigatórios passam, sem findings críticos/altos abertos; evidência de logs, API e viewport arquivada.

## Dependências críticas
- BCB PTAX: serviço oficial OData.
- DXY/BRL: provedor gratuito somente após confirmar termos/permissão; fallback manual obrigatório.
- FRP0 M5: feed licenciado/permitido ou importação manual/CSV.
- WDO máxima/mínima: provedor permitido ou edição manual.
- Calendário B3 de feriados/rolagem configurável.

## Política GitHub
- Branch de implementação separada de main.
- Commits pequenos por fase/módulo.
- PR draft durante desenvolvimento; pronto para review após CI.
- GH Review Loop exige PR aberto, reviewer configurado, python3 e gh CLI autenticado.
- Não aprovar PR nem resolver threads sem autorização explícita.
