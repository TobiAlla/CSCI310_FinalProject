
# Community Detection Visualizer

## Introduction

The Community Detection Visualizer is a Python project that analyzes and visualizes networks. The goal is to identify groups of nodes that are more closely connected to each other than to the rest of the network.

The project uses NetworkX to create and analyze graphs, Matplotlib to visualize networks, and Python-Louvain for community detection.

## AI Disclaimer

ChatGPT was used to generate the general structure of the project, help with parts of the implementation, and assist with the Sphinx documentation.

## Current Progress

### Progress Report 1

The first milestone focused on setting up the project and creating an initial network visualization.

Implemented features:

- Project structure and documentation.
- Loading the Karate Club dataset using NetworkX.
- Displaying basic network statistics.
- Visualizing the original network.
- Saving network visualizations as PNG files.

### Progress Report 2

The second milestone focused on implementing and comparing two community detection algorithms.

Implemented features:

- Implemented the Girvan-Newman algorithm from scratch.
- Calculating edge betweenness centrality.
- Iteratively removing edges with the highest betweenness.
- Detecting communities using connected components.
- Implemented Louvain community detection using Python-Louvain.
- Calculating modularity scores for both algorithms.
- Comparing the number and size of detected communities.
- Measuring and comparing algorithm execution times.
- Visualizing detected communities using different node colors.

## Planned Features

- Load additional network datasets, including Facebook and collaboration networks.
- Test the algorithms on larger networks.
- Improve network visualizations and comparison results.
- Add support for loading custom network datasets.
- Further analyze the performance and differences between the algorithms.

## Technologies

- Python
- NetworkX
- Matplotlib
- Python-Louvain
- NumPy

## Installation

Install the required packages using:

```bash
uv pip install -r requirements.txt
```

## Running the Program

Run the following command from the project directory:

```bash
python src/main.py
```

## Datasets

Currently, the project uses the Karate Club network built into NetworkX.

The network contains:

- 34 nodes
- 78 edges

Additional datasets, such as Facebook and collaboration networks, are planned for future development.

## Community Detection Algorithms

### Girvan-Newman

The Girvan-Newman algorithm is implemented from scratch. It calculates edge betweenness centrality and repeatedly removes the edge with the highest value to separate the network into communities.

The implementation also evaluates the modularity of different partitions and keeps the partition with the highest modularity.

### Louvain

The Louvain algorithm is implemented using the Python-Louvain library. It detects communities by optimizing the modularity of the network.

## Algorithm Comparison

The project compares Girvan-Newman and Louvain based on:

- Number of detected communities.
- Size of each community.
- Modularity score.
- Execution time.

The results help demonstrate the differences in performance and community detection between the two algorithms.

## Output

The program generates three network visualizations:

- `output/graphs/karate_club_raw.png` - Original network without community detection.
- `output/graphs/girvan_newman.png` - Communities detected using Girvan-Newman.
- `output/graphs/louvain.png` - Communities detected using Louvain.

The program also displays network statistics and a comparison of both algorithms in the terminal.
