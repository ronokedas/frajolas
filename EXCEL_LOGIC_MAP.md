# EXCEL_LOGIC_MAP — Frajola Quant Desk

- Origem: C:\temp\planilha_frajola.xlsx
- Extração: 2026-12-02T19:25:08-03:00
- Escopo: somente Paridade e Variação PTAX, Extremo e Vtc.
- Método: openpyxl data_only=False (fórmulas) e data_only=True (cache).
- A planilha original foi lida sem alterações.
- A tabela lateral de contratos DI não será implementada.

## Resumo

| Aba | Intervalo mapeado | Fórmulas |
|---|---|---:|
| Paridade e Variação PTAX | A1:L24 | 15 |

## Paridade e Variação PTAX

Intervalo de referência: A1:L24

| Célula | Fórmula original | Valor em cache |
|---|---|---|
| C3 | =F3*(1+(F4/100)) | 5487.8604000000005 |
| K3 | =I3*(1+(F8/100))+F10 | 5498.321848896447 |
| C4 | =(((F5+1)^(1/F9))-1)*F7 | 0.2026871427403225 |
| K4 | =I3*(1+(F8/100))-F10 | 5498.321848896447 |
| C5 | =F6*(1+(F8/100)) | 5559.245082679233 |
| K5 | =I5*(1+(F8/100))+F10 | 5485.596107629319 |
| C6 | =C3*(1+(F8/100))+F10 | 5498.983587442338 |
| K6 | =I5*(1+(F8/100))-F10 | 5485.596107629319 |
| C7 | =C3*(1+(F8/100))-F10 | 5498.983587442338 |
| K7 | =I7*(1+(F8/100))+F10 | 5441.106114537943 |
| F8 | =C4 | 0.2026871427403225 |
| K8 | =I7*(1+(F8/100))-F10 | 5441.106114537943 |
| K9 | =I9*(1+(F8/100))+24 | 5453.282197455099 |
| K10 | =I9*(1+(F8/100))-F10 | 5429.282197455099 |
| I11 | =AVERAGE(I3:I10) | 5452.525000000001 |

### Entradas, rótulos e constantes

| Célula | Valor |
|---|---|
| B2 | Paridade |
| E2 | Inputs |
| H2 | Vol PTAX A vista |
| L2 | tx de juros eua |
| B3 | Abertura Paridade |
| E3 | Fechamento dia Anterior DOLAR |
| F3 | 5478 |
| H3 | PTAX 10H* |
| I3 | 5487.2 |
| J3 | Máx |
| B4 | Taxa Over |
| E4 | Variação Dx |
| F4 | 0.18 |
| J4 | Min |
| B5 | Preço justo |
| D5 | 56 |
| E5 | Taxa DI |
| F5 | 13.653 |
| H5 | PTAX 11H* |
| I5 | 5474.5 |
| J5 | Máx |
| B6 | Máxima  |
| E6 | Dólar Comercial |
| F6 | 5548 |
| J6 | Min |
| B7 | Mínima  |
| E7 | Dias Vencimento DI |
| F7 | 19 |
| H7 | PTAX 12H* |
| I7 | 5430.1 |
| J7 | Máx |
| E8 | Taxa Over |
| J8 | Min |
| E9 | Dia Uteis do Ano |
| F9 | 253 |
| H9 | PTAX 13H* |
| I9 | 5418.3 |
| J9 | Máx |
| J10 | Min |
| A15 | *Preencher celulas em cinza |
| G16 | 0 |
| A17 | Paridade |
| A18 | https://br.investing.com/economic-calendar/ |
| A19 | https://br.advfn.com/investimentos/futuros/di-depositos-interfinanceiros/cotacoes |
| A20 | https://br.tradingview.com/symbols/USDBRL/ |
| A23 | Para calcular a máxima e a mínima da PTAX do dólar, você deve utilizar a *PTAX à vista*. |
| A24 | A PTAX à vista é a taxa de câmbio oficial média do dólar, apurada pelo Banco Central com base nas cotações de compra e venda realizadas no mercado interbancário durante o dia corrente. É essa taxa que reflete o valor real do dólar naquele momento e que serve como referência para operações de câmbio e contratos. Portanto, é com a PTAX à vista que você deve trabalhar ao calcular os valores máximos e mínimos. |

| Extremo | A1:C6 | 6 |

## Extremo

Intervalo de referência: A1:C6

| Célula | Fórmula original | Valor em cache |
|---|---|---|
| B3 | =B2-7 | 5619.5 |
| C3 | =C2+7 | 5542.5 |
| B4 | =B2+11 | 5637.5 |
| C4 | =C2-11 | 5524.5 |
| B5 | =B2+14.5 | 5641 |
| C5 | =C2-14.5 | 5521 |

### Entradas, rótulos e constantes

| Célula | Valor |
|---|---|
| B1 | Max |
| C1 | Min |
| A2 | Max e min dia anterior |
| B2 | 5626.5 |
| C2 | 5535.5 |
| A3 | Extremo1 |
| A4 | Extremo2 |
| A5 | Extremo3 |
| A6 | *Preencher celulas em cinza |

| Vtc | A1:E21 | 6 |

## Vtc

Intervalo de referência: A1:E21

| Célula | Fórmula original | Valor em cache |
|---|---|---|
| E8 | =E6+E5 | 5568.5 |
| E10 | =E8+E9 | 5578.5 |
| E16 | =(E8*E12)+E8 | 5593.55825 |
| E17 | =(E10*E13)+E10 | 5606.3925 |
| E20 | =(E8*E12)-E8 | -5543.44175 |
| E21 | =(E10*E13)-E10 | -5550.6075 |

### Entradas, rótulos e constantes

| Célula | Valor |
|---|---|
| A1 | Calculo de VTC |
| A5 | ptax 1 a vista |
| E5 | 5546 |
| A6 | frp0 5 min  pega o fechamento mais proximo antes das 10:15 |
| E6 | 22.5 |
| A8 | trava vtc |
| A9 | stress |
| E9 | 10 |
| A10 | Trava Vtc + Stress de volatilidade |
| A12 | Delta baixa vol |
| E12 | 0.0045 |
| A13 | delta alta vol |
| E13 | 0.005 |
| A16 | Resist baixa |
| A17 | Resilta alta |
| A20 | Suporte baixa |
| A21 | Suporte alta |

## Resultado da extração

- Fórmulas mapeadas: **27** (15 Paridade/PTAX + 6 Extremo + 6 Vtc).
- Fórmulas com erro em cache: 0
- Valores em cache são referências históricas da última gravação do Excel, não cotações atuais.

## Observações

1. K9 na aba Paridade e Variação PTAX usa constante fixa +24; manter compatibilidade até decisão explícita.
2. E20/E21 da aba Vtc são as fórmulas originais com sinal invertido; o produto usa as fórmulas corrigidas aprovadas e preserva as originais para auditoria.
3. FRP0 exige o último candle M5 completamente fechado antes de 10h15, em America/Sao_Paulo.
4. Este mapa é regenerado por tools/extract_excel_logic_map.py.

### Erros de cache

- Nenhum erro em cache nas fórmulas das três abas.
