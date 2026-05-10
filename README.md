# Sprint 4 — Grafos e Dijkstra no CRM

Este repositório contém a implementação da **Sprint 4** do Challenge Hospital São Rafael. O foco desta etapa é a otimização do fluxo de atendimento e vendas (CRM) utilizando Teoria de Grafos e o Algoritmo de Dijkstra.

## 👥 Grupo 6
- **Cilas Pinto Macedo** - RM 560745
- **Ian Junji Maluvayshi Matsushita** - RM 560588
- **Pedro Arão Baquini** - RM 559580
- **Leandro Kamada Pesce Dimov** - RM 560381

---

## 🎯 Objetivo
Modelar o pipeline de um CRM como um grafo direcionado e encontrar o caminho de menor custo (tempo/esforço) entre a entrada de um Lead e a finalização da venda (Confirmação).

## 🛠️ Funcionalidades Implementadas

### 1. Representação do Fluxo como Grafo
O fluxo de vendas foi transformado em um grafo onde:
- **Nós:** Representam as etapas (Lead, Contato, Agendamento, Proposta, etc.).
- **Arestas:** Representam a transição entre etapas.
- **Pesos:** Representam o custo/tempo de conversão.

### 2. Algoritmo de Dijkstra
Implementação de uma função robusta que calcula a rota otimizada, garantindo que o gestor saiba qual o caminho mais rápido para converter um lead.

### 3. Interpretação de Resultados
O sistema não apenas fornece o custo, mas explica por que aquele caminho é o mais eficiente, ajudando na tomada de decisão estratégica.

---

## 📂 Estrutura de Arquivos
- `hsr_crm_grafos.py`: Código fonte principal em Python.
- `plano.md`: Planejamento detalhado e diagrama visual do grafo.

---

## 🚀 Como Executar
1. Certifique-se de ter o Python 3 instalado.
2. Navegue até esta pasta:
   ```bash
   cd sprint4
   ```
3. Execute o script:
   ```bash
   python hsr_crm_grafos.py
   ```

## 🔗 Relação com a Sprint 3
Enquanto a Sprint 3 focou na **limpeza de dados (duplicidade)** e **otimização de recursos (agenda)**, a Sprint 4 utiliza esses dados para otimizar a **estratégia de conversão**, conectando todas as etapas do ecossistema hospitalar.
