
"""
Results Module

Saves community detection results to a CSV file.
"""

import csv
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_DIR / "output"
RESULTS_FILE = RESULTS_DIR / "results.csv"


def saveResults(dataset, algorithm, executionTime,
                communities, modularityScore):
    """
    Save community detection statistics to a CSV file.
    """

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    communitySizes = [len(community) for community in communities]

    fileExists = RESULTS_FILE.exists()

    with open(RESULTS_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        if not fileExists:
            writer.writerow([
                "Dataset",
                "Algorithm",
                "Execution Time",
                "Number of Communities",
                "Modularity",
                "Largest Community",
                "Smallest Community",
                "Average Community Size"
            ])

        writer.writerow([
            dataset,
            algorithm,
            round(executionTime, 4),
            len(communities),
            round(modularityScore, 4),
            max(communitySizes),
            min(communitySizes),
            round(sum(communitySizes) / len(communitySizes), 2)
        ])

    print(f"Results saved to: {RESULTS_FILE}")
