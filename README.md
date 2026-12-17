# Skills PME Brasil

**Skills de IA prontas para pequenas e médias empresas brasileiras: marketing, vendas e atendimento.**

Cada skill é um pacote de instruções que ensina o Claude a executar um processo de negócio do jeito certo, no contexto brasileiro (WhatsApp, Pix, LGPD, Simples Nacional, comércio local). Você instala uma vez e o Claude passa a seguir o processo sempre que a tarefa aparecer.

> 🇺🇸 [English summary below](#english)

---

## Skills disponíveis

| Skill | O que faz | Área |
|---|---|---|
| [`qualificacao-leads-whatsapp`](skills/qualificacao-leads-whatsapp/SKILL.md) | Analisa conversas de WhatsApp, pontua o lead e sugere a próxima mensagem | Vendas |
| [`follow-up-comercial-lgpd`](skills/follow-up-comercial-lgpd/SKILL.md) | Monta cadências de follow-up que respeitam a LGPD e as regras do WhatsApp Business | Vendas |
| [`proposta-comercial`](skills/proposta-comercial/SKILL.md) | Transforma notas de reunião em uma proposta comercial clara e pronta para enviar | Vendas |

Quer outra skill? [Sugira uma](https://github.com/imarinunes/skills-pme-brasil/issues/new?template=nova-skill.md) ou [contribua](CONTRIBUTING.md).

## Como usar

### Opção 1: Claude Code (todas as skills de uma vez)

```bash
/plugin marketplace add imarinunes/skills-pme-brasil
```

```bash
/plugin install skills-pme-brasil@skills-pme-brasil
```

### Opção 2: Claude.ai ou app do Claude (uma skill por vez)

1. Baixe a pasta da skill (ex.: `skills/proposta-comercial`) e compacte em `.zip`.
2. No Claude, vá em **Configurações → Capacidades → Skills** e envie o arquivo.
3. Peça a tarefa normalmente: "monte uma proposta a partir destas notas…".

### Opção 3: qualquer outro assistente de IA

Abra o `SKILL.md`, copie o conteúdo e cole como instrução de sistema ou no início da conversa.

## Princípios das skills deste repositório

1. **Contexto brasileiro primeiro.** Exemplos, canais, leis e hábitos de compra do Brasil.
2. **Orientadas a resultado.** Toda skill entrega algo utilizável (mensagem, proposta, plano), não teoria.
3. **Testadas em casos reais.** Cada skill traz exemplos de entrada e saída.
4. **Seguras por padrão.** Respeitam a LGPD e as políticas das plataformas, e avisam quando um tema exige um profissional (jurídico, contábil).

## Contribua

Consultores, profissionais de marketing, vendedores e donos de negócio são bem-vindos. **Não é preciso saber programar**: uma skill é um texto bem escrito. Veja o [guia de contribuição](CONTRIBUTING.md).

## Aviso

As skills apoiam decisões, não substituem aconselhamento jurídico, contábil ou fiscal. Revise sempre o que a IA produz antes de enviar a um cliente.

## Licença

[MIT](LICENSE).

---

## English

**Skills PME Brasil** is an open collection of AI skills for Brazilian small and medium businesses (marketing, sales, customer service). Each skill is a folder with a `SKILL.md` file that teaches Claude a business process adapted to Brazil: WhatsApp-first sales, Pix, LGPD (Brazil's data protection law), local commerce.

- Install all skills in Claude Code: `/plugin marketplace add imarinunes/skills-pme-brasil`
- Or upload a single skill folder (zipped) in Claude.ai under Settings → Capabilities → Skills.

Skills are written in Portuguese because their users are Brazilian. Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).
