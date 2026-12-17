# Casos de teste

Cada skill tem uma pasta com **casos de desfecho conhecido**: uma situação real (anonimizada) ou realista, o que de fato aconteceu e o que a skill deveria responder. Eles servem para medir se uma mudança na skill melhora ou piora o resultado.

## Como testar uma skill

1. Instale a skill no Claude (veja o [README](../README.md#como-usar)).
2. Para cada caso, cole o **contexto do negócio** e a **conversa** no Claude e peça a tarefa (ex.: "qualifique este lead").
3. Compare a resposta com o **resultado esperado** do caso.
4. Registre o resultado no `RESULTADOS.md` da pasta.

## Como contribuir com um caso

Casos reais valem mais que casos inventados. Crie um arquivo `NN-descricao-curta.md` na pasta da skill com:

- **Armadilha:** o que torna o caso difícil.
- **Contexto do negócio:** o que vende, ticket, cliente ideal.
- **Conversa:** com data e hora, **anonimizada** (sem nomes reais, telefones, e-mails, endereços ou documentos).
- **Desfecho real:** o que aconteceu de fato.
- **Resultado esperado:** classificação e o que a resposta deve ou não deve fazer.
