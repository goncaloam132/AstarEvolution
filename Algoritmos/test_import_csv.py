from csv_scripts import csv_pandas
from csv_scripts import csv_as_networkx
from csv_scripts import draw_graph
import networkx as nx

filename = "dijkstra_graph.csv"
filepath = '.\\'+ filename
data = csv_pandas(filepath)
graph_nx = csv_as_networkx(filepath)

print(data.head())
print(graph_nx.edges(data=True))
draw_graph(graph_nx)