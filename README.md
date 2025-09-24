# A* Evolution - Advanced Pathfinding Algorithms

A comprehensive Python project implementing various pathfinding algorithms with advanced visualization capabilities. This project demonstrates the evolution from basic Dijkstra to sophisticated B* algorithms with multi-criteria optimization and 3D visualization.

# Features

# Algorithms Implemented
- **Dijkstra's Algorithm** - Classic shortest path algorithm
- **B* Algorithm** - Advanced pathfinding with heuristic optimization
- **Multi-criteria Pathfinding** - Weighted optimization considering multiple factors (distance, cost, time)

# Visualization Capabilities
- **2D Graph Visualization** - Interactive network graphs with edge labels
- **3D Animated Paths** - Rotating 3D visualizations with path highlighting
- **Real-time Algorithm Visualization** - Step-by-step algorithm execution
- **Multiple Heuristic Functions** - Euclidean, Manhattan, Chebyshev, Minkowski, and Mahalanobis distances

# Data Support
- **City Networks** - European city connections with toll, fuel, and distance data
- **Street Networks** - Real street data from Viana do Castelo, Portugal
- **Custom Graph Formats** - Flexible CSV import with multiple weight attributes

# Project Structure

```
AstarEvolution/
├── Algoritmos/                 # Algorithm implementations
│   ├── algo_b_star.py         # B* algorithm with multi-criteria optimization
│   ├── algo_b_star_RP.py      # B* helper functions and heuristics
│   ├── algo_dijkstra_path_length.py      # Dijkstra implementation
│   ├── algo_dijkstra_path_length_city.py # City-specific Dijkstra
│   ├── csv_scripts.py         # Data import and graph utilities
│   ├── dijkstra_networkx.py   # NetworkX-based Dijkstra
│   ├── graph.py               # Custom graph data structure
│   └── test_import_csv.py     # CSV import testing
├── Grafos/                    # Graph data files
│   ├── cities_nodes_special.csv      # European cities network
│   ├── dijkstra_graph.csv           # Simple test graph
│   └── viana_streets_network_named.csv # Viana do Castelo streets
├── requirements.txt           # Python dependencies
└── README.md                 # This file
```

# Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/goncaloam132/AstarEvolution.git
   cd AstarEvolution
   ```

2. **Create virtual environment**
   ```bash
   py -m venv .venv
   .\.venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

# Usage

# Running B* Algorithm
```bash
# European cities example
.\.venv\Scripts\python.exe -m Algoritmos.algo_b_star cities_nodes_special Berlin Madrid

# Simple graph example
.\.venv\Scripts\python.exe -m Algoritmos.algo_b_star dijkstra_graph A H
```

# Running Dijkstra Algorithm
```bash
# Cities with multiple criteria
.\.venv\Scripts\python.exe -m Algoritmos.algo_dijkstra_path_length cities_nodes_special Berlin Madrid

# Street network example
.\.venv\Scripts\python.exe -m Algoritmos.algo_dijkstra_path_length_city viana_streets_network_named "Alameda João Alves Cerqueira" "Rua Góis Pinto"
```

# Basic NetworkX Dijkstra
```bash
.\.venv\Scripts\python.exe -m Algoritmos.dijkstra_networkx
```

#  Configuration

# Weight Configuration
The algorithms support multiple weight factors that can be customized:

```python
weight_keys = ["toll", "fuel", "distance_km"]
weight_factors = [0.2, 0.1, 0.7]  # 20% toll, 10% fuel, 70% distance
```

# Heuristic Functions
Available heuristics in `algo_b_star_RP.py`:
- `euclidean` - Standard Euclidean distance
- `manhattan` - Manhattan distance
- `chebyshev` - Chebyshev distance
- `minkowski` - Minkowski distance (with parameter p)
- `mahalanobis` - Mahalanobis distance
- `d_manhattan` - Dynamic Manhattan with penalty

# Visualization Features

# 2D Graph Visualization
- Interactive network graphs
- Edge labels showing distances
- Path highlighting
- Customizable node and edge colors

# 3D Animated Visualization
- Rotating 3D graph representation
- Path highlighting with different colors
- Real-time animation of path traversal
- Customizable viewing angles

# Algorithm Details

# B* Algorithm
The B* algorithm implemented here is an advanced pathfinding method that:
- Uses multiple weight criteria for optimization
- Implements sophisticated heuristics
- Provides real-time visualization
- Supports dynamic weight adjustment

# Multi-criteria Optimization
The system allows optimization based on multiple factors:
- **Distance** - Physical distance between nodes
- **Cost** - Economic cost (tolls, fuel)
- **Time** - Travel time considerations
- **Custom weights** - User-defined importance factors

# Performance Features

- **Efficient Data Structures** - Uses NetworkX for optimized graph operations
- **Memory Management** - Optimized for large networks
- **Real-time Processing** - Interactive algorithm execution
- **Scalable Visualization** - Handles networks of various sizes

# Research Applications

This project is suitable for:
- **Transportation Planning** - Route optimization for vehicles
- **Network Analysis** - Graph theory research
- **Algorithm Comparison** - Performance analysis of different pathfinding methods
- **Educational Purposes** - Learning pathfinding algorithms with visualization

# Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

# License

This project is open source and available under the [MIT License](LICENSE).

---

**Note**: This project demonstrates the evolution of pathfinding algorithms from basic Dijkstra to advanced B* implementations, showcasing both theoretical concepts and practical applications in real-world scenarios.