import math
from graph import Graph, Node

''' Vertex extends the class Node and represents each vertex in the graph'''
class Vertex(Node):
    def __init__(self, value, neighbors=None):
        super().__init__(value, neighbors)
        self.length_from_start = math.inf
        self.previous_node = None
        self.visited = False
    

    ''' Return the distance from a given neighbor'''
    def distance_from_neighbor(self, node):
        for neighbor in self.neighbors:
            if neighbor[0].value == node.value:
                return neighbor[1]
        return None

    def __str__(self):
       return f"{self.value} {self.length_from_start} {self.previous_node} {self.visited}"



''' Represent the Dijkstra Algorithm '''
class Dijkstra:
    def __init__(self, graph, start, target):
        self.graph = graph
        self.start = start
        self.target = target
        self.intialization()

    ''' Initialize the labels of each vertex '''
    def intialization(self):
        for node in self.graph.nodes:
            if node == self.start:
                node.length_from_start = 0
    

    ''' Calculate the return the node with the minimum distance from the source node '''
    def minimum_distance(self):
        next_node = None
        min_value = math.inf
        for node in self.graph.nodes:
            if node.length_from_start < min_value and not node.visited:
                min_value = node.length_from_start
                next_node = node

        return next_node                


    ''' The core of the algorithm. Execute the repetitive steps of Dijkstra'''
    def execution(self):
        target_node = self.graph.find_node(self.target)
        while not target_node.visited:
            # # Select the node with the minimun distrance from start
            selected_node = self.minimum_distance()
            # Update the status of the node (visited = True)
            selected_node.visited = True
            # Update the labels of the neighbors
            for node in selected_node.neighbors:
                connected_node = self.graph.find_node(node[0])
                
                if (selected_node.length_from_start + node[1]) < connected_node.length_from_start:
                    connected_node.length_from_start = selected_node.length_from_start + node[1]
                    connected_node.previous_node = selected_node.value

        # Calculate the path from the source node to target node
        path = [target_node.value]
        while True:
            node = self.graph.find_node(path[-1])
            if node.previous_node is None:
                break
            path.append(node.previous_node)
        
        path.reverse()    
        return path, target_node.length_from_start
        


def main():
    # Create graph
    graph = Graph()
    # Add vertices
    graph.add_node(Vertex('A'))
    graph.add_node(Vertex('B'))
    graph.add_node(Vertex('C'))
    graph.add_node(Vertex('D'))
    graph.add_node(Vertex('E'))
    graph.add_node(Vertex('F'))
    graph.add_node(Vertex('G'))
    graph.add_node(Vertex('H'))
    # Add edges
    graph.add_edge('A', 'B', 5)
    graph.add_edge('A', 'F', 3)
    graph.add_edge('B', 'C', 2)
    graph.add_edge('B', 'G', 3)
    graph.add_edge('C', 'D', 6)
    graph.add_edge('C', 'H', 10)
    graph.add_edge('D', 'E', 3)
    graph.add_edge('E', 'F', 8)
    graph.add_edge('E', 'H', 5)
    graph.add_edge('F', 'G', 7)
    graph.add_edge('G', 'H', 2)

    # Execute the algorithm
    alg = Dijkstra(graph, "A", "H")
    path, path_lenght = alg.execution()
    print(" -> ".join(path))
    print(f"Length of the path: {path_lenght}")

if __name__ == '__main__':
    main()
