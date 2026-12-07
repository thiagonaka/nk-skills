# Manual Especializado de Construção e Otimização de Commander (EDH)

O formato Commander é hoje o mais jogado no Magic mundial. Sua dinâmica multijogador (4 jogadores, 40 pontos de vida, 100 cartas singleton) requer uma arquitetura de deck totalmente diferente de formatos 1v1 de 60 cartas.

---

## 1. O Esqueleto Fundamental de 99 Cartas (Template)

Um deck de Commander equilibrado e consistente costuma seguir a seguinte distribuição de categorias:

| Categoria | Quantidade Ideal | Descrição / Boas Práticas |
| :--- | :---: | :--- |
| **Terrenos** | **35 – 38** | Depende da curva média e quantidade de pedras de mana. |
| **Aceleração (Ramp)** | **10 – 12** | Priorize custos de mana ≤ 2 (*Sol Ring*, *Arcane Signet*, Talismãs, Signets, *Farseek*, dorks). |
| **Compra de Cartas / Card Advantage** | **10 – 12** | Mix de motores contínuos (*Rhystic Study*, *Phyrexian Arena*, *Beast Whisperer*) e compras pontuais (*Rishkar's Expertise*, *Fact or Fiction*). |
| **Remoção Pontual (Spot Removal)** | **8 – 12** | Instantânea, incondicional ou versátil (*Swords to Plowshares*, *Beast Within*, *Anguished Unmaking*, *Chaos Warp*). |
| **Limpadores Globais (Board Wipes)** | **2 – 4** | Priorize opções assimétricas (*Cyclonic Rift*, *Winds of Abandon*) ou com opções modais (*Farewell*, *Toxic Deluge*). |
| **Proteção / Resiliência** | **3 – 6** | Proteger o comandante e peças-chave (*Heroic Intervention*, *Teferi's Protection*, *Fierce Guardianship*, *Lightning Greaves*, *Swiftfoot Boots*). |
| **Sinergia do Comandante & Wincons** | **25 – 32** | As peças dedicadas que executam o tema do deck e finalizam a partida. |

---

## 2. A Teoria 8x8 (Para Criação Rápida de Conceitos)

A **Teoria 8x8** é uma ferramenta de design elegante:
- Reserve **36 Terrenos**.
- Sobram **63 ou 64 cartas** para mágicas.
- Divida as 64 cartas em **8 pacotes temáticos de 8 cartas cada** com alta redundância de efeito.

### Exemplo de Distribuição 8x8 para um Deck de Aristocrats (Preto/Branco):
1. **Pacote 1 (8 cartas)**: *Ramp* (Pedras de mana de custo 2).
2. **Pacote 2 (8 cartas)**: *Card Advantage* (Compras ativadas por morte de criaturas ou compras pontuais).
3. **Pacote 3 (8 cartas)**: *Remoção Pontual* (Exílios e destruições a velocidade instantânea).
4. **Pacote 4 (8 cartas)**: *Geradores de Tokens / Fodder* (Criaturas que voltam do cemitério ou criam corpos múltiplos: *Bloodghast*, *Reassembling Skeleton*, *Ophiomancer*).
5. **Pacote 5 (8 cartas)**: *Sacrifice Outlets Gratuitos* (*Viscera Seer*, *Carrion Feeder*, *Ashnod's Altar*, *Phyrexian Altar*).
6. **Pacote 6 (8 cartas)**: *Drain / Blood Artist Effects* (*Blood Artist*, *Zulaport Cutthroat*, *Cruel Celebrant*, *Bastion of Remembrance*).
7. **Pacote 7 (8 cartas)**: *Reanimação em Massa / Resiliência* (*Living Death*, *Rally the Ancestors*, *Lurrus*, sweepers).
8. **Pacote 8 (8 cartas)**: *Win Conditions / Finalizadores* (*Torment of Hailfire*, *Bolas's Citadel*, *Skullclamp*).

---

## 3. Guia de Upgrades para Precons (Passo a Passo)

A Wizards of the Coast lança dezenas de decks pré-construídos por ano. Eles geralmente têm um plano interessante, mas sofrem de 3 problemas crônicos: base de mana lenta cheia de taplands, falta de foco com "sub-temas dispersos" e curva de mana inflada.

### O Checklist de Otimização em 4 Passos:

#### Passo 1: Eliminar as Taplands sem Valor
- **Cortar**: Terrenos que entram virados sem benefício expressivo (terrenos de ganho de 1 ponto de vida, *Guildgates* sem sinergia de portões, taplands genéricas).
- **Substituir por**: Painlands (*Caves of Koilos*, etc.), Bondlands (*Vault of Champions*), Checklands, Pathways, ou até mesmo terrenos básicos (que entram sempre desvirados e não atrasam seu tempo de jogo).

#### Passo 2: Extirpar os Sub-temas Conflitantes
- Pré-construídos costumam vir com 2 ou 3 comandantes secundários e 8 a 12 cartas que apoiam um plano alternativo.
- **Ação**: Escolha o Comandante definitivo. Identifique as cartas que não conversam 100% com a estratégia principal e substitua-as por mais peças de aceleração, compra de cartas ou sinergia direta.

#### Passo 3: Abaixar a Curva Média de Mana
- Precons costumam ter curva média de 3.6 a 4.1.
- Corte cartas de custo 6 ou mais que não têm impacto imediato ao entrar na mesa ("win-more" ou lentas demais).
- Substitua por mágicas de custo 1, 2 e 3. Mire numa curva média entre **2.8 e 3.2** para um deck casual altamente fluido.

#### Passo 4: Otimizar o Pacote de Interação
- Substitua mágicas de velocidade de feitiço (*sorcery*) de 4-5 manas por remoções instantâneas de 1-2 manas (*Swords to Plowshares*, *Path to Exile*, *Nature's Claim*, *Go for the Throat*, *Infernal Grasp*).

---

## 4. O Guia da "Rule 0" e Avaliação de Power Level

Ao sentar para jogar ou ao avaliar uma lista para um jogador, utilize o seguinte referencial claro:

```text
Power 1-3: Jank / Temático Estrito (Sem preocupação de vitórias eficientes)
Power 4-5: Precon Inalterado / Casual Inicial (Mágicas de custo alto, turnos 9+)
Power 6-7: Casual Otimizado (Base de mana sólida, sinergias fortes, combos lentos sem tutores)
Power 8:   High Power (Base quase perfeita, combos eficientes com tutores, sem restrição social de stax/mld)
Power 9-10: cEDH (Metagame competitivo puro, vitórias turnos 1-3, respostas de custo zero)
```

### Perguntas Fundamentais da Rule 0:
1. O deck possui combos de vitória infinita? Quantas cartas são necessárias e em qual turno costumam acontecer?
2. O deck utiliza tutores incondicionais rápidos (*Demonic Tutor*, *Vampiric Tutor*, *Mystical Tutor*)?
3. O deck roda fast mana positiva (*Mana Crypt*, *Mox Diamond*, *Chrome Mox*)?
4. Qual é a postura em relação a negação de recursos (*Stax* pesado, destruição massiva de terrenos)?
