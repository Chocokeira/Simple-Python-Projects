class graph:
    def __init__(self, directed):
        self.adj_list ={}
        self.directed = directed
    
    def add_node(self, node):
        if node not in self.adj_list:
            self.adj_list[node] = []

    def add_edge(self, src, dest):
        self.add_node(src)
        self.add_node(dest)
        self.adj_list[src].append(dest)
        if not self.directed:
            self.adj_list[dest].append(src)

    def display(self):
        graph_type = "Directed" if self.directed else "Undirected"
        print(f"\n{graph_type} Graph: ")
        for node in self.adj_list:
            print(f"{node} -> {self.adj_list[node]}")

#Undirected Graph
undirected_graph = graph(directed = False)
undirected_graph.add_edge("A", "B")
undirected_graph.add_edge("A", "C")
undirected_graph.add_edge("B", "D")
undirected_graph.display()

#Directed Graph
directed_graph = graph(directed = True)
directed_graph.add_edge("A", "B")
directed_graph.add_edge("A", "C")
directed_graph.add_edge("B", "D")
directed_graph.display()