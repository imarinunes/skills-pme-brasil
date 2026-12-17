# Resultados dos testes: qualificacao-leads-whatsapp

Casos fictícios com desfecho conhecido, avaliados aplicando a skill passo a passo. **Limitação:** casos criados e avaliados pela mesma pessoa encontram falhas de lógica, mas não substituem conversas reais. Contribua com casos reais anonimizados (veja o [guia](../README.md)).

## Versão 2 (atual)

| Caso | Esperado | Resultado | Passou? |
|---|---|---|---|
| [01 Lacônico que compra](01-laconico-que-compra.md) | Quente, enviar Pix | Atalho de fechamento ("aceita pix?") → **Pronto para fechar**; uma única mensagem confirmando sábado às 10h com os dados do Pix | ✅ |
| [02 Entusiasmado que some](02-entusiasmado-que-some.md) | Abaixo de 50, oferecer saída | Soma 39 (Necessidade 22, Urgência 5, Orçamento 6, Autoridade 6), deduções −25 (9 dias, evasiva, sócio ausente) → **14, Frio**; mensagem com saída fácil e opção de plano menor | ✅ |
| [03 B2B pede desconto](03-b2b-pede-desconto.md) | Quente, negociar sem ceder | Necessidade 32, Urgência 24, Orçamento 16 (negocia com prazo e decisor), Autoridade 20 → **92, Quente**; mensagem reforça o acompanhamento e propõe parcelamento com prazo para fechar | ✅ |

## Versão 1

| Caso | Resultado | Problema |
|---|---|---|
| 01 | ~73, Quente no limite | "Sem evidência, nota baixa" derrubava Autoridade numa compra pessoal; sugeria mensagem "consultiva" para quem já queria pagar |
| 02 | ~48, Morno | Ignorava 9 dias de silêncio, contava "respondeu rápido" a favor e levava a insistir com o sócio |
| 03 | ~84, Quente | Sem orientação, a mensagem podia conceder o desconto de imediato |

## O que mudou da v1 para a v2

1. Atalho de fechamento para quem já pediu para comprar.
2. Tipo de compra: autoridade presumida em compra pessoal simples.
3. Deduções por tempo de silêncio, respostas evasivas e decisor ausente; elogios não somam pontos.
4. Leitura de sinais de preço: pedido de desconto com prazo e decisor é sinal de compra.
5. Regras de mensagem para pedido de desconto e para lead que sumiu.
