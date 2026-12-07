#!/usr/bin/env python3
"""
MTG Mana & Probability Calculator
Baseado nas pesquisas matemáticas e fórmulas de Frank Karsten.

Funcionalidades:
- Cálculo do total de terrenos recomendados com base no CMC médio e cantrips.
- Cálculo de probabilidade hipergeométrica para mãos iniciais e compras.
- Estimativa de fontes coloridas mínimas para consistência de 90%.
"""

import math
import sys
import argparse

def comb(n, k):
    """Retorna combinações de n elementos tomados k a k."""
    if k < 0 or k > n:
        return 0
    return math.comb(n, k)

def hypergeometric_pmf(N, K, n, k):
    """
    Probabilidade exata de obter k sucessos em uma amostra de tamanho n
    de uma população N com K sucessos totais.
    """
    if k < 0 or k > n or k > K or (n - k) > (N - K):
        return 0.0
    return (comb(K, k) * comb(N - K, n - k)) / comb(N, n)

def hypergeometric_cdf_at_least(N, K, n, min_k):
    """
    Probabilidade de obter pelo menos min_k sucessos (P(X >= min_k)).
    """
    prob = 0.0
    for k in range(min_k, min(n, K) + 1):
        prob += hypergeometric_pmf(N, K, n, k)
    return prob

def calculate_recommended_lands(avg_cmc: float, deck_size: int = 60, cantrips: int = 0) -> float:
    """
    Calcula o número recomendado de terrenos pela fórmula de Karsten ajustada:
    Base 60 cartas: Terrenos ≈ 16 + 3.1 * avg_cmc - 0.25 * cantrips
    Ajustado proporcionalmente para decks de 40 cartas (Draft) ou 99 cartas (Commander).
    """
    base_60 = 16.0 + (3.1 * avg_cmc) - (0.25 * cantrips)
    ratio = deck_size / 60.0
    return base_60 * ratio

def get_recommended_colored_sources(cost_type: str, deck_size: int = 60) -> int:
    """
    Retorna as fontes coloridas mínimas para 90% de consistência.
    Valores baseados em decks de 60 cartas:
    - '1C_T1': 14 fontes
    - '1C_T2': 13 fontes
    - '2C_T2': 20 fontes (ex: CC no T2)
    - '1C_T3': 12 fontes
    - '2C_T3': 19 fontes (ex: 1CC no T3)
    - '3C_T3': 23 fontes (ex: CCC no T3)
    - '2C_T4': 18 fontes (ex: 2CC no T4)
    """
    tables_60 = {
        "1C_T1": 14,
        "1C_T2": 13,
        "2C_T2": 20,
        "1C_T3": 12,
        "2C_T3": 19,
        "3C_T3": 23,
        "2C_T4": 18,
    }
    base = tables_60.get(cost_type, 14)
    if deck_size == 60:
        return base
    return round(base * (deck_size / 60.0))

def main():
    parser = argparse.ArgumentParser(description="MTG Mana & Probability Calculator")
    subparsers = parser.add_subparsers(dest="command", help="Comandos disponíveis")

    # Subcomando: lands
    p_lands = subparsers.add_parser("lands", help="Calcular quantidade recomendada de terrenos")
    p_lands.add_argument("--cmc", type=float, required=True, help="Custo de Mana Médio (Avg CMC) das mágicas")
    p_lands.add_argument("--deck-size", type=int, default=60, help="Tamanho do deck (60, 40 ou 99/100, padrão: 60)")
    p_lands.add_argument("--cantrips", type=int, default=0, help="Número de cantrips de 1 mana (ex: Ponder, Opt)")

    # Subcomando: prob
    p_prob = subparsers.add_parser("prob", help="Calcular probabilidade hipergeométrica (P(X >= k))")
    p_prob.add_argument("--deck", type=int, default=60, help="Tamanho total do deck (N)")
    p_prob.add_argument("--copies", type=int, required=True, help="Cópias da carta/tipo no deck (K)")
    p_prob.add_argument("--draw", type=int, default=7, help="Cartas compradas/vistas (n, padrão: 7 da mão inicial)")
    p_prob.add_argument("--target", type=int, default=1, help="Quantidade mínima desejada (k, padrão: 1)")

    # Subcomando: sources
    p_sources = subparsers.add_parser("sources", help="Consultar fontes coloridas necessárias")
    p_sources.add_argument("--cost", type=str, choices=["1C_T1", "1C_T2", "2C_T2", "1C_T3", "2C_T3", "3C_T3", "2C_T4"],
                           required=True, help="Requisito de custo (ex: 1C_T1 para 1 mana no T1, 2C_T2 para CC no T2)")
    p_sources.add_argument("--deck-size", type=int, default=60, help="Tamanho do deck (padrão: 60)")

    args = parser.parse_args()

    if args.command == "lands":
        recommended = calculate_recommended_lands(args.cmc, args.deck_size, args.cantrips)
        print(f"\n[Deck Calculator]")
        print(f"- Tamanho do deck: {args.deck_size} cartas")
        print(f"- CMC Médio das mágicas: {args.cmc:.2f}")
        print(f"- Cantrips de 1 mana: {args.cantrips}")
        print(f"=> Terrenos recomendados: {recommended:.1f} (arredonde para {round(recommended)} terrenos)\n")

    elif args.command == "prob":
        prob_gte = hypergeometric_cdf_at_least(args.deck, args.copies, args.draw, args.target)
        print(f"\n[Probabilidade Hipergeométrica]")
        print(f"- Tamanho do Deck: {args.deck}")
        print(f"- Total de alvos no deck: {args.copies}")
        print(f"- Amostra (cartas vistas): {args.draw}")
        print(f"- Alvo mínimo: pelo menos {args.target}")
        print(f"=> Chance de sucesso: {prob_gte * 100:.2f}%\n")

    elif args.command == "sources":
        sources = get_recommended_colored_sources(args.cost, args.deck_size)
        print(f"\n[Fontes Coloridas Mínimas (90% consistência)]")
        print(f"- Tipo de custo: {args.cost}")
        print(f"- Tamanho do deck: {args.deck_size}")
        print(f"=> Fontes necessárias: {sources}\n")

    else:
        parser.print_help()

if __name__ == "__main__":
    main()
