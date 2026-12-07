# nk-skills

Coleção pessoal de [Agent Skills](https://agentskills.io/) no padrão `SKILL.md` para assistentes e agentes de programação com IA (como Antigravity, Claude Code, Codex, Cursor, Copilot, entre outros).

---

## 📦 Estrutura do Repositório

```text
nk-skills/
├── README.md
└── skills/
    └── mtg-expert/
        ├── SKILL.md
        ├── references/
        │   ├── card-eval-and-editions.md
        │   ├── commander-framework.md
        │   ├── formats-and-deckbuilding.md
        │   └── mana-base-and-math.md
        └── scripts/
            └── mana_calculator.py
```

---

## 🚀 Como Instalar

### Via CLI (`skills`)

```bash
npx skills add thiagonaka/nk-skills
```

Ou para instalar apenas a skill `mtg-expert`:

```bash
npx skills add thiagonaka/nk-skills --skill mtg-expert
```

### Instalação Manual

Copie a pasta da skill desejada dentro de `skills/` para o diretório de skills do seu agente ou projeto:

- **Escopo global do usuário:** `~/.agents/skills/mtg-expert`
- **Escopo de projeto:** `<seu-projeto>/.agents/skills/mtg-expert`

---

## 🃏 Skills Disponíveis

### `mtg-expert`

Especialista veterano em **Magic: The Gathering**, abrangendo desde *Limited Edition Alpha (1993)* até as coleções mais recentes. Projetada para montar, analisar, otimizar, avaliar e modificar decks de MTG com rigor estratégico e matemático.

#### Principais capacidades
- **Deckbuilding e Otimização por Formato:** Suporte estruturado para **Commander / EDH** (brackets 1–10, teoria 8x8, cEDH), **Modern**, **Standard**, **Pioneer**, **Legacy**, **Vintage**, **Pauper** e **Limitado (Draft/Selado)**.
- **Engenharia de Base de Mana:** Aplicação das tabelas de **Frank Karsten** para cálculo de terrenos e quantidade mínima de fontes coloridas para ~90% de consistência.
- **Avaliação Crítica de Cartas:** Análise por eficiência de mana, piso vs. teto (*floor vs. ceiling*), redundância e velocidade (*Instant* vs. *Sorcery*), além de histórico de eras e *staples* desde 1993.
- **Sugestões por Orçamento:** Recomendações separadas entre cartas *core*, upgrades de alto impacto e alternativas *budget*.

#### Arquivos da skill
| Arquivo | Descrição |
| :--- | :--- |
| [`skills/mtg-expert/SKILL.md`](skills/mtg-expert/SKILL.md) | Definição da skill, diretrizes de deckbuilding e fluxo de trabalho em 5 fases. |
| [`skills/mtg-expert/references/formats-and-deckbuilding.md`](skills/mtg-expert/references/formats-and-deckbuilding.md) | Regras, ritmo e pilares dos formatos e arquétipos clássicos. |
| [`skills/mtg-expert/references/mana-base-and-math.md`](skills/mtg-expert/references/mana-base-and-math.md) | Fórmulas de Frank Karsten, tabelas de fontes coloridas (60 e 99 cartas) e matemática hipergeométrica. |
| [`skills/mtg-expert/references/card-eval-and-editions.md`](skills/mtg-expert/references/card-eval-and-editions.md) | Linha do tempo de coleções (1993–presente), *Reserved List*, *Power Nine* e avaliação de cartas. |
| [`skills/mtg-expert/references/commander-framework.md`](skills/mtg-expert/references/commander-framework.md) | Template de 99 cartas, método 8x8, pacotes de interação e framework para Commander/EDH. |
| [`skills/mtg-expert/scripts/mana_calculator.py`](skills/mtg-expert/scripts/mana_calculator.py) | Calculadora em Python para terrenos recomendados, probabilidade hipergeométrica e fontes coloridas. |

#### Uso rápido do script `mana_calculator.py`

```bash
# Calcular quantidade recomendada de terrenos (ex.: deck de 60 cartas, CMC médio 2.4, 4 cantrips)
python skills/mtg-expert/scripts/mana_calculator.py lands --cmc 2.4 --deck-size 60 --cantrips 4

# Calcular probabilidade hipergeométrica (ex.: chance de ver >= 1 cópia entre 4 na mão inicial de 7 cartas)
python skills/mtg-expert/scripts/mana_calculator.py prob --deck 60 --copies 4 --draw 7 --target 1

# Consultar fontes coloridas mínimas para 90% de consistência (ex.: custo CC no turno 2 em Commander)
python skills/mtg-expert/scripts/mana_calculator.py sources --cost 2C_T2 --deck-size 99
```
