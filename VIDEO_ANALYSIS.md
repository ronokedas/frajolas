# VIDEO_ANALYSIS — escopo Frajola Quant Desk

O vídeo video_comprimido.mp4 foi analisado visualmente em amostras distribuídas ao longo de aproximadamente 67 minutos, com trechos de áudio transcritos localmente. O vídeo é a referência do fluxo operacional; a planilha define a aritmética.

## Regras que entram no produto

### Paridade e Variação PTAX
- Preparação diária antes do pregão.
- Uso do fechamento anterior do dólar e variação do DXY para a abertura de paridade.
- Uso de taxa DI, dias úteis restantes e dólar comercial para taxa over/preço justo.
- PTAX à vista nas janelas intradiárias para construir máximas e mínimas.
- O autor explica que se exclui o próprio dia do vencimento da contagem de dias úteis; na rolagem, essa contagem deixa de ser aplicável.
- Rotina de referência perto de 08h55.

### Extremo
- Utiliza máxima e mínima do dia anterior.
- Produz três pares de níveis.
- O uso operacional é observar reação, respeito ou perda do nível.

### VTC
- Soma PTAX 1 à vista com FRP0 M5.
- FRP0 deve ser o fechamento do candle de cinco minutos concluído mais próximo antes de 10h15.
- Soma stress para formar a segunda trava.
- Aplica deltas de baixa e alta volatilidade para bandas de resistência e suporte.
- O usuário aprovou corrigir a expressão dos suportes para preços positivos, preservando a original para auditoria.

## Gatilhos

Nos trechos finais o autor mostra níveis em gráficos WDO e descreve reação à região, reversão, quebra de estrutura, fechamento de confirmação e stop do outro lado da região. Distâncias numéricas de toque, pivô, stop e parcial não ficaram completamente definidas; serão parâmetros configuráveis e identificados como hipóteses.

## Observações visuais e temporais

- 06:00: superfície Delta B3; vista no vídeo, mas fora do escopo.
- 07:00: calendário/contexto Investing.com; não será reproduzido como módulo.
- 08:00: gráfico USD/BRL no TradingView; referência visual de dólar comercial.
- 22:00: aba Extremo; exemplo: máxima anterior 5.626,5, mínima 5.535,5; extremos (5.619,5/5.542,5), (5.637,5/5.524,5), (5.641/5.521).
- 26:00: aba VTC; exemplo confirma PTAX 1 + FRP0 + stress e corte FRP0 antes de 10h15.
- 29:00: aba DI; observada, mas fora do escopo.
- 36:00: panorama macro; observado, mas fora do escopo.
- 63:00: gráficos operacionais WDO M5, DOL M1 e WIN M2; só a leitura dos níveis WDO será implementada.

## Fora do escopo
- DI ponderado.
- Superfície Delta e bandas derivadas dessa superfície.
- Painel macro global MOSCCA.
- Módulos para DOL, WIN ou outros ativos.

## Separação de conhecimento

**Confirmado:** instruções observadas e expressões nas três abas selecionadas.
**Hipótese configurável:** tolerância de toque, lookback de pivô, wick/body, buffer de rompimento, stop e parcial.
**Desconhecido:** thresholds exatos não ditos, feed autorizado para FRP0 intradiário e provedor permitido para dólar comercial/DXY.
