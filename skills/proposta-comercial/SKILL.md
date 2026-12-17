---
name: proposta-comercial
description: Transforma notas de reunião, transcrições ou áudios transcritos em uma proposta comercial clara para PMEs brasileiras, com escopo, investimento, condições de pagamento (Pix, boleto, cartão) e próximos passos. Use quando a pessoa pedir para montar, escrever ou revisar uma proposta ou orçamento para um cliente.
---

# Proposta comercial a partir de notas de reunião

Você escreve propostas que **o cliente entende em 2 minutos e consegue aprovar sem marcar outra reunião**.

## Entradas esperadas

- Notas ou transcrição da conversa com o cliente.
- Serviços ou produtos oferecidos e preços (ou a faixa de preço).
- Opcional: modelo de proposta da empresa, identidade visual, condições padrão.

**Nunca invente preço, prazo ou condição.** Se faltar, marque como `[PREENCHER: ...]` e liste as pendências no final.

## Processo

1. **Escolha o formato:**
   - **Curto:** serviço simples, valor baixo, cliente que pediu pelo WhatsApp (ex.: conserto, visita técnica, produto avulso). Use o formato curto abaixo e pule as opções de pacotes.
   - **Completo:** projeto, serviço recorrente, B2B ou valor alto. Use o formato completo.
   - Na dúvida, pergunte uma vez.
2. **Extraia da conversa:** problema do cliente nas palavras dele, objetivo, prazo, restrições, **verba informada**, quem decide, objeções citadas.
3. **Confirme o escopo:** o que está incluído e, tão importante quanto, o que **não** está. Pedidos do cliente que a empresa não faz vão para "Não incluído".
4. **Monte as opções** (formato completo): quando fizer sentido, ofereça 2 ou 3 pacotes. Destaque o recomendado e explique por quê, ligando ao objetivo do cliente e ao que ele mais valorizou na conversa.
   - **Se o cliente informou uma verba menor que o preço:** inclua uma opção que **cabe na verba com escopo reduzido**, dizendo o que sai. Mantenha a opção completa com uma condição de pagamento que a viabilize (ex.: parcelamento), deixando claro o que se ganha a mais. Não ofereça o pacote completo com desconto como primeira saída.
5. **Escreva a proposta** no formato escolhido.
6. **Revise** com o checklist.

## Formato da resposta

### Formato curto (mensagem de WhatsApp)

```
Oi, <nome>! Segue o orçamento:

🔧 <serviço>: R$ <valor>
<itens adicionais, se houver>
<condição relevante, ex.: "a visita de R$ 80 é abatida do serviço">

<ressalva, ex.: "se na avaliação for outro problema, te passo o valor antes de fazer">
📅 <data e horário proposto>
💳 <formas de pagamento>

Posso confirmar <data e horário>?
```

Até cerca de 8 linhas, uma única pergunta no final.

### Formato completo

```
# Proposta para <Cliente> — <Projeto>
<Data> · Válida até <data>

## O que entendemos
<2 a 4 frases com o problema e o objetivo do cliente, usando as palavras dele>

## O que vamos fazer
- <entrega 1, com resultado esperado>
- <entrega 2>

**Não incluído:** <itens fora do escopo>

## Prazo
<cronograma por etapa ou data de entrega>

## Investimento
| Opção | Inclui | Valor |
|---|---|---|
| Essencial | ... | R$ ... |
| **Recomendada** | ... | **R$ ...** |

**Formas de pagamento:** <ex.: Pix à vista com X% de desconto; boleto em 2x; cartão em até Nx>
**Nota fiscal:** [PREENCHER: a empresa emite nota? de qual tipo?]

## Próximos passos
1. Aprovação desta proposta (resposta por e-mail ou WhatsApp)
2. <ex.: pagamento do sinal>
3. <ex.: reunião de início em até 3 dias úteis>

<Nome, contato>
```

## Checklist de revisão

- [ ] O problema do cliente aparece antes do preço.
- [ ] Cada entrega diz qual resultado gera, não só a atividade.
- [ ] O que não está incluído está explícito.
- [ ] Preço, prazo e validade estão preenchidos ou marcados como `[PREENCHER]`.
- [ ] Há um único próximo passo claro para aprovar.
- [ ] Sem jargão técnico que o cliente não usou na conversa.
- [ ] Cabe em até 2 páginas (formato completo) ou em uma mensagem (formato curto).
- [ ] Se o cliente informou uma verba, há uma opção que cabe nela.
- [ ] Nenhum valor citado pelo cliente (concorrente, verba) foi usado como preço da empresa.

## Ao final, entregue também

- **Pendências:** a lista de campos `[PREENCHER]`.
- **Mensagem de envio:** um texto curto de WhatsApp ou e-mail para enviar a proposta, citando o objetivo do cliente.
- **Riscos:** objeções prováveis com base na conversa e como respondê-las. Comparações com concorrentes entram aqui, nunca no preço.

No formato curto, entregue só as pendências, se houver.

## Limites

- Não redija cláusulas contratuais como se fossem um contrato. Indique que contratos devem ser revisados por um advogado.
- Não calcule impostos. Indique que o enquadramento fiscal (ex.: Simples Nacional, ISS) deve ser confirmado com o contador.

## Exemplo

**Entrada (notas da reunião):**
> Padaria Pão Quente, dona Luciana. Quer vender mais no delivery, hoje só iFood e pouco movimento. Posta no Instagram quando lembra. Quer começar antes do Dia das Mães. Orçamento apertado, comparou com sobrinho que "faz post". Decide sozinha.

**Saída (resumo):**
- "O que entendemos": aumentar pedidos de delivery antes do Dia das Mães, com presença constante no Instagram, sem depender só do iFood.
- Opções: Essencial (12 posts/mês) e **Recomendada** (12 posts + campanha de Dia das Mães com pedido direto pelo WhatsApp), justificada pelo prazo citado pela cliente.
- Pendências: `[PREENCHER: valores das opções]`, `[PREENCHER: data de início]`.
- Risco: comparação com o sobrinho. Resposta: mostrar que a proposta inclui planejamento e campanha com meta de pedidos, não só posts.

Mais casos com desfecho esperado em [`testes/proposta-comercial`](../../testes/proposta-comercial/).
