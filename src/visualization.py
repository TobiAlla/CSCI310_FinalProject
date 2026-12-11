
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
    """

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Use faster layout settings for larger graphs
    if graph.number_of_nodes() > 500:
        pos = nx.spring_layout(
            graph,
            seed=42,
            iterations=100,
            k=0.08
        )
        figureSize = (16, 12)
        nodeSize = 8
        edgeWidth = 0.15
        edgeAlpha = 0.12
    else:
        pos = nx.spring_layout(graph, seed=42)
        figureSize = (12, 9)
        nodeSize = 400
        edgeWidth = 1.2
        edgeAlpha = 0.4

    # Assign a color to each community
    nodeColors = {}

    for communityID, community in enumerate(communities):
        for node in community:
            nodeColors[node] = communityID

    colors = [nodeColors[node] for node in graph.nodes()]

    plt.figure(figsize=figureSize)

   
    intraEdges = []
    interEdges = []

    for u, v in graph.edges():
        if nodeColors[u] == nodeColors[v]:
            intraEdges.append((u, v))
        else:
            interEdges.append((u, v))


    nx.draw_networkx_edges(
        graph,
        pos,
        edgelist=interEdges,
        alpha=0.025,
        edge_color="gray",
        width=0.2
    )

    # Draw connections within communities
    nx.draw_networkx_edges(
        graph,
        pos,
        edgelist=intraEdges,
        alpha=0.12,
        edge_color="gray",
        width=0.3
    )


    nx.draw_networkx_nodes(
        graph,
        pos,
        node_color=colors,
        cmap=plt.cm.tab20,
        node_size=nodeSize
    )

    
    if graph.number_of_nodes() <= 500:
        nx.draw_networkx_labels(
            graph,
            pos,
            font_size=9
        )

    plt.title(
        f"{algorithmName} Communities",
        fontsize=18
    )

    plt.axis("off")
    plt.tight_layout()

    filename = algorithmName.lower().replace(" ", "_")
    filepath = OUTPUT_DIR / f"{filename}.png"

    plt.savefig(filepath, dpi=300, bbox_inches="tight")

    print(f"{algorithmName} visualization saved to: {filepath}")

    plt.show()
    plt.close()


