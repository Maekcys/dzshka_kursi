def dfs_visit(graph, start, visited=None):
    if visited is None:
        visited = set()
    visited.add(start)
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs_visit(graph, neighbor, visited)
    return visited

def is_network_connected(graph):
    start_vertex = next(iter(graph))
    visited = dfs_visit(graph, start_vertex)
    return len(visited) == len(graph)

# def get_all_clusters(graph):
#     if is_network_connected(graph):
#         return "all is algright:3"
#     not_lonely_100%_servers = dfs_visit(graph)
#     lonely_servers = list(graph.keys())
#     while True:
#         if lonely_servers in d
#         lonely_servers.pop()

import heapq


def calculate_route_cost(graph, route):
    iterator = 0
    cost = 0
  
    while iterator + 1 < len(route):
      start = route[iterator]
      next = route[iterator + 1]

      if next in graph[start]:
        cost += graph[start][next]
      else:
        return -1
      
      iterator += 1
    
    return cost

def get_two_closest(candidates):
    return []


roads = {
    'Київ': [('Житомир', 140), ('Полтава', 340)],
    'Житомир': [('Рівне', 190), ('Вінниця', 130)],
    'Рівне': [('Львів', 210)],
    'Вінниця': [],
    'Полтава': [],
    'Львів': []
}

print("Вартість маршруту Київ -> Житомир -> Рівне -> Львів:",
      calculate_route_cost(roads, ['Київ', 'Житомир', 'Рівне', 'Львів']))
print("Вартість неіснуючого маршруту Київ -> Львів:",
      calculate_route_cost(roads, ['Київ', 'Львів']))

raw_candidates = [(340, 'Полтава'), (140, 'Житомир'), (540, 'Львів'), (270, 'Вінниця')]
print("Два найближчі міста з купи:", get_two_closest(raw_candidates))

    
def aura_stairs(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    dp = [0] * (n + 1)
    dp[1] = 1  
    dp[2] = 2  
    for i in range(3, n + 1):
        

    return dp[n]

