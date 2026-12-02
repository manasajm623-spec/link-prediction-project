from collections import defaultdict
from pathlib import Path

BETA = 0.1
MAX_LENGTH = 6


# 1. Read dataset and create adjacency list
def load_graph(filename):

    graph = defaultdict(set)
    edges = set()

    with open(filename, "r") as file:

        for line in file:
            if not line.strip():
                continue

            u, v, w = map(int, line.split())

            if u == v:
                continue

            graph[u].add(v)
            graph[v].add(u)

            edges.add((min(u, v), max(u, v)))

    return graph, edges


# 2. Calculate Jaccard Coefficient
def calculate_jaccard(graph, edges):

    scores = {}

    nodes = sorted(graph.keys())

    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):

            u = nodes[i]
            v = nodes[j]

            if (u, v) in edges:
                continue

            common = len(graph[u] & graph[v])
            union = len(graph[u] | graph[v])

            if union == 0:
                score = 0
            else:
                score = common / union

            scores[(u, v)] = score

    return scores


# 3. Calculate Katz Score
def calculate_katz(graph, edges):

    scores = defaultdict(float)

    nodes = sorted(graph.keys())

    for source in nodes:

        current = {source: 1}

        for length in range(1, MAX_LENGTH + 1):

            next_counts = defaultdict(int)

            for vertex, count in current.items():
                for neighbor in graph[vertex]:
                    next_counts[neighbor] += count

            current = next_counts

            if length >= 2:

                for target, count in current.items():

                    if target <= source:
                        continue

                    if (source, target) in edges:
                        continue

                    scores[(source, target)] += (
                        BETA ** length * count
                    )

    return dict(scores)


# 4. Sort and save results
def save_results(scores, filename, k):

    ranked = sorted(
        scores.items(),
        key=lambda x: (-x[1], x[0])
    )

    with open(filename, "w") as file:

        file.write("Node1 Node2 Score\n")

        for (u, v), score in ranked[:k]:
            file.write(f"{u} {v} {score:.8f}\n")

    print(filename, "created successfully!")


# 5. Main function
def main():

    folder = Path(__file__).parent

    dataset = folder / "contact-high-school-proj-graph.txt"

    graph, edges = load_graph(dataset)

    print("Nodes:", len(graph))
    print("Edges:", len(edges))

    k = int(input("Enter K value: "))

    if k <= 0:
        print("Enter a positive K value.")
        return

    jc = calculate_jaccard(graph, edges)
    katz = calculate_katz(graph, edges)

    save_results(jc, folder / "Jaccard.txt", k)
    save_results(katz, folder / "Katz.txt", k)

    print("Link Prediction Completed!")


if __name__ == "__main__":
    main()