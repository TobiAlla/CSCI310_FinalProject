
"""
Algorithm Comparison Module

Compares Girvan-Newman and Louvain community detection.
"""

import time
import networkx as nx


def evaluateAlgorithm(graph, communities, algorithmName, executionTime):
    """
    Calculate statistics for a community detection algorithm.
    """

    modularity = nx.community.modularity(
        graph, communities
    )

    communitySizes = sorted(
        [len(community) for community in communities],
        reverse=True
    )

    return {
        "name": algorithmName,
        "communities": len(communities),
        "sizes": communitySizes,
        "modularity": modularity,
        "time": executionTime
    }


def compareAlgorithms(graph, gnCommunities, louvainCommunities,
                      gnTime, louvainTime):
    """
    Compare results from both algorithms.
    """

    gnResults = evaluateAlgorithm(
        graph, gnCommunities, "Girvan-Newman", gnTime
    )

    louvainResults = evaluateAlgorithm(
        graph, louvainCommunities, "Louvain", louvainTime
    )



    for results in [gnResults, louvainResults]:

        print(f"\nAlgorithm: {results['name']}")
        print(f"Communities Found: {results['communities']}")
        print(f"Community Sizes: {results['sizes']}")
        print(f"Modularity Score: {results['modularity']:.4f}")
        print(f"Execution Time: {results['time']:.6f} seconds")

   

    if gnResults["modularity"] > louvainResults["modularity"]:
        print("Higher Modularity: Girvan-Newman")

    elif louvainResults["modularity"] > gnResults["modularity"]:
        print("Higher Modularity: Louvain")

    else:
        print("Both algorithms have equal modularity.")

    if gnTime < louvainTime:
        print("Faster Algorithm: Girvan-Newman")
    elif louvainTime < gnTime:
        print("Faster Algorithm: Louvain")
    else:
        print("Both algorithms have equal execution time.")


    return gnResults, louvainResults
