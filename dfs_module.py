class DFS:

    @staticmethod
    def affected_zones(graph, start):

        visited = set()
        result = []

        def dfs(node):

            visited.add(node)
            result.append(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    dfs(neighbor)

        dfs(start)

        return result