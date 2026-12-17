# Como contribuir

Obrigado por querer ajudar! Este repositório é feito por quem vive o dia a dia de PMEs: consultores, vendedores, profissionais de marketing e donos de negócio. **Não é preciso saber programar.**

## Formas de contribuir

| Contribuição | Esforço | Como |
|---|---|---|
| Sugerir uma skill | 5 min | Abra uma [issue de nova skill](https://github.com/imarinunes/skills-pme-brasil/issues/new?template=nova-skill.md) |
| Enviar um caso de teste real | 15 min | Veja [testes/README.md](testes/README.md) |
| Relatar um problema | 5 min | Abra uma issue contando a entrada, o que o Claude fez e o que esperava |
| Melhorar uma skill existente | 30 min | Edite o `SKILL.md` e abra um pull request |
| Criar uma skill nova | 1–3 h | Siga o passo a passo abaixo |

## Criando uma skill nova

1. **Verifique se já não existe** uma skill ou issue parecida.
2. **Copie o modelo:** duplique `templates/skill-modelo/` para `skills/<nome-da-skill>/`.
   - O nome usa letras minúsculas, números e hífens (ex.: `calendario-conteudo-instagram`).
   - O campo `name` no topo do `SKILL.md` deve ser igual ao nome da pasta.
3. **Escreva a skill.** Um bom `SKILL.md`:
   - tem uma `description` que diz **quando** usar a skill;
   - descreve um processo em passos concretos;
   - define o formato exato da resposta;
   - traz pelo menos **um exemplo real** (anonimizado);
   - lista limites e cuidados (LGPD, temas jurídicos, contábeis).
4. **Teste com casos reais.** Use a skill no Claude com pelo menos 3 situações diferentes e ajuste até o resultado ficar bom sem retoques. Guarde os casos em `testes/<nome-da-skill>/` (veja [testes/README.md](testes/README.md)).
5. **Valide localmente (opcional):** `python3 scripts/validar_skills.py`. A mesma checagem roda automaticamente no pull request.
6. **Abra o pull request** preenchendo o modelo, e adicione a skill à tabela do `README.md`.

### Não sabe usar o GitHub?

Edite direto pelo site: abra qualquer arquivo, clique no ícone de lápis, faça a alteração e clique em **Propose changes**. O GitHub cria o pull request para você. Para uma skill nova, use **Add file → Create new file** e digite `skills/nome-da-skill/SKILL.md` como nome.

## Padrões de qualidade

- **Português do Brasil**, claro e direto. Sem jargão desnecessário.
- **Contexto brasileiro:** canais, leis, meios de pagamento e hábitos locais.
- **Nada de práticas abusivas:** disparo em massa sem consentimento, compra de listas, escassez falsa, manipulação.
- **Sem dados reais de clientes.** Anonimize nomes, telefones e valores nos exemplos.
- **Sem promessa de resultado** ("dobre suas vendas").

## Revisão

Toda contribuição é revisada antes de entrar. Buscamos responder em até 7 dias. Quem tiver a contribuição aceita aparece como contribuidor do projeto no GitHub.

## Conduta

Seja respeitoso. Críticas são sobre o conteúdo, nunca sobre a pessoa. Comportamentos ofensivos levam à remoção do projeto.
