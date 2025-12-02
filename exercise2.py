"""
Q2 Solution - Minimum Cost MST
Algorithm: Prim's
"""

import heapq

''' PARSING THE INPUT FILE '''
def parse_input(filename):
    # Open the file
    with open(filename, 'r') as f:
        lines = [line.strip() for line in f.readlines()] # strip the line of any trailing spaces
    
    # Assign n value to the first line of input
    n = int(lines[0])
    adj_list = {}
    
    # Loop through each line and populate the adjacency list
    for i in range(1, n + 1):
        line = lines[i]
        tokens = line.split()
        village = tokens[0]
        adj_list[village] = []
        
        # Process in chunks: each chunk is [neighbor, cost, '0']
        j = 1
        while j < len(tokens):
            if tokens[j] == '0':
                j += 1
                continue
                
            neighbor = tokens[j]
            cost = int(tokens[j + 1])
            adj_list[village].append((neighbor, cost))
            j += 2  # Skip to next chunk after '0'
    
    return n, adj_list

''' PRIM'S ALGORITHM IMPLEMENTATION '''
def prim_mst(adj_list, n):
    # Initialize all of the variables
    visited = set()
    min_heap = []
    mst_list = []
    total_cost = 0
    
    # Start at 'a'
    start_node = 'a'
    visited.add(start_node)
    
    # Push all edges from start node
    for neighbor, cost in adj_list[start_node]:
        heapq.heappush(min_heap, (cost, start_node, neighbor))
    
        
    while min_heap and len(mst_list) < n - 1:
        cost, u, v = heapq.heappop(min_heap) # Find the minimum cost edge
        
        # If edge is visited, skip it
        if v in visited:
            continue
        
        # Else, append the edge to the list, update the cost, and add the edge to the visited
        mst_list.append((u, v))
        total_cost += cost
        visited.add(v)
        
        # Push all edges from the newly visited node
        for neighbor, edge_cost in adj_list[v]:
            if neighbor not in visited:
                heapq.heappush(min_heap, (edge_cost, v, neighbor))
    
    return mst_list, total_cost

def main():
    filename = 'input.txt'
    n, adj_list = parse_input(filename)
    
    '''
    Printing the adjacency list for debugging
    print("Adjacency List:")
    for node in sorted(adj_list.keys()):
        print(f"  {node}: {adj_list[node]}")
    '''
    
    mst_edges, total_cost = prim_mst(adj_list, n)
    
    print("------ MIN SPANNING TREE ------")
    for u, v in mst_edges:
        if u < v:
            print(u + v)
        else:
            print(v + u)
    
    print(f"TOTAL COST: {total_cost}")

if __name__ == "__main__":
    main()
