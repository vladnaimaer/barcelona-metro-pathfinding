import os
from SubwayMap import Path, Map
from utils import read_station_information, read_cost_table, read_information
from SearchAlgorithm import expand, remove_cycles

data_dir = "CityInformation/Lyon_smallCity"
if os.path.isdir(data_dir):
    subway_map = read_station_information(os.path.join(data_dir, "Stations.txt"))
    connections = read_cost_table(os.path.join(data_dir, "Time.txt"))
    subway_map.add_connection(connections)
    info_velocity = read_information(os.path.join(data_dir, "InfoVelocity.txt"))
    subway_map.add_velocity(info_velocity)

    print("Connections from station 7:", subway_map.connections.get(7, {}))

    expanded_paths = expand(Path([13, 12]), subway_map)
    print("expand:", [p.route for p in expanded_paths])

    filtered = remove_cycles(expanded_paths)
    print("remove_cycles:", [p.route for p in filtered])
