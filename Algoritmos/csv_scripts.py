import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

def csv_pandas(filepath):
    """
    Importa um ficheiro .csv

    Args:
        filepath (String): File path do ficheiro

    Returns:
        data: DataFrame, devolvido da função pandas.read_csv()
    """
    data = pd.read_csv(filepath)
    return data
    
def csv_as_networkx(filepath):
    """
    Importa um ficheiro CSV e converte para um grafo NetworkX.

    Args:
        filepath (str): Caminho do ficheiro CSV.

    Returns:
        nx.DiGraph: Grafo direcionado do NetworkX.
    """
    data = pd.read_csv(filepath)
    G = nx.DiGraph()  

    for _, row in data.iterrows():
        origin, destination, kms, ltrs, mins = row
        G.add_edge(origin, destination, kms=kms, ltrs=ltrs, mins=mins)

    return G    

def csv_as_networkx_cities(filepath):
    """
    Importa um ficheiro CSV e converte para um grafo NetworkX.

    Args:
        filepath (str): Caminho do ficheiro CSV.

    Returns:
        nx.DiGraph: Grafo direcionado do NetworkX.
    """
    data = pd.read_csv(filepath)
    G = nx.DiGraph()  

    for _, row in data.iterrows():
        origin_city, destination_city, toll, fuel, distance_km = row
        G.add_edge(origin_city, destination_city, toll=toll, fuel=fuel, distance_km = distance_km)

    return G

def csv_as_networkx_cities_with_headers(filepath, origin_name, destination_name):
    """
    Importa um ficheiro CSV e converte para um grafo NetworkX.

    Args:
        filepath (str): Caminho do ficheiro CSV.

    Returns:
        nx.DiGraph: Grafo direcionado do NetworkX.
    """
    data = pd.read_csv(filepath)
    G = nx.DiGraph()  

    edge_attr_cols = [col for col in data.columns if col not in ['origin', 'destination']]


    for _, row in data.iterrows():
        origin = row[origin_name]
        destination = row[destination_name]

        # Collect all edge attributes dynamically
        attributes = {col: row[col] for col in edge_attr_cols}
        
        G.add_edge(origin, destination, **attributes)

    return G

def draw_graph(G):
    """
    Desenha um grafo usando networkx e matplotlib.

    Args:
        G (nx.Graph): Grafo criado com networkx.
    """
    pos = nx.spring_layout(G)  

    plt.figure(figsize=(8, 6))

    nx.draw(G, pos, with_labels=True, node_color='lightblue', edge_color='gray', node_size=2000, font_size=10, font_weight="bold", arrows=True)

    edge_labels = {(u, v): f"{d['kms']} km" for u, v, d in G.edges(data=True)}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=9, font_color='red')

    plt.title("Grafo de Cidades")
    plt.show()