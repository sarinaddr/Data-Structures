class Graph:
    def __init__(self, n, directed=False, weighted=False):
        self.n = n
        self.directed = directed
        self.weighted = weighted
        self.M = [*n for _ in range(n)]

    def insert_edge(self, s, t, weight=1):
        self.M[s][t] = weight
        if not self.directed:
            self.M[t][s] = weight

    def delete_edge(self, s, t):
        self.M[s][t] = 0
        if not self.directed:
            self.M[t][s] = 0

    def count_edges(self):
        total = sum(sum(1 for val in row if val != 0) for row in self.M)
        return total if self.directed else total // 2

    def show(self):
        print("Adjacency Matrix:")
        for row in self.M:
            print(" ".join(map(str, row)))


def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()
    visited.add(start)
    print(start, end=" ")
    for neighbor in range(len(graph[start])):
        if graph[start][neighbor] != 0 and neighbor not in visited:
            dfs(graph, neighbor, visited)


from collections import deque


def bfs(graph_matrix, start):
    visited = set()
    queue = deque([start])
    while queue:
        vertex = queue.popleft()
        if vertex not in visited:
            print(vertex, end=" ")
            visited.add(vertex)
            for neighbor, weight in enumerate(graph_matrix[vertex]):
                if weight != 0:
                    queue.append(neighbor)


import heapq


def dijkstra(graph_matrix, start):
    n = len(graph_matrix)
    distances = {v: float('inf') for v in range(n)}
    distances[start] = 0
    pq = [(0, start)]

    while pq:
        current_dist, current_vertex = heapq.heappop(pq)

        if current_dist > distances[current_vertex]:
            continue

        for neighbor, weight in enumerate(graph_matrix[current_vertex]):
            if weight != 0:
                distance = current_dist + weight
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    heapq.heappush(pq, (distance, neighbor))
    return distances