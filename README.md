# barcelona-metro-pathfinding
# Subway Pathfinding

Python project that finds routes on a subway network using classic search algorithms. Stations, connections, and travel costs are loaded from map data files.

## Features

- Graph representation of stations and connections
- Path expansion, cycle removal, and cost/heuristic calculation
- Search algorithms: DFS, BFS, Uniform Cost Search, A*
- A* variant with walking segments between coordinates and stations
- Multiple cost criteria: adjacency, time, distance, line transfers

## Project structure

```
├── SearchAlgorithm.py   # Search algorithms and pathfinding logic
├── SubwayMap.py         # Map and Path classes
├── utils.py             # Load station data and cost tables
├── TestCases.py         # Unit tests (Lyon small city)
├── demo.py      # Example queries on Barcelona map
├── try_path.py          # Quick demo of expand / remove_cycles
├── Barcelona_City/      # Barcelona station data
└── CityInformation/     # Additional city maps (e.g. Lyon)
```

## Requirements

- Python 3

No external packages are required for the main scripts.

## Run

From the project folder:

```bash
python3 answers_exam.py
```

Run tests (uses the Lyon dataset):

```bash
python3 -m unittest TestCases.py
```

Quick demo:

```bash
python3 try_path.py
```

## Map data

Each city folder contains:

- `Stations.txt` — station id, name, line, coordinates
- `Time.txt` — travel times between connected stations
- `InfoVelocity.txt` — line velocities (for distance cost)

## Cost types

| Value | Criterion        |
|------:|------------------|
| 0     | Adjacency (hops) |
| 1     | Time             |
| 2     | Distance         |
| 3     | Line transfers   |

Pass the value as `type_preference` to UCS and A* functions.
