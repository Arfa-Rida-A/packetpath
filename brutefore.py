class BruteForce:

    @staticmethod
    def search(graph, start, goal):

        stack = [(start, [start])]

        while stack:

            node, path = stack.pop()

            if node == goal:
                return path

            for neighbor in graph[node]:
                if neighbor not in path:
                    stack.append((neighbor, path + [neighbor]))

        return None