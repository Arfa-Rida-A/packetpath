class GraphLoader:

    @staticmethod
    def load_graph(filename):
        graph = {}

        with open(filename, 'r') as file:
            for line in file:
                node, neighbors = line.strip().split(":")
                graph[node] = neighbors.split(",")

        return graph