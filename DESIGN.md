# Link Prediction in Social Networks

## 1. Introduction
Link prediction is a technique used to predict missing or future connections between nodes in a network.

This project predicts possible new connections between students using a high-school contact network dataset.

## 2. Dataset
- Dataset: contact-high-school-proj-graph.txt
- Number of nodes: 327
- Number of edges: 5818
- Each line contains three values: Node1, Node2 and Weight.
- Edge weights are ignored, and every edge is treated as 1.
- The graph is undirected.

## 3. Graph Representation
The graph is stored using an adjacency list.

A dictionary is used where each node stores a set of its neighbouring nodes.

Sets prevent duplicate edges and self-loops are ignored.

## 4. Jaccard Coefficient
Jaccard coefficient measures the similarity between two nodes based on their common neighbours.

Formula:

J(u,v) = |Γ(u) ∩ Γ(v)| / |Γ(u) ∪ Γ(v)|

Where:
- Γ(u) represents the neighbours of node u.
- Γ(v) represents the neighbours of node v.
- Intersection represents common neighbours.
- Union represents all distinct neighbours.

Higher scores indicate a stronger possibility of a connection.

## 5. Katz Score
Katz score measures the relationship between two nodes by counting walks of different lengths.

Formula:

Katz(u,v) = Σ β^l × number of walks of length l

Where:
- β = 0.1
- l ranges from 2 to 6.
- Longer walks receive smaller weights.

The program uses dynamic programming to count walks of each length.

## 6. Ranking and Output
- Existing edges are excluded.
- Candidate node pairs are ranked in descending order of their scores.
- The top K predictions are selected.
- Jaccard results are saved in Jaccard.txt.
- Katz results are saved in Katz.txt.

## 7. Conclusion
The project successfully implements link prediction using Jaccard coefficient and Katz score.

It identifies the top possible future connections in the student contact network.