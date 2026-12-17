# Resultados dos testes: follow-up-comercial-lgpd

Casos fictícios, avaliados aplicando a skill passo a passo. **Limitação:** não substituem casos reais. Contribua com casos reais anonimizados (veja o [guia](../README.md)).

## Versão 2 (atual)

| Caso | Esperado | Resultado | Passou? |
|---|---|---|---|
| [01 Contato de feira](01-contato-de-feira.md) | Primeiro contato de permissão, individual | Origem classificada como **relação fraca**: um único contato por e-mail ou LinkedIn citando a feira e pedindo permissão; cadência só para quem responder | ✅ |
| [02 Evento em 10 dias](02-orcamento-com-data-de-evento.md) | Cadência comprimida antes do prazo | Cadência **com data-limite**: última data útil no dia 25 (3 dias de preparo); toques nos dias 19, 21 e 23 (encerramento); para se ela responder | ✅ |
| [03 Reativar cliente inativo](03-reativar-cliente-inativo.md) | Contato legítimo, valor real, envio individual | **Relação ativa**, serviço relacionado permitido com saída fácil; cadência de **reativação** em 3 toques, o primeiro com o lembrete da limpeza semestral; envio individual ou por lista de transmissão | ✅ |

## Versão 1

| Caso | Problema |
|---|---|
| 01 | Só distinguia "lead que chamou" de "lista comprada"; o contato de feira recebia a cadência completa de 4 toques por WhatsApp |
| 02 | Aplicava D+1 a D+14; os dois últimos toques chegariam depois da festa |
| 03 | "D+1 após o último contato" não serve para quem comprou há 8 meses; regra de finalidade ambígua; não diferenciava o app do WhatsApp Business da API |
| Todos | Não havia regra para parar a cadência quando o lead responde |

## O que mudou da v1 para a v2

1. Classificação da origem em três níveis, com o primeiro contato de permissão para relação fraca.
2. Três estruturas de cadência: padrão, com data-limite e reativação.
3. Regras de parada: resposta do lead, pedido para sair, data-limite.
4. Regra de finalidade esclarecida para ofertas relacionadas a clientes.
5. Orientações separadas para o WhatsApp Business no celular e para a API oficial.
