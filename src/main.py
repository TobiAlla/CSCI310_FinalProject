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

    print("\nLoading Karate Club dataset...")

    graph = loadGraph("karate")

    print("Dataset loaded successfully!")

   
    displayGraphInfo(graph)

   
    print("Generating original network visualization")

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

  
    visualizeCommunities(
        graph,
        gnCommunities,
        "Girvan-Newman"
    )

   
    visualizeCommunities(
        graph,
        louvainCommunities,
        "Louvain"
    )

  


if __name__ == "__main__":
    main()
