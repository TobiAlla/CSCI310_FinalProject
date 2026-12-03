"""
Girvan-Newman Community Detection

Implements edge betweenness calculation and
the Girvan-Newman community detection algorithm.
"""

import networkx as nx
from collections import defaultdict, deque


def calculateEdgeBetweenness(graph):
    """
    Calculate edge betweenness centrality using
    Brandes' algorithm for unweighted graphs.

    Parameters
    ----------
    graph : networkx.Graph
        The graph to analyze.

    Returns
    -------
    dict
        Edge betweenness values.
    """
    betweenness = defaultdict(float)

    for source in graph.nodes():

        stack = []
        predecessors = {node: [] for node in graph}
        paths = dict.fromkeys(graph, 0)
        paths[source] = 1

        distance = dict.fromkeys(graph, -1)
        distance[source] = 0

        queue = deque([source])

        
        while queue:
            current = queue.popleft()
            stack.append(current)

            for neighbor in graph.neighbors(current):

                if distance[neighbor] < 0:
                    queue.append(neighbor)
                    distance[neighbor] = distance[current] + 1

                if distance[neighbor] == distance[current] + 1:
                    paths[neighbor] += paths[current]
                    predecessors[neighbor].append(current)

        
        dependency = dict.fromkeys(graph, 0.0)

        while stack:
            node = stack.pop()

            for predecessor in predecessors[node]:

                contribution = (
                    paths[predecessor] / paths[node]
                ) * (1 + dependency[node])

                edge = tuple(sorted((predecessor, node)))

                betweenness[edge] += contribution
                dependency[predecessor] += contribution

    
    for edge in betweenness:
        betweenness[edge] /= 2

    return dict(betweenness)


def girvanNewman(graph):
    """
    Detect communities using the Girvan-Newman algorithm.

    The algorithm repeatedly removes the edge with the
    highest edge betweenness.

    The partition with the highest modularity is returned.

    Parameters
    ----------
    graph : networkx.Graph
        The original network graph.

    Returns
    -------
    list
        List of communities, represented as sets.
    """
    workingGraph = graph.copy()

    bestCommunities = [
        set(component)
        for component in nx.connected_components(workingGraph)
    ]

    bestModularity = nx.community.modularity(
        graph, bestCommunities
    )

    
    while workingGraph.number_of_edges() > 0:

        edgeScores = calculateEdgeBetweenness(workingGraph)

        if not edgeScores:
            break

       
        highestEdge = max(edgeScores, key=edgeScores.get)

        
        workingGraph.remove_edge(*highestEdge)

        
        communities = [
            set(component)
            for component in nx.connected_components(workingGraph)
        ]

        
        modularity = nx.community.modularity(
            graph, communities
        )

        
        if modularity > bestModularity:
            bestModularity = modularity
            bestCommunities = communities.copy()

       
        if len(communities) == graph.number_of_nodes():
            break

    return bestCommunities
