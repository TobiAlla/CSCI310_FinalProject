
"""
main.py
====================================
Community Detection Visualizer

Main program for comparing Girvan-Newman
and Louvain community detection algorithms.

| Author: Tobias Allerstorfer
| Date: 2026 November 23
"""

import time

from results import saveResults
from networkx.algorithms.community import modularity
from graphloader import loadGraph, displayGraphInfo
from girvanNewman import girvanNewman
from louvain import runLouvain
from comparison import compareAlgorithms
from visualization import visualizeGraph, visualizeCommunities


def main():

    dataset = "facebook"  

    print(f"\nLoading {dataset} dataset...")

    graph = loadGraph(dataset)

    print("Dataset loaded successfully!")

    displayGraphInfo(graph)

    algorithmResults = []

    
    if dataset == "karate":

        visualizeGraph(graph, "Karate Club - Original Network")

        print("\nRunning Girvan-Newman algorithm...")

        startTime = time.perf_counter()
        gnCommunities = girvanNewman(graph)
        gnTime = time.perf_counter() - startTime

        print("Girvan-Newman completed!")

        print("\nRunning Louvain algorithm...")

        startTime = time.perf_counter()
        louvainCommunities = runLouvain(graph)
        louvainTime = time.perf_counter() - startTime

        print("Louvain completed!")

        compareAlgorithms(
            graph,
            gnCommunities,
            louvainCommunities,
            gnTime,
            louvainTime
        )

        algorithmResults.append(
            ("Girvan-Newman", gnCommunities, gnTime)
        )

        algorithmResults.append(
            ("Louvain", louvainCommunities, louvainTime)
        )

   
    else:

        print("\nRunning Louvain algorithm...")

        startTime = time.perf_counter()
        louvainCommunities = runLouvain(graph)
        louvainTime = time.perf_counter() - startTime

        print("Louvain completed!")

        algorithmResults.append(
            ("Louvain", louvainCommunities, louvainTime)
        )

   
    for algorithm, communities, executionTime in algorithmResults:

        communitySizes = [len(community) for community in communities]

        modularityScore = modularity(graph, communities)

        print(f"\n{algorithm} Results")
        print(f"Execution time: {executionTime:.4f} seconds")
        print(f"Number of communities: {len(communities)}")
        print(f"Largest community: {max(communitySizes)} nodes")
        print(f"Smallest community: {min(communitySizes)} nodes")
        print(
            f"Average community size: "
            f"{sum(communitySizes) / len(communitySizes):.2f} nodes"
        )
        print(f"Modularity score: {modularityScore:.4f}")

        saveResults(
            dataset,
            algorithm,
            executionTime,
            communities,
            modularityScore
        )

        visualizeCommunities(
            graph,
            communities,
            f"{dataset} - {algorithm}"
        )

        print("\nIndividual Community Sizes:")

        for communityID, size in enumerate(communitySizes, start=1):
            print(f"Community {communityID}: {size} nodes")


if __name__ == "__main__":
    main()
