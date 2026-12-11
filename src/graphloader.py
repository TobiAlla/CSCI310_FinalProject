

"""
Loads network datasets for the Community Detection Visualizer.
"""

from pathlib import Path
import networkx as nx



PROJECT_ROOT = Path(__file__).resolve().parent.parent


def loadGraph(dataset="karate"):
    """
    Load a graph dataset.

    Supported datasets:
    - karate: NetworkX built-in Karate Club graph.
    - facebook: Facebook social network from SNAP.
    """

    dataset = dataset.lower()

    if dataset == "karate":
        return nx.karate_club_graph()

    elif dataset == "facebook":
        facebook_path = PROJECT_ROOT / "data" / "facebook_combined.txt.gz"

        if not facebook_path.exists():
            raise FileNotFoundError(
                f"Facebook dataset not found: {facebook_path}"
            )

        graph = nx.read_edgelist(
            facebook_path,
            nodetype=int,
            create_using=nx.Graph()
        )

        return graph

    else:
        raise ValueError(f"Unknown dataset: {dataset}")


def displayGraphInfo(graph):
    """Display basic information about a graph."""

    print("Graph Information")
    print(f"Nodes: {graph.number_of_nodes()}")
    print(f"Edges: {graph.number_of_edges()}")
    print(f"Average degree: {sum(dict(graph.degree()).values()) / graph.number_of_nodes():.2f}")
    print(f"Density: {nx.density(graph):.4f}")
    print(f"Connected components: {nx.number_connected_components(graph)}")
