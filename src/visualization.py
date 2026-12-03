
"""
Visualization Module

Creates and saves visualizations of network graphs
and detected communities.
"""

import networkx as nx
import matplotlib.pyplot as plt
from pathlib import Path


# Project output directory
PROJECT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_DIR / "output" / "graphs"


def visualizeGraph(graph, title="Karate Club Network"):
    """
    Visualize the original network graph.
    """

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    pos = nx.spring_layout(graph, seed=42)

    plt.figure(figsize=(10, 8))

    nx.draw_networkx(
        graph,
        pos,
        with_labels=True,
        node_color="skyblue",
        node_size=600,
        font_size=9,
        font_weight="bold",
        edge_color="gray",
        width=1.2
    )

    plt.title(title, fontsize=16)
    plt.axis("off")
    plt.tight_layout()

    filename = OUTPUT_DIR / "karate_club_raw.png"

    plt.savefig(filename, dpi=300, bbox_inches="tight")

    print(f"Original graph saved to: {filename}")

    plt.show()
    plt.close()


def visualizeCommunities(graph, communities, algorithmName):
    """
    Visualize network communities using different node colors.

    Parameters
    ----------
    graph : networkx.Graph
        Original network graph.

    communities : list
        Detected communities.

    algorithmName : str
        Name of the detection algorithm.
    """

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    pos = nx.spring_layout(graph, seed=42)

    # Assign a color to each community
    nodeColors = {}

    for communityID, community in enumerate(communities):
        for node in community:
            nodeColors[node] = communityID

    colors = [
        nodeColors[node]
        for node in graph.nodes()
    ]

    plt.figure(figsize=(10, 8))

    nx.draw_networkx_edges(
        graph,
        pos,
        alpha=0.4,
        edge_color="gray",
        width=1.2
    )

    nx.draw_networkx_nodes(
        graph,
        pos,
        node_color=colors,
        cmap=plt.cm.Set3,
        node_size=600
    )

    nx.draw_networkx_labels(
        graph,
        pos,
        font_size=9
    )

    plt.title(
        f"Karate Club - {algorithmName} Communities",
        fontsize=16
    )

    plt.axis("off")
    plt.tight_layout()

    # Create filename
    filename = algorithmName.lower().replace(" ", "_")
    filepath = OUTPUT_DIR / f"{filename}.png"

    plt.savefig(filepath, dpi=300, bbox_inches="tight")

    print(f"{algorithmName} visualization saved to: {filepath}")

    plt.show()
    plt.close()

