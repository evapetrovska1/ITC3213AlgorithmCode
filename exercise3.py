"""
Q3 Solution - Minimum Total Cost MST
Algorithm: Two-phase Prim's + Dijkstra
"""

import heapq

''' PARSING THE INPUT FILE '''
def parse_input(filename):
    # Open the file
    with open(filename, 'r') as f:
        lines = [line.strip() for line in f.readlines()] # strip the line of any trailing spaces
    
    # Assign n value to the first line of input
    n = int(lines[0])
    clear_adj = {}  # Adjacency list for clearing costs
    travel_adj = {} # Adjacency list for traversal costs
    
    # Loop through each line and populate the adjacency list
    for i in range(1, n + 1):
        line = lines[i]
        tokens = line.split()
        village = tokens[0]
        clear_adj[village] = []
        travel_adj[village] = []
        
        # Process in chunks: each chunk is [neighbor, clearing cost, traversal cost]
        j = 1
        while j < len(tokens):
            neighbor = tokens[j]
            clear_cost = int(tokens[j + 1])
            travel_cost = int(tokens[j + 2])  # This is the traversal cost!
            
            clear_adj[village].append((neighbor, clear_cost))
            travel_adj[village].append((neighbor, travel_cost))
            j += 3  # Move to next triple: neighbor, clear_cost, travel_cost
    
    return n, clear_adj, travel_adj

''' DIJKSTRA ALGORITHM FOR THE TRAVERSAL COSTS'''
def dijkstra(travel_adj, start):
    # Define the distances list to hold the visited villages
    distances = {node: float('inf') for node in travel_adj}
    
    # Start node
    distances[start] = 0

    # Priority queue to process the closest unvisited village next
    pq = [(0,start)]

    while pq:
        # Get the village with the smallest distance from the pq
        dist, node = heapq.heappop(pq)
        
        # If shorter path already exists, skip processing
        if dist > distances[node]:
            continue

        # Explore all neighbors from the current node
        for neighbor, travel_cost in travel_adj[node]:

            # New distance
            new_dist = dist + travel_cost
            
            # If a shorter path exists, update it
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))

    return distances

''' PRIM'S ALGORITHM IMPLEMENTATION '''
def prim_mst(clear_adj, n):
    # Initialize all of the variables
    visited = set()
    min_heap = []
    mst_list = []
    total_clear_cost = 0
    
    # Start at 'a'
    start_node = 'a'
    visited.add(start_node)
    
    # Push all edges from start node
    for neighbor, cost in clear_adj[start_node]:
        heapq.heappush(min_heap, (cost, start_node, neighbor))
    
        
    while min_heap and len(mst_list) < n - 1:
        cost, u, v = heapq.heappop(min_heap) # Find the minimum cost edge
        
        # If edge is visited, skip it
        if v in visited:
            continue
        
        # Else, append the edge to the list, update the cost, and add the edge to the visited
        mst_list.append((u, v))
        total_clear_cost += cost
        visited.add(v)
        
        # Push all edges from the newly visited node
        for neighbor, edge_cost in clear_adj[v]:
            if neighbor not in visited:
                heapq.heappush(min_heap, (edge_cost, v, neighbor))
    
    return mst_list, total_clear_cost

''' DOING DIJKSTRA ON PRIM'S MST '''
def compute_travel_cost_after_mst(travel_adj, mst_list):
    total_travel = 0
    current = 'a'

    for u, v in mst_list:
        # Use Dijkstra with traversal costs to find path from current position to road start
        travel_distances = dijkstra(travel_adj, current)
        total_travel += travel_distances[u]
        current = v

    return total_travel

def main():
    filename = 'input.txt'
    n, clear_adj, travel_adj = parse_input(filename)

    # Phase 1: Build MST using clearing costs
    mst_list, clear_cost = prim_mst(clear_adj, n)
    
    # Phase 2: Compute travel costs using traversal costs
    travel_cost = compute_travel_cost_after_mst(travel_adj, mst_list)

    print("------ MST WITH DIJKSTRA ------")
    for u, v in mst_list:
        if u < v:
            print(u + v)
        else:
            print(v + u)

    print("CLEAR COST:", clear_cost)
    print("TRAVEL COST:", travel_cost)
    print("TOTAL COST:", clear_cost + travel_cost)

if __name__ == "__main__":
    main()