# https://networkx.org/documentation/stable/reference/algorithms/shortest_paths.html
# dijkstra_path_length
#  função: 
#   https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.shortest_paths.weighted.dijkstra_path_length.html#networkx.algorithms.shortest_paths.weighted.dijkstra_path_length    

# Isto é um função que vem com o networkX

import sys
from matplotlib import animation
import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
from Algoritmos.csv_scripts import csv_as_networkx  
from Algoritmos.csv_scripts import csv_as_networkx_cities_with_headers
from mpl_toolkits.mplot3d import Axes3D

# .venv\Scripts\python.exe -m Algoritmos.algo_dijkstra_path_length_city viana_streets_network_named "Alameda João Alves Cerqueira" "Rua Góis Pinto"
# .venv\Scripts\python.exe -m Algoritmos.algo_dijkstra_path_length_city viana_streets_network_named "Rua de Olivença" "Estrada da Abelheira"
filename = sys.argv[1]+".csv"
filepath = './Grafos/'+ filename
source = sys.argv[2]
target = sys.argv[3]

graph = csv_as_networkx_cities_with_headers(filepath, "origin", "destination")

# origin,destination,
# distance_meters,duration_minutes,unlevel_percent,
# intersect_lon,intersect_lat

weight_keys = ["distance_meters", "duration_minutes"]
weight_factors=[0.5, 0.5]



def draw_graph(G, title):
    pos = nx.spring_layout(G)
    plt.figure(figsize=(8, 6))
    nx.draw(G, pos, with_labels=True, node_color='lightblue', edge_color='gray',
            node_size=2000, font_size=10, font_weight="bold", arrows=True)

    edge_labels = {(u, v): f"{d['distance_km']} km" for u, v, d in G.edges(data=True)}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=9, font_color='red')
    plt.title(title)
    plt.show()

def draw_path(G, path, title="Caminho encontrado"):
    """
    Desenha apenas o caminho encontrado no grafo.

    Args:
        G (nx.Graph): Grafo original.
        path (list): Lista de nós representando o caminho.
        title (str): Título do gráfico.
    """
    path_edges = list(zip(path[:-1], path[1:]))

    subG = nx.DiGraph() if G.is_directed() else nx.Graph()
    for u, v in path_edges:
        subG.add_edge(u, v, **G[u][v])

    pos = nx.spring_layout(G)  

    plt.figure(figsize=(8, 6))
    nx.draw(subG, pos, with_labels=True, node_color='lightgreen', edge_color='blue',
            node_size=2000, font_size=10, font_weight="bold", width=2.5)

    edge_labels = {(u, v): f"{d['distance_km']} km" for u, v, d in subG.edges(data=True)}
    nx.draw_networkx_edge_labels(subG, pos, edge_labels=edge_labels, font_size=9, font_color='red')

    plt.title(title)
    plt.show()

def draw_3d_path_with_animation(G, pos_3d, path, title="Rotação 3D do Caminho de Menor Custo"):
    """
    Desenha o caminho em 3D e cria uma animação de rotação, com destaque para os nós do caminho.
    
    Args:
        G (nx.Graph): Grafo original.
        pos_3d (dict): Posições dos nós em 3D.
        path (list): Lista de nós representando o caminho encontrado.
        title (str): Título do gráfico.
    """
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')

    # Função de atualização para animação
    def _frame_update(index):
        ax.clear()

        # Desenha as arestas do grafo completo 
        for u, v in G.edges():
            if u not in path or v not in path:
                ax.plot([pos_3d[u][0], pos_3d[v][0]],
                        [pos_3d[u][1], pos_3d[v][1]],
                        [pos_3d[u][2], pos_3d[v][2]], color='gray', alpha=0.4)

        # Desenha as arestas do caminho 
        for i in range(len(path) - 1):
            u = path[i]
            v = path[i + 1]
            ax.plot([pos_3d[u][0], pos_3d[v][0]],
                    [pos_3d[u][1], pos_3d[v][1]],
                    [pos_3d[u][2], pos_3d[v][2]], color='blue', linewidth=3)  

        # Desenha os nós do caminho em verde
        for node in path:
            ax.scatter(pos_3d[node][0], pos_3d[node][1], pos_3d[node][2], color='lightgreen', s=150)
            ax.text(pos_3d[node][0], pos_3d[node][1], pos_3d[node][2], node, fontsize=12, ha='center', color='black')

        # Destaque o nó atual 
        node = path[index % len(path)]
        ax.scatter(pos_3d[node][0], pos_3d[node][1], pos_3d[node][2], color='red', s=200, marker="s")

        # Atualiza a visão 3D 
        ax.view_init(elev=30, azim=index * 3)  

        # Remover grid e configurar
        ax.grid(False)
        ax.set_axis_off()
        ax.set_title(title)
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
        plt.tight_layout()

    # Criar a animação
    ani = animation.FuncAnimation(
        fig,
        _frame_update,
        frames=len(path),  
        interval=200,  
        cache_frame_data=False
    )

    plt.show()


def print_lines(strings):
    for line in strings:
        print(f"- {line}")
def print_object(obj):
    for key, value in obj.items():
        print(f"- {key}: {value}")

def run_dijkstra(graph, source, target, weight_keys):
    paths = {}
    for weight in weight_keys:
        try:
            path = nx.dijkstra_path(graph, source=source, target=target, weight=weight)
            length = nx.dijkstra_path_length(graph, source=source, target=target, weight=weight)
            paths[weight] = path
            print(f"[Dijkstra - {weight}] Path: {path}")
            print(f"[Dijkstra - {weight}] Total {weight}: {length}\n")
        except nx.NetworkXNoPath:
            print(f"[Dijkstra - {weight}] No path found from {source} to {target}.\n")
    return paths



# Executar Dijkstra
run_dijkstra(graph, source, target, weight_keys)

# Desenhar o grafo
# paths = run_dijkstra(graph, source, target, weight_keys)
# draw_path(graph, paths["toll"], "Caminho mais curto por custo")

# Desenhar o grafo 3D com animação
paths = run_dijkstra(graph, source, target, weight_keys)
pos_3d = nx.spring_layout(graph, dim=3)
# sdraw_3d_path_with_animation(graph, pos_3d, paths["toll"])




