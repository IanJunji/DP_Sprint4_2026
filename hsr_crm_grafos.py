# =============================================================================
# HOSPITAL SÃO RAFAEL — CRM DE VENDAS
# Sprint 4 — Grafos e Algoritmo de Dijkstra
# Grupo 6
# =============================================================================

import heapq

# -----------------------------------------------------------------------------
# TAREFA 1 — REPRESENTAR O FLUXO COMO GRAFO
# -----------------------------------------------------------------------------
# Modelamos o fluxo do CRM como um dicionário de adjacência.
# Cada nó é uma etapa e as arestas são tuplas (destino, peso/custo).
# O custo aqui representa o TEMPO (em dias) ou ESFORÇO para avançar.
# -----------------------------------------------------------------------------

fluxo_crm = {
    "Lead": [("Contato Inicial", 2), ("Proposta Direta", 10)],
    "Contato Inicial": [("Agendamento", 1), ("Proposta Enviada", 5)],
    "Agendamento": [("Consulta Realizada", 1)],
    "Consulta Realizada": [("Proposta Enviada", 2)],
    "Proposta Enviada": [("Confirmação", 3)],
    "Proposta Direta": [("Confirmação", 3)],
    "Confirmação": [],  # Nó final
}

# -----------------------------------------------------------------------------
# TAREFA 2 — IMPLEMENTAR O ALGORITMO DE DIJKSTRA
# -----------------------------------------------------------------------------
# A função encontra o caminho de menor custo entre um início e um fim.
# Retorna uma tupla (custo_total, caminho_percorrido).
# -----------------------------------------------------------------------------


def dijkstra(grafo, inicio, fim):
    # Fila de prioridade: (custo_acumulado, nó_atual, caminho_ate_aqui)
    fila_prioridade = [(0, inicio, [])]
    visitados = set()

    # Dicionário para armazenar o menor custo conhecido para cada nó
    menores_custos = {no: float("inf") for no in grafo}
    menores_custos[inicio] = 0

    while fila_prioridade:
        (custo_atual, no_atual, caminho) = heapq.heappop(fila_prioridade)

        # Se já encontramos o destino, retornamos o resultado
        if no_atual == fim:
            return custo_atual, caminho + [no_atual]

        if no_atual in visitados:
            continue

        visitados.add(no_atual)
        novo_caminho = caminho + [no_atual]

        # Explorar vizinhos
        for vizinho, peso in grafo.get(no_atual, []):
            custo_total = custo_atual + peso

            # Se o novo custo for menor que o anteriormente conhecido, atualizamos
            if custo_total < menores_custos.get(vizinho, float("inf")):
                menores_custos[vizinho] = custo_total
                heapq.heappush(fila_prioridade, (custo_total, vizinho, novo_caminho))

    return float("inf"), []


# -----------------------------------------------------------------------------
# TAREFA 3 — INTERPRETAR O RESULTADO
# -----------------------------------------------------------------------------


def exibir_analise_fluxo(inicio, fim):
    custo, caminho = dijkstra(fluxo_crm, inicio, fim)

    print("=" * 60)
    print(f"ANÁLISE DE FLUXO CRM: {inicio} -> {fim}")
    print("=" * 60)

    if custo == float("inf"):
        print(f"Não foi possível encontrar um caminho entre {inicio} e {fim}.")
        return

    print(f"MENOR CUSTO TOTAL: {custo} (unidades de tempo/esforço)")
    print(f"MELHOR CAMINHO: {' -> '.join(caminho)}")
    print("-" * 60)

    # Explicação do resultado
    print("POR QUE ESTE FLUXO É MAIS EFICIENTE?")
    if "Agendamento" in caminho:
        print(
            "- O fluxo via 'Agendamento' e 'Consulta' tem custos individuais baixos (1-2),"
        )
        print(
            "  o que compensa o número maior de etapas comparado a uma 'Proposta Direta'."
        )
    else:
        print(
            "- O fluxo direto foi escolhido por reduzir o número de interações burocráticas."
        )

    print("- Evita gargalos de espera e foca na conversão progressiva do Lead.")
    print("=" * 60)


# -----------------------------------------------------------------------------
# EXECUÇÃO
# -----------------------------------------------------------------------------

if __name__ == "__main__":
    # Testando o caminho principal pedido na Sprint: Lead -> Confirmação
    exibir_analise_fluxo("Lead", "Confirmação")

    # Teste extra: Partindo de Contato Inicial
    print("\n")
    exibir_analise_fluxo("Contato Inicial", "Confirmação")
