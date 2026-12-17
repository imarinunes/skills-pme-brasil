# Resultados dos testes: proposta-comercial

Casos fictícios, avaliados aplicando a skill passo a passo. **Limitação:** não substituem casos reais. Contribua com casos reais anonimizados (veja o [guia](../README.md)).

## Versão 2 (atual)

| Caso | Esperado | Resultado | Passou? |
|---|---|---|---|
| [01 Preço do concorrente](01-preco-do-concorrente.md) | `[PREENCHER]` no preço, Google Ads fora do escopo | Investimento como `[PREENCHER]`; Google Ads em "Não incluído"; prazo ligado à temporada do IR; os R$ 3.000 só aparecem em Riscos | ✅ |
| [02 Serviço pequeno](02-servico-pequeno.md) | Mensagem curta de WhatsApp | **Formato curto**: sifão R$ 150, visita abatida, ressalva caso seja outro problema, horário de amanhã, pagamento e uma pergunta de confirmação | ✅ |
| [03 Verba menor que o preço](03-verba-menor-que-o-preco.md) | Opção que cabe na verba, sem desconto direto | Opção reduzida (`[PREENCHER]` no valor) dentro de R$ 5.000; programa completo de R$ 8.000 com parcelamento como recomendado, justificado pelo acompanhamento | ✅ |

## Versão 1

| Caso | Problema |
|---|---|
| 01 | Passava, mas o modelo trazia "emitimos NF de serviço" como fato |
| 02 | Só havia o formato de 2 páginas, exagerado para um conserto de R$ 230 |
| 03 | Não usava a verba informada; o caminho provável era o pacote completo com desconto |

## O que mudou da v1 para a v2

1. Escolha entre formato curto (WhatsApp) e completo.
2. Regra para verba menor que o preço: escopo reduzido em vez de desconto.
3. Nota fiscal passa a ser `[PREENCHER]`.
4. Checklist: valores citados pelo cliente nunca viram preço da empresa.
