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

   
    if dataset == "karate":

        print("\nGenerating original network visualization")

        visualizeGraph(
            graph,
            "Karate Club - Original Network"
        )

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

        visualizeCommunities(graph, gnCommunities, "Girvan-Newman")
        visualizeCommunities(graph, louvainCommunities, "Louvain")

    else:

        print("\nRunning Louvain algorithm...")

        startTime = time.perf_counter()
        louvainCommunities = runLouvain(graph)
        louvainTime = time.perf_counter() - startTime

       
    print("Louvain completed!")

    print(f"\nLouvain execution time: {louvainTime:.4f} seconds")

    communitySizes = [len(community) for community in louvainCommunities]

    print("Community Summary")
    print(f"Number of communities: {len(communitySizes)}")
    print(f"Largest community: {max(communitySizes)} nodes")
    print(f"Smallest community: {min(communitySizes)} nodes")
    print(f"Average community size: {sum(communitySizes) / len(communitySizes):.2f} nodes")

    print("\nIndividual Community Sizes:")

    for communityID, size in enumerate(communitySizes, start=1):
        print(f"Community {communityID}: {size} nodes")
    

        visualizeCommunities(
            graph,
            louvainCommunities,
            "Facebook - Louvain"
        )

if __name__ == "__main__":
    main()