# MST Algorithms

Implementations of two classic **Minimum Spanning Tree** algorithms in Python:

- **Kruskal's** — sorts all edges globally by weight and greedily adds edges that don't form a cycle (uses Union-Find)
- **Prim's** — grows the MST from a starting node by repeatedly selecting the lightest edge crossing the frontier (uses a min-heap)

Both algorithms are run against the same weighted graph and their results are compared.

## Requirements

Python 3.9+. No external dependencies.

## Usage

```bash
python mst.py
```

## Example Output

```
Kruskal MST
-----------
  H -- M : 7
  C -- I : 13
  D -- G : 14
  M -- E : 20
  C -- G : 22
  H -- F : 26
  J -- L : 32
  L -- M : 34
  I -- E : 37
  K -- L : 42
  H -- D : 43
  E -- N : 48
  J -- B : 19
  Total weight: 314

Prim MST
--------
  H -- M : 7
  ...
  Total weight: 314

Both algorithms agree: True
```
