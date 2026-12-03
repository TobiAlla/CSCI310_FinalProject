
"""
Louvain Community Detection

Uses the Python-Louvain library to identify
communities by optimizing modularity.
"""

import community.community_louvain as community_louvain


def runLouvain(graph):
    """
    Detect communities using the Louvain algorithm.

    Parameters
    ----------
    graph : networkx.Graph
        The graph to analyze.

    Returns
    -------
    list
        List of communities represented as sets.
    """
  
    partition = community_louvain.best_partition(
        graph,
        random_state=42
    )

    communities = {}

    for node, communityID in partition.items():
        communities.setdefault(communityID, set()).add(node)

    return list(communities.values())
