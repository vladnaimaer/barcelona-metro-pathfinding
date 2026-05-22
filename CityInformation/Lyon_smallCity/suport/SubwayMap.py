class Map:
    """Stores stations, connections, and line velocities."""

    def __init__(self):
        self.stations = {}
        self.connections = {}
        self.velocity = {}

    def add_station(self, id, name, line, x, y):
        self.stations[id] = {'name': name, 'line': int(line), 'x': x, 'y': y}

    def add_connection(self, connections):
        self.connections = connections

    def combine_dicts(self):
        for k, v in self.stations.items():
            v.update({'velocity': self.velocity[v['line']]})

    def add_velocity(self, velocity):
        self.velocity = {ix + 1: v for ix, v in enumerate(velocity)}
        self.combine_dicts()


class Path:
    """Route through the network with costs g, h, and f."""

    def __init__(self, route):
        if type(route) is list:
            self.route = route
        else:
            self.route = [route]

        self.head = self.route[0]
        self.last = self.route[-1]
        if len(self.route) >= 2:
            self.penultimate = self.route[-2]
        self.g = 0
        self.h = 0
        self.f = 0

    def __eq__(self, other):
        if other is not None:
            return self.route == other.route

    def update_h(self, h):
        self.h = h

    def update_g(self, g):
        self.g += g

    def update_f(self):
        self.f = self.g + self.h

    def add_route(self, children):
        self.route.append(children)
        self.penultimate = self.route[-2]
        self.last = self.route[-1]
