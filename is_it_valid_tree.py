#!/usr/bin/env python
import json
import math
import os
import random
import re
import sys
import traceback
from collections import deque

def input_int32(data):
    argument = int(data)
    return argument


def input_list_int32(data):
    argument = []
    for json_array_item in data:
        argument.append(input_int32(json_array_item))
    return argument

def is_it_a_tree(node_count, edge_start, edge_end):
    """
    Args:
     node_count(int32)
     edge_start(list_int32)
     edge_end(list_int32)
    Returns:
     bool
    """
    # Write your code here.
    
    par = list(range(node_count))
    rank = [1]*node_count
    
    def find(n1):
        res = n1
        
        while res != par[res]:
            par[res] = par[par[res]]
            res = par[res]
    
        return res
    
    def union(n1, n2):
        p1, p2 = find(n1), find(n2)
        
        if p1 == p2:
            return True 
            
        if rank[p2] > rank[p1]:
            par[p1] = p2
            rank[p2] += rank[p1]
        else:
            par[p2] = p1
            rank[p1] += rank[p2]
        
        return False
    
    
    for i in range(len(edge_start)):
        n1, n2 = edge_start[i], edge_end[i]
        if union(n1, n2):
            return False
    
    singleton = find(0)
    
    for node in range(node_count):
        if singleton != find(node):
            return False
            
    return True

json_string = """
{
"node_count": 4,
"edge_start": [0, 0, 0],
"edge_end": [1, 2, 3]
}
"""
try:
    data = json.loads(json_string)
    node_count = input_int32(data['node_count'])
    edge_start = input_list_int32(data['edge_start'])
    edge_end = input_list_int32(data['edge_end'])

#edges = input_list_list_int32(data['edges'])
except Exception as ex:
    sys.stderr.write('reading-input-failed-json\n')
    traceback.print_exc()
    raise ex
result = is_it_a_tree(node_count, edge_start, edge_end)
print(result)