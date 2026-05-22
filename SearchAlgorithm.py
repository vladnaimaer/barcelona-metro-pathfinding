from SubwayMap import *
from SubwayMap import Path
from utils import *

data_dir = "CityInformation/Lyon_smallCity"


def expand(path, map):
    last = path.last
    connections = list(map.connections.get(last, {}).keys())
    new_paths = []
    for connection in connections:
        new_paths.append(Path(path.route + [connection]))
    return new_paths


def remove_cycles(path_list):
    no_cycles = []
    for path in path_list:
        seen = set()
        has_cycle = False
        for station in path.route:
            if station in seen:
                has_cycle = True
                break
            seen.add(station)
        if not has_cycle:
            no_cycles.append(path)
    return no_cycles


def insert_depth_first_search(expand_paths, list_of_path):
    return expand_paths + list_of_path


def depth_first_search(origin_id, destination_id, map):
    list_of_path = [Path(origin_id)]
    while list_of_path:
        current = list_of_path[0]
        list_of_path = list_of_path[1:]
        if current.last == destination_id:
            return current
        expanded = expand(current, map)
        expanded = remove_cycles(expanded)
        list_of_path = insert_depth_first_search(expanded, list_of_path)
    return None


def insert_breadth_first_search(expand_paths, list_of_path):
    return list_of_path + expand_paths


def breadth_first_search(origin_id, destination_id, map):
    list_of_path = [Path(origin_id)]
    while list_of_path:
        current = list_of_path[0]
        list_of_path = list_of_path[1:]
        if current.last == destination_id:
            return current
        expanded = expand(current, map)
        expanded = remove_cycles(expanded)
        list_of_path = insert_breadth_first_search(expanded, list_of_path)
    return None


def _edge_cost(map, from_id, to_id, type_preference):
    if type_preference == 0:
        return 1
    elif type_preference == 1:
        return map.connections[from_id][to_id]
    elif type_preference == 2:
        time_edge = map.connections[from_id][to_id]
        vel = map.stations[from_id]['velocity']
        return time_edge * vel
    elif type_preference == 3:
        line_from = map.stations[from_id]['line']
        line_to = map.stations[to_id]['line']
        return 1 if line_from != line_to else 0
    else:
        return 0


def calculate_cost(expand_paths, map, type_preference=0):
    for path in expand_paths:
        path.g = 0
        for i in range(1, len(path.route)):
            path.g += _edge_cost(map, path.route[i - 1], path.route[i], type_preference)
    return expand_paths


def insert_cost(expand_paths, list_of_path):
    new_list = list_of_path + expand_paths
    new_list.sort(key=lambda p: p.g)
    return new_list


def uniform_cost_search(origin_id, destination_id, map, type_preference=0):
    list_of_path = [Path(origin_id)]

    while list_of_path:
        current = list_of_path[0]
        list_of_path = list_of_path[1:]

        if current.last == destination_id:
            return current

        expanded = expand(current, map)
        expanded = remove_cycles(expanded)
        expanded = calculate_cost(expanded, map, type_preference)
        list_of_path = insert_cost(expanded, list_of_path)

    return None


def calculate_heuristics(expand_paths, map, destination_id, type_preference=0):
    for path in expand_paths:
        last = path.last

        if type_preference == 0:
            if last == destination_id:
                h = 0
            else:
                h = 1

        elif type_preference == 1:
            x1 = map.stations[last]['x']
            y1 = map.stations[last]['y']
            x2 = map.stations[destination_id]['x']
            y2 = map.stations[destination_id]['y']
            dist = euclidean_dist((x1, y1), (x2, y2))
            v_max = max(map.velocity.values())
            h = dist / v_max

        elif type_preference == 2:
            x1 = map.stations[last]['x']
            y1 = map.stations[last]['y']
            x2 = map.stations[destination_id]['x']
            y2 = map.stations[destination_id]['y']
            h = euclidean_dist((x1, y1), (x2, y2))

        elif type_preference == 3:
            line_last = map.stations[last]['line']
            line_dest = map.stations[destination_id]['line']
            if line_last == line_dest:
                h = 0
            else:
                h = 1

        else:
            h = 0

        path.update_h(h)

    return expand_paths


def update_f(expand_paths):
    for path in expand_paths:
        path.update_f()
    return expand_paths


def remove_redundant_paths(expand_paths, list_of_path, visited_stations_cost):
    new_paths = []
    for p in expand_paths:
        if p.last not in visited_stations_cost or p.g < visited_stations_cost[p.last]:
            new_paths.append(p)
            visited_stations_cost[p.last] = p.g

    list_of_path_removed = [
        p for p in list_of_path
        if p.last in visited_stations_cost and visited_stations_cost[p.last] < p.g
    ]

    return new_paths, list_of_path_removed, visited_stations_cost


def insert_cost_f(expand_paths, list_of_path):
    new_list = list_of_path + expand_paths
    new_list.sort(key=lambda p: p.f)
    return new_list


def distance_to_stations(coord, map):
    result = {}
    for station_id, info in map.stations.items():
        x, y = info['x'], info['y']
        result[station_id] = euclidean_dist(coord, (x, y))

    return dict(sorted(result.items(), key=lambda x: (x[1], x[0])))


def Astar(origin_id, destination_id, map, type_preference=0):
    list_of_path = [Path(origin_id)]
    visited_stations_cost = {origin_id: 0}

    while list_of_path:
        current = list_of_path[0]
        list_of_path = list_of_path[1:]

        if current.last == destination_id:
            return current

        expanded = expand(current, map)
        expanded = remove_cycles(expanded)
        expanded = calculate_cost(expanded, map, type_preference)
        expanded = calculate_heuristics(expanded, map, destination_id, type_preference)
        expanded = update_f(expanded)

        new_paths, list_of_path_removed, visited_stations_cost = remove_redundant_paths(
            expanded, list_of_path, visited_stations_cost
        )
        list_of_path = [p for p in list_of_path if p not in list_of_path_removed]
        list_of_path = insert_cost_f(new_paths, list_of_path)

    return None


def Astar_improved(origin_coord, destination_coord, map):
    walking_speed = 5.0

    direct_time = euclidean_dist(origin_coord, destination_coord) / walking_speed
    best_path = Path([0, -1])
    best_path.g = direct_time
    best_path.h = 0
    best_path.f = direct_time

    dist_from_origin = distance_to_stations(origin_coord, map)
    dist_to_dest = distance_to_stations(destination_coord, map)

    for s in map.stations.keys():
        for t in map.stations.keys():
            start_time = dist_from_origin[s] / walking_speed
            end_time = dist_to_dest[t] / walking_speed

            subway_path = Astar(s, t, map, 1)
            if subway_path is None:
                continue

            total_time = start_time + subway_path.f + end_time

            if total_time < best_path.f:
                route = [0] + subway_path.route + [-1]
                new_path = Path(route)
                new_path.g = total_time
                new_path.h = 0
                new_path.f = total_time
                best_path = new_path

    return best_path
