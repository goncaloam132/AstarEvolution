# https://github.com/GurkNathe/Pathfinding-Algorithms/tree/main
# B*
#  site:
#   https://gurknathe.github.io/Pathfinding-Algorithms/
#  script: 
#   https://github.com/GurkNathe/Pathfinding-Algorithms/blob/main/main/algorithms/BStar.py
#    dependencia do script: 
#       https://github.com/GurkNathe/Pathfinding-Algorithms/blob/main/main/algorithms/RP.py
#  pdf: 
#   https://github.com/GurkNathe/Pathfinding-Algorithms/blob/main/resources/b_star.pdf
#

import sys
from matplotlib import animation
import networkx as nx
import matplotlib.pyplot as plt
import pygame
from queue import PriorityQueue
from Algoritmos.algo_b_star_RP import reconstruct_path, check, heuristic
from Algoritmos.csv_scripts import csv_as_networkx_cities_with_headers

# .venv\Scripts\python.exe -m Algoritmos.algo_b_star_city viana_streets_network_named "Alameda João Alves Cerqueira" "Rua de Santa Clara"
# .venv\Scripts\python.exe -m Algoritmos.algo_b_star_city viana_streets_network_named "Rua de Olivença" "Estrada da Abelheira"
filename = sys.argv[1]+".csv"
filepath = './Grafos/'+ filename
node_source = sys.argv[2]
node_target = sys.argv[3]

graph = csv_as_networkx_cities_with_headers(filepath, "origin", "destination")

# origin,destination,
# distance_meters,duration_minutes,unlevel_percent,
# intersect_lon,intersect_lat

weight_keys = ["distance_meters", "duration_minutes"]
weight_factors=[0.5, 0.5]


def b_star(grid: object):
    """
    Perform a B* search from start to end.

    Args:
        grid (Grid): An object representing the current grid

    Returns:
        None: The function updates the screen with the search progress and path.
    """

    # Initialize counters and sets
    count = 0
    open_set = PriorityQueue()
    open_set.put((0, count, grid.start))
    came_from = {}

    # Initialize dictionaries to store the g scores for each node
    g_score = {node: float("inf") for row in grid.grid for node in row}
    g_score[grid.start] = 0

    # Initialize a set to store the nodes in the open set
    open_set_hash = {grid.start}

    # Initialize a flag to track whether the search should continue
    run = True

    # Perform the search
    while not open_set.empty() and run:
        # Check for exit events
        run = check(pygame.event.get(), run)

        # Get the current node from the open set
        _, _, current = open_set.get()
        open_set_hash.remove(current)

        # End the search if the current node is the end node
        if current.is_end():
            reconstruct_path(came_from, grid.end, grid.draw)
            grid.end.make_end()
            break

        # Check the neighbors of the current node
        for neighbor in current.neighbors:
            # Calculate the tentative g score for the neighbor
            temp_g_score = g_score[current] + 1

            # Update the g and f scores for the neighbor if the
            # tentative g score is lower
            if temp_g_score < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = temp_g_score

                # Add the neighbor to the open set if it is not already there
                if neighbor not in open_set_hash:
                    f_score = temp_g_score + heuristic("d_manhattan", neighbor, grid.end)
                    count += 1
                    open_set.put((f_score, count, neighbor))
                    open_set_hash.add(neighbor)

                    if not neighbor.is_start() and not neighbor.is_end():
                        neighbor.uncheck()

        # Update the screen with the search progress
        grid.draw()

        # Check the current node if it is not the start node
        if not current.is_start():
            current.check()

def b_star_graph(graph, source, target, weight_keys, weight_factors, heuristic_func):
    """
    Perform a B* search from start to end.

    Args:
        graph (nx.Graph): The input graph.
        source (str): Starting node.
        target (str): Ending node.
        weight_keys (list): List of weight keys to consider (e.g., ['time', 'cost']).
        weight_factors (list): Importance of each weight in same order as weight_keys.
        heuristic_func (function): Function to estimate cost from a node to the goal.

    Returns:
        path (list): List of nodes representing the shortest path from start to goal.
    """

    # Initialize counters and sets
    count = 0
    open_set = PriorityQueue()
    open_set.put((0, 0, source))
    came_from = {}

    # Initialize dictionaries to store the g scores for each node
    g_score = {node: float("inf") for node in graph.nodes}
    g_score[source] = 0

    # Initialize a set to store the nodes in the open set
    open_set_hash = {source}

    # Perform the search
    while not open_set.empty():
        # Get the current node from the open set
        _, _, current = open_set.get()
        open_set_hash.remove(current)

        # End the search if the current node is the end node
        if current == target:
            # A função reconstruct_path() era para desenhar na grelha
            # Refiz a função para só devolver os nós do caminho
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(source)
            return path[::-1]

        # Check the neighbors of the current node
        for neighbor in graph.neighbors(current):
            # Calculate the tentative g score for the neighbor
            edge_data = graph[current][neighbor]
            cost = sum(weight_factors[i] * edge_data.get(weight_keys[i], float('inf'))
                       for i in range(len(weight_keys)))
            tentative_g_score = g_score[current] + cost

            # Update the g and f scores for the neighbor if the
            # tentative g score is lower
            if tentative_g_score < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g_score
                f_score = tentative_g_score + heuristic_func(neighbor, target, weight_keys, weight_factors)

                # Add the neighbor to the open set if it is not already there
                if neighbor not in open_set_hash:
                    count += 1
                    open_set.put((f_score, count, neighbor))
                    open_set_hash.add(neighbor)

    # Não encontrou caminho
    return None  

def weight_heuristic(node, target, weight_keys, weight_factors):
    total_heuristic = 0
    
    for key, factor in zip(weight_keys, weight_factors):
        try:
            value = nx.shortest_path_length(graph, source=node, target=target, weight=key)
        except nx.NetworkXNoPath:
            value = float('inf')
        total_heuristic += factor * value
    
    return total_heuristic

def get_path_travel_cost(graph, path, weight_keys):
    """
    Devolve um dicionário com o custo total do caminho. (Kilometros, Litros, Minutos)

    Args:
        path (list): Lista dos nós no caminho (ex: ['A', 'B', 'C', 'H']).
        graph (networkx.Graph): O grafo
        weight_keys (list): Lista dos nomes dos pesos (ex: ['kms', 'mins', 'ltrs']).

    Returns:
        dict: Dicionário com os nomes dos pesos como keys e as suas somas como values.
    """
    total_costs = {key: 0 for key in weight_keys}

    for i in range(len(path) - 1):
        node = path[i]
        next_node = path[i + 1]

        edge_data = graph.get_edge_data(node, next_node, default={})
        for key in weight_keys:
            total_costs[key] += edge_data.get(key, float('inf'))

    return total_costs
    

def draw_graph(G, title):
    """
    Desenha um grafo usando networkx e matplotlib. 
    Modificado da mesma função de csv_scripts.

    Args:
        G (nx.Graph): Grafo criado com networkx.
    """
    pos = nx.spring_layout(G)  

    plt.figure(figsize=(8, 6))

    nx.draw(G, pos, with_labels=True, node_color='lightblue', edge_color='gray', node_size=2000, font_size=10, font_weight="bold", arrows=True)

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

def draw_3d_path_with_animation(G, pos_3d, path, title="Representação 3D"):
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

path = b_star_graph(
    graph,
    source=node_source,
    target=node_target,
    weight_keys=weight_keys,
    weight_factors=weight_factors,
    heuristic_func=weight_heuristic
)

print("Path found:")
print_lines(path)
cost = get_path_travel_cost(graph, path, weight_keys)
#print("Total:", get_path_travel_cost(graph, path, weight_keys))
print("Total:")
print_object(cost)

# draw_path(graph, path, "Caminho encontrado por preferência de pesos")

pos_3d = nx.spring_layout(graph, dim=3)
draw_3d_path_with_animation(graph, pos_3d, path)
