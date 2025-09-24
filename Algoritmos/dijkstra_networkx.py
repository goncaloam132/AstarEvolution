import networkx as nx
import matplotlib.pyplot as plt

# Criação do grafo
G = nx.Graph()

# Vértices
vertices = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
G.add_nodes_from(vertices)

# Arestas e pesos
arestas = [
    ('A', 'B', 5), ('A', 'F', 3), ('B', 'C', 2), ('B', 'G', 3), ('C', 'D', 6),
    ('C', 'H', 10), ('D', 'E', 3), ('E', 'F', 8), ('E', 'H', 5), ('F', 'G', 7), ('G', 'H', 2)
]
G.add_weighted_edges_from(arestas)

# Função para encontrar o menor caminho com Dijkstra
def menor_caminho_dijkstra(grafo, origem, destino):
    caminho = nx.shortest_path(grafo, source=origem, target=destino, weight='weight')
    distancia = nx.shortest_path_length(grafo, source=origem, target=destino, weight='weight')
    return caminho, distancia

# Caminho de A a H
caminho, distancia = menor_caminho_dijkstra(G, 'A', 'H')
print(f"Menor caminho de A para H: {caminho} com distancia {distancia}")

# Visualização do Grafo 
plt.figure(figsize=(8, 6))
pos = nx.spring_layout(G)
nx.draw(G, pos, with_labels=True, node_color='lightblue', edge_color='gray', node_size=2000, font_size=16)
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.title("Grafo")
plt.show()


