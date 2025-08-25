import json
import math
import os
import random
import re
import sys
import traceback

from collections import deque


# def bfs_traversal(n, edges):
#     """
#     Args:
#      n(int32)
#      edges(list_list_int32)
#     Returns:
#      list_int32
#     """
#     # edge cases
#     if n == 0 or n == 1:
#         return [0]
        
#     # adj list
#     adj_list = [[] for v in range(n)]
    
#     for e1, e2 in edges:
#         adj_list[e1].append(e2)
#         adj_list[e2].append(e1)
    
#     # variables
#     visited = [-1] * n
#     res = []
    
#     # bfs
#     def bfs(v):
#         nonlocal visited
#         nonlocal adj_list
#         nonlocal res
        
#         q = deque()
#         q.append(v)
        
#         while q:
#             node = q.popleft()
#             res.append(node)
            
#             for adj in adj_list[node]:
#                 if visited[adj] == -1:
#                     visited[adj] = 1
#                     q.append(adj)
    
#     # outer loop
#     for v in range(n):
#         if visited[v] == -1:
#             visited[v] = 1
#             bfs(v)
    
#     return res

def bfs_traversal(n, edges):
    """
    Args:
     n(int32)
     edges(list_list_int32)
    Returns:
     list_int32
    """
    # Write your code here.
    
    if n == 0 or n == 1:
        return [0]
    
    nodes = [[] for _ in range(n)]
    
    for e, v in edges:
        nodes[e].append(v)
        nodes[v].append(e)
        
    
    print(nodes)
    q= []
    parent =[-1] * n
    visited = [-1] * n
    captured = [-1] * n
    output = []
        
    
    def bfs(s):
        q.append(s)
        while q:
            vertex = q.pop(0)
            output.append( vertex)
            
            for neighbour in nodes[vertex]:
                print(neighbour)
                if visited[neighbour] == -1:
                    visited[neighbour] =1
                    parent[neighbour] = vertex
                    q.append(neighbour)
            
            
    #outer loop
    for i in range(n):
        if visited[i] == -1:
            visited[i] =1
            bfs(i)
            
    
    return output


def dfs_traversal(n, edges):
    """
    Args:
     n(int32)
     edges(list_list_int32)
    Returns:
     list_int32
    """
    # Write your code here.
    
    if edges is None or n <= 0:
        return []
    
    adjList =[[] for _ in range(n)]
    
    for e,v in edges:
        adjList[e].append(v)
        adjList[v].append(e)
        
    visited = [-1] * n
    s =[]
    output =[]
    
    def dfs(arg):
        s.append(arg)
        while s:
            vertex = s.pop()
            
            if visited[vertex] == -1:
                output.append(vertex)
                print("When vertex ", vertex, "adjList =",adjList[vertex] )
                for neighbor in adjList[vertex]:
                    visited[vertex] = 1
                    s.append(neighbor)
    
    for i in range(n):
        if visited[i] == -1:
            dfs(i)
    
    return output
                
                
        
            
        

        
    

def input_int32(data):
    argument = int(data)
    return argument


def input_list_int32(data):
    argument = []
    for json_array_item in data:
        argument.append(input_int32(json_array_item))
    return argument


def input_list_list_int32(data):
    argument = []
    for json_array_item in data:
        argument.append(input_list_int32(json_array_item))
    return argument

if __name__ == '__main__':
    try:

        json_string = """
{
"n": 6,
"edges": [
[0, 4],
[0, 5],
[1, 2],
[2, 3],
[3, 1],
[4, 3]
]
}
"""
            
        data = json.loads(json_string)
        n = input_int32(data['n'])
        edges = input_list_list_int32(data['edges'])
    except Exception as ex:
        sys.stderr.write('reading-input-failed-json\n')
        traceback.print_exc()
        raise ex

    #original_out = sys.stdout
    #sys.stdout = sys.stderr
    #result = check_if_eulerian_cycle_exists(n, edges)
    #print(result)
    #print(bfs_traversal(n, edges))
    print(dfs_traversal(n, edges))
    #sys.stdout = original_out
    #output_bool(result)
    #sys.stdout.write('\n')
