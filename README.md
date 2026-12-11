# Community Detection Visualizer

## Introduction

The Community Detection Visualizer is a Python project that analyzes and visualizes networks. Its main goal is to identify groups of nodes that are more closely connected to each other than to the rest of the network.

The project uses NetworkX to create and analyze graphs, Matplotlib to visualize networks, and Python-Louvain for community detection.

## AI Disclaimer

ChatGPT was used to generate the general structure of the project, help with parts of the implementation, and assist with the Sphinx documentation.

## Implemented Features

The project currently includes:

- Loading multiple network datasets.
- Displaying basic network statistics.
- Implementing the Girvan-Newman algorithm from scratch.
- Using the Louvain algorithm through Python-Louvain.
- Calculating modularity scores.
- Comparing algorithm execution times and community sizes.
- Visualizing detected communities using different colors.
- Improving visualizations for larger networks.
- Saving network visualizations as PNG files.
- Displaying community size statistics.
- Saving algorithm results automatically to a CSV file.

## Technologies

- Python
- NetworkX
- Matplotlib
- Python-Louvain
- NumPy
- SciPy

## Documentation

The project documentation is available online:

[View Project Documentation](https://tobialla.github.io/CSCI310_FinalProject/)

## Installation

Clone or download the project and open the project directory.

Install the required packages using:

```bash
uv pip install -r requirements.txt

