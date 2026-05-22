import os
from SearchAlgorithm import *
from SubwayMap import *
from utils import *


if __name__ == "__main__":
    ROOT_FOLDER = "Barcelona_City/"
    map = read_station_information(os.path.join(ROOT_FOLDER, "Stations.txt"))
    connections = read_cost_table(os.path.join(ROOT_FOLDER, "Time.txt"))
    map.add_connection(connections)
    info_velocity_clean = read_information(os.path.join(ROOT_FOLDER, "InfoVelocity.txt"))
    map.add_velocity(info_velocity_clean)

    print("PATH attributes:")
    sample_path = Path([12, 13])
    print(vars(sample_path))

    coord = [193, 187]
    dist = distance_to_stations(coord, map)
    min_dist = min(dist.values())
    closest = [sid for sid, d in dist.items() if d == min_dist]
    print("\nClosest to", coord, "->", [map.stations[sid]["name"] for sid in closest], min_dist)

    paths = [
        Path([8, 2, 5, 3, 1]),
        Path([8, 2, 5, 3, 6]),
        Path([8, 2, 5, 3, 8]),
        Path([8, 2, 5, 3, 2]),
        Path([8, 2, 5, 3, 7]),
    ]
    print("\nremove_cycles:", [p.route for p in remove_cycles(paths)])

    bfs = breadth_first_search(14, 9, map)
    print("\nBFS 14 -> 9:", bfs.route if bfs else None)

    p = Path([4, 3, 2, 1, 7])
    calculate_cost([p], map, 2)
    print("\nDistance G [4,3,2,1,7]:", p.g)

    hpath = Path([8, 9])
    calculate_heuristics([hpath], map, 13, 1)
    print("\nHeuristic H (time) at [8,9] -> 13:", hpath.h)

    fpath = Path([12, 13, 14, 15])
    calculate_cost([fpath], map, 1)
    calculate_heuristics([fpath], map, 17, 1)
    update_f([fpath])
    print("\nRoute [12,13,14,15] -> 17: G=", fpath.g, "H=", fpath.h, "F=", fpath.f)

    new_paths = [Path([6, 7, 3]), Path([6, 7, 9]), Path([6, 7, 5]), Path([6, 7, 2])]
    for p, g in zip(new_paths, [2.5, 4.5, 2.1, 2.0]):
        p.g = g
    list_of_path = [Path([6, 5, 9]), Path([6, 3]), Path([6, 5, 1, 4]), Path([6, 5, 1, 8])]
    visited = {5: 1.0, 7: 1.5, 3: 4.0, 9: 2.0, 1: 1.1, 4: 3.1, 8: 2.6}
    kept, removed, visited = remove_redundant_paths(new_paths, list_of_path, visited)
    print("\nremove_redundant_paths removed:", [p.route for p in removed])

    astar = Astar(22, 10, map, 3)
    print("\nA* transfers 22 -> 10:", astar.route if astar else None)

    astar_time = Astar(18, 21, map, 1)
    if astar_time:
        print("\nA* time 18 -> 21:", astar_time.route, "G:", astar_time.g)
    else:
        print("\nA* time 18 -> 21: None")
