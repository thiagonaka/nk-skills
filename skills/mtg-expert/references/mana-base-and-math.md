# Engenharia de Base de Mana e Matemática no Magic: The Gathering

A base de mana é o alicerce de qualquer deck bem-sucedido. Um deck com as cartas mais poderosas do formato perderá sistematicamente se não puder conjurá-las no tempo certo.

---

## 1. Regras de Frank Karsten: Fontes Coloridas Necessárias

Para conjurar uma mágica na curva com **~90% de consistência** (considerando uma mão de 7 cartas e os primeiros turnos), Frank Karsten determinou o número exato de fontes de mana daquela cor necessárias no deck:

### Tabela de Fontes Coloridas para Decks de 60 Cartas

| Custo de Mana da Mágica | Turno Alvo | Fontes Necessárias (Deck de 60) | Exemplo de Carta |
| :--- | :---: | :---: | :--- |
| **{C}** (1 mana colorido) | Turno 1 | **14** fontes | *Lightning Bolt*, *Thoughtseize*, *Ponder* |
| **{1}{C}** | Turno 2 | **13** fontes | *Counterspell* (inadequado aqui), *Tarmogoyf* |
| **{C}{C}** | Turno 2 | **20** fontes | *Counterspell*, *Eidolon of the Great Revel* |
| **{2}{C}** | Turno 3 | **12** fontes | *Fable of the Mirror-Breaker* |
| **{1}{C}{C}** | Turno 3 | **19** fontes | *Archmage's Charm*, *Doomsday* |
| **{C}{C}{C}** | Turno 3 | **23** fontes | *Necropotence*, *Phyrexian Obliterator* |
| **{3}{C}** | Turno 4 | **11** fontes | *Supreme Verdict* (fração branca/azul) |
| **{2}{C}{C}** | Turno 4 | **18** fontes | *Cryptic Command*, *Wrath of God* |
| **{1}{C}{C}{C}** | Turno 4 | **22** fontes | *Cryptic Command* ({1}{U}{U}{U}) |
| **{C}{D}** (2 cores no T2) | Turno 2 | **13 de C + 13 de D** | *Expressive Iteration*, *Terminate* |
| **{C}{D}{E}** (3 cores no T3) | Turno 3 | **12 de cada cor** | *Sultai Charm*, *Siege Rhino* |

### Conversão para Decks de 99/100 Cartas (Commander / EDH)
Para Commander, multiplique a quantidade de fontes de 60 cartas por aproximadamente **1.65**:

| Custo de Mana da Mágica | Turno Alvo | Fontes Necessárias (Commander 99) |
| :--- | :---: | :---: |
| **{C}** | Turno 1 | **23** fontes coloridas |
| **{1}{C}** | Turno 2 | **21** fontes coloridas |
| **{C}{C}** | Turno 2 | **33** fontes coloridas |
| **{2}{C}** | Turno 3 | **20** fontes coloridas |
| **{1}{C}{C}** | Turno 3 | **31** fontes coloridas |
| **{C}{C}{C}** | Turno 3 | **38** fontes coloridas |
| **{2}{C}{C}** | Turno 4 | **30** fontes coloridas |

> [!TIP]
> Em Commander multicolorido (3+ cores), é virtualmente impossível conjurar consistentes {C}{C}{C} no Turno 3 sem uma base de mana quase perfeita de *Fetchlands*, *Shocklands* e *Duals*, ou depender fortemente de pedras de mana fixadoras de 2 manas (*Arcane Signet*, *Talismãs*).

---

## 2. Cálculo da Quantidade Total de Terrenos

### Fórmula de Regressão Linear de Karsten (Decks de 60 Cartas)
$$\text{Terrenos} \approx 16 + 3.1 \times (\text{Custo de Mana Médio das Mágicas})$$

- Exemplo 1: Deck Burn / Prowess (Custo Médio = 1.25)
  $$\text{Terrenos} = 16 + 3.1 \times 1.25 \approx 19.8 \rightarrow \mathbf{20\text{ terrenos}}$$
- Exemplo 2: Deck Midrange clássico (Custo Médio = 2.40)
  $$\text{Terrenos} = 16 + 3.1 \times 2.40 \approx 23.4 \rightarrow \mathbf{24\text{ terrenos}}$$
- Exemplo 3: Deck de Controle lento (Custo Médio = 3.10)
  $$\text{Terrenos} = 16 + 3.1 \times 3.10 \approx 25.6 \rightarrow \mathbf{26\text{ terrenos}}$$

### O Efeito "Cantrip" (Mágicas de Compra de 1 Mana)
Mágicas baratas de manipulação de topo/compra (*Brainstorm*, *Ponder*, *Preordain*, *Consider*, *Opt*, *Mishra's Bauble*) agem como "frações de terreno":
- Regra prática: Cada **4 cantrips eficientes de 1 mana** permitem reduzir de **1 a 1.5 terrenos** do total do deck.
- É por isso que decks de Legacy como *Delver of Secrets* conseguem operar de forma consistente com apenas **18 a 19 terrenos**, mesmo jogando mágicas de custo 2 e 3.

### Quantidade de Terrenos no Commander (EDH)
- **Casual / Curva 3.3 a 3.8**: **37 a 39 terrenos**.
- **Otimizado / Curva 2.6 a 3.2**: **34 a 36 terrenos** + 10-12 aceleradores de 2 manas.
- **High Power / Curva 2.0 a 2.5**: **32 a 34 terrenos** + 12-14 aceleradores rápidos.
- **cEDH / Curva 1.2 a 1.8**: **26 a 30 terrenos** + 14-18 pedras de custo zero e positivo (*Mana Crypt*, *Mox Diamond*, *Chrome Mox*, *Lotus Petal*, *Mox Opal*, *Sol Ring*).

---

## 3. Distribuição Hipergeométrica e Mão Inicial

A distribuição hipergeométrica calcula a probabilidade exata de obter $k$ sucessos em uma amostra de tamanho $n$, extraída de uma população de tamanho $N$ que contém $K$ sucessos totais, sem reposição:

$$P(X = k) = \frac{\binom{K}{k} \binom{N - K}{n - k}}{\binom{N}{n}}$$

### Exemplos Práticos:
1. **Probabilidade de ter entre 2 e 4 terrenos na mão inicial (7 cartas, deck de 60 com 24 terrenos)**:
   - $P(2 \le X \le 4) \approx 74.5\%$.
   - Apenas 1 terreno ou menos: $\approx 15.6\%$.
   - 5 terrenos ou mais: $\approx 9.9\%$.
2. **Probabilidade de ter pelo menos 1 cópia de uma carta 4-of na mão inicial**:
   - $P(X \ge 1) = 1 - \frac{\binom{56}{7}}{\binom{60}{7}} \approx 39.95\%$.
   - Com o *Mulligan de Londres* (vendo 7 cartas novamente), a chance de encontrar a carta-chave com 1 mulligan sobe para $\approx 64\%$.

---

## 4. Hierarquia (Tiers) dos Terrenos no Magic

### Tier 0: O Ápice da Consistência
- **Duals Originais (ABUR)**: *Volcanic Island*, *Underground Sea*, *Tropical Island*, etc. (Entram desviradas sem custo, possuem tipos de terreno básico).
- **Fetchlands**: *Scalding Tarn*, *Polluted Delta*, *Misty Rainforest*, etc. (Buscam qualquer cor via duals/shocks/triomas, limpam o topo, ativam *Shuffle* e alimentam o cemitério).

### Tier 1: Alta Performance
- **Shocklands**: *Steam Vents*, *Watery Grave*, *Overgrown Tomb*. (Buscam com fetch, opção de pagar 2 de vida para entrar desvirada).
- **Triomas & Surveil Lands**:
  - Triomas (*Raugrin Triome*, etc.): Buscáveis com fetches, geram 3 cores, reciclam (*Cycle 3*).
  - Surveil Lands (*Thundering Falls*, *Undercity Sewers*): Buscáveis com fetches, vigiam 1 (*Surveil 1*).
- **Fastlands**: *Spirebluff Canal*, *Blackcleave Cliffs*. (Entram desviradas nos turnos cruciais 1, 2 e 3).
- **Bondlands (Commander)**: *Sea of Clouds*, *Morphic Pool*. (Entram desviradas se você tiver 2 ou mais oponentes, perfeitas para multijogador).
- **Horizon Lands**: *Fiery Islet*, *Horizon Canopy*. (Geram cores desviradas e se sacrificam para comprar cartas no late-game).

### Tier 2: Fixadores Sólidos
- **Painlands**: *Shivan Reef*, *Yavimaya Coast*. (Entram desviradas incondicionalmente, geram incolor sem dano ou cores por 1 de dano).
- **Checklands**: *Sulfur Falls*, *Drowned Catacomb*. (Entram desviradas se você controlar o tipo de terreno correspondente).
- **Slowlands**: *Stormcarved Coast*, *Shipwreck Marsh*. (Entram desviradas a partir do turno 3).
- **Filterlands**: *Cascade Bluffs*, *Sunken Ruins*. (Convertem mana incolor ou colorida em combinações duplas da mesma cor).

### Tier 3 / Budget:
- **Pathways**: *Riverglide Pathway // Lavaglide Pathway*.
- **Bouncelands / Karoo**: *Izzet Boilerworks*. (Geram vantagem de cartas virtual, mas atrasam o tempo e sofrem para destruição de terrenos).
- **Scrylands / Campus**: *Temple of Epiphany*. (Entram viradas, úteis apenas em orçamentos limitados).

### Terrenos Utilitários de Alto Impacto
- **Remoção de Terreno**: *Wasteland*, *Strip Mine*, *Demolition Field*, *Ghost Quarter*.
- **Canaletas de Kamigawa**: *Boseiju, Who Endures*, *Otawara, Soaring City*, *Takenuma, Abandoned Mire*. (Praticamente sem custo de oportunidade, difíceis de anular).
- **Motores de Ameaça/Mana**: *Urza's Saga*, *Ancient Tomb*, *Cabal Coffers* + *Urborg, Tomb of Yawgmoth*, *Nykthos, Shrine to Nyx*.
