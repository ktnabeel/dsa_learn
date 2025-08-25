# !/usr/bin/env python
import json
import math
import os
import random
import re
import sys
import traceback
from collections import deque


def check_if_eulerian_cycle_exists(n, edges):
    """
    Args:
     n(int32)
     edges(list_list_int32)
    Returns:
     bool
    """
    # Write your code here.
    nodes = [0]*n
    #print( nodes)
    for a,b in edges:
        #print(a, b)
        nodes[a] += 1 # out
        
        nodes[b] += 1 # in
        
    
    print("Completed Node A=",nodes)
    #print("Completed Node B=",nodes[b])
    
    for n in nodes:
        if n % 2 != 0:
            print(n)
            return False
    return True

def convert_edge_list_to_adjacency_list(n, edges):
    """
    Args:
     n(int32)
     edges(list_list_int32)
    Returns:
     list_list_int32
    """
    # Write your code here.
    nodes = [[] for _ in range(n)]
    for e,v in edges:
        nodes[e].append(v)
        nodes[v].append(e)
        
    for i in nodes:
        i.sort()
        
    return nodes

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
    print(convert_edge_list_to_adjacency_list(n, edges))
    #sys.stdout = original_out
    #output_bool(result)
    #sys.stdout.write('\n')