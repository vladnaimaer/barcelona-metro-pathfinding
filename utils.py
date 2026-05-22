from SubwayMap import Map
import math

# Infinite cost represented by INF
INF = 9999


def euclidean_dist(x, y):
    x1, y1 = x
    x2, y2 = y
    return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


def read_station_information(filename):
    subway_map = Map()
    with open(filename, 'r', encoding='utf-8') as fileMetro:
        for line in fileMetro:
            information = line.split('\t')
            subway_map.add_station(int(information[0]), information[1], information[2], int(information[3]),
                                   int((information[4].replace('\n', '')).replace(' ', '')))
    return subway_map


def read_information(filename):
    with open(filename, 'r', encoding='utf-8') as fp:
        vel = fp.readlines()
        vel = [i.split('\n')[0] for i in vel]
    vector = [int(v.split(':')[-1]) for v in vel]
    return vector


def read_cost_table(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    adj_matrix = [[float(x) for x in line.split()] for line in lines if line.strip()]
    connections = {}
    for r, row in enumerate(adj_matrix):
        for c, val in enumerate(row):
            if val != 0:
                if r + 1 not in connections:
                    connections[r + 1] = {c + 1: val}
                else:
                    connections[r + 1][c + 1] = val
    return connections


def print_list_of_path(path_list):
    for p in path_list:
        print("Route: {}".format(p.route))


def print_list_of_path_with_cost(path_list):
    for p in path_list:
        print("Route: {}, \t Cost: {}".format(p.route, p.g))
