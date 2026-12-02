from scipy.optimize import direct

import src.add_wall
import src.add_tile
try:
    from src.utils import Color
except ModuleNotFoundError:
    exit("Не удалось импортировать from src.utils import Color (main_gen)")

class Build:
    def __init__(self, direct, cell, coord, anchor = 'nw'):
        """Базовый вариант.
        Параметры дома:
            Ширина 10 клеток, 6 клеток.
            Координата двери x=7,y=6
            """
        self.width = 10
        self.height = 6

        self.shape = {
            'a': (0, 0), 'a1': (0, 2), 'k1': (0, 3), 'k': (0, 6),
            'k2': (2, 6), 'k3': (3, 6),
            'b': (5, 0), 's': (5, 2), 's2': (5, 4),
            'f1': (5, 5), 'f': (5, 6),
            's1': (6, 2), 'f2': (6, 6),
            'e1': (7, 2), 'g2': (7, 6),
            'c': (8, 0), 'e': (8, 2), 'e2': (8, 3),
            'g1': (8, 4), 'g': (8, 6),
            'h': (10, 0), 'z': (10, 6),
        }
        # Полы
        self.shape_floor = [{"points":['a','h','z','k'], 'elevation':0}]

        # Стены, окна, двери: (куда, откуда, куда)
        self.edges = [
            ('walls', 'a', 'a1'),
            ('windows', 'a1', 'k1'),
            ('walls', 'k1', 'k'),
            ('walls', 'a', 'b'),
            ('walls', 'k', 'k2'),
            ('windows', 'k2', 'k3'),
            ('walls', 'k3', 'f'),
            ('walls', 'b', 's'),
            ('walls', 's', 's2'),
            ('doors', 's2', 'f1'),
            ('walls', 'f1', 'f'),
            ('walls', 'b', 'c'),
            ('walls', 's', 's1'),
            ('walls', 'f', 'f2'),
            ('doors', 's1', 'e1'),
            ('doors', 'f2', 'g2'),
            ('walls', 'e1', 'e'),
            ('walls', 'g2', 'g'),
            ('walls', 'c', 'e'),
            ('walls', 'e', 'e2'),
            ('doors', 'e2', 'g1'),
            ('walls', 'g1', 'g'),
            ('walls', 'c', 'h'),
            ('walls', 'g', 'z'),
            ('walls', 'h', 'z'),
        ]

        self.delta = None
        self.direct = direct
        self.anchor = anchor
        self.walls = []
        self.windows = []
        self.doors = []
        self.floors = []
        self.cell = cell
        self.coord = coord
        self.create_build()

    def get_walls(self):
        return self.walls

    def get_windows(self):
        return self.windows

    def get_doors(self):
        return self.doors

    def get_floors(self):
        return self.floors

    def create_build(self):
        """Строить дом с дверью вниз
        Параметры дома:
            Ширина 10 клеток, 6 клеток.
            Координата двери x=7,y=6
        Даже если дом не квадратный, его нужно обернуть в квадрат
            """

        if self.anchor == 'nw':
            self.delta = [0, 0]
        elif self.anchor == 'ne':
            self.delta = [-self.cell * self.width, 0]
        elif self.anchor == 'sw':
            self.delta = [0, -self.cell * self.height]
        elif self.anchor == 'se':
            self.delta = [-self.cell * self.width, -self.cell * self.height]
        elif self.anchor == 'd1':
            self.delta = [-self.cell * self.width - 7, -self.cell * self.height]
        elif self.anchor == 'c':
            self.delta = [-self.cell * self.width // 2, -self.cell * self.height // 2]



        bx = self.coord[0] + self.delta[0]
        by = self.coord[1] + self.delta[1]
        c = self.cell

        # Поворот смещения из 'down' в нужную сторону
        def rotate(dx_local, dy_local, width_local, height_local):
            if self.direct == 'down':
                return dx_local, dy_local
            elif self.direct == 'up':
                return width_local - dx_local, height_local - dy_local
            elif self.direct == 'left':
                return height_local - dy_local, dx_local
            else:  # right
                return dy_local, width_local - dx_local

        # Считаем координаты
        p = {}
        for name, (dx, dy) in self.shape.items():
            ox, oy = rotate(dx_local = dx, dy_local= dy,
                            width_local = self.width, height_local = self.height)
            p[name] = [bx + c * ox, by + c * oy]

        targets = {
            'walls': self.walls,
            'windows': self.windows,
            'doors': self.doors,
        }
        for category, n1, n2 in self.edges:
            targets[category].append([p[n1], p[n2]])

        # Пол
        for i in range(len(self.shape_floor)):
            polygon_floor = []
            for j in range(len(self.shape_floor[i]['points'])):
                polygon_floor.append(p[self.shape_floor[i]["points"][j]])
            self.floors.append({"polygon": polygon_floor, "elevation": self.shape_floor[i]['elevation']})

        '''polygon_floor = [p['a'], p['h'], p['z'], p['k']]
        self.floors.append({"polygon": polygon_floor, "elevation": 0})'''


def start_generate(data):
    """Строит дом тип house_002"""

    # Проверка входных данных
    biome = data.get('biome')
    sector = data['sector']
    id_scene = sector.id_scene
    cell = sector.cell
    module_name = sector.module_name
    type_sector = sector.type_sector
    anchor = data.get('anchor', 'nw')
    direct = sector.direct
    coord = [data['x'], data['y']]
    print(f"{Color.YELLOW}Входные данные : {type_sector}")
    print(f"--->id сцены:", id_scene)
    print(f'--->Имя модуля:', module_name)
    print(f'--->Размер ячейки:', cell)
    print(f"--->Направление дома", direct)
    print(f'--->⚓Привязка к якорю:', anchor)
    print(f'--->Координата дома {data["x"]}:{data["y"]}')
    light = []  # Массив источников света
    tiles = []  # Массив тайлов
    walls = []
    holes = []  # Массив полигонов, которые заняли пространство(дял вырезания)

    build = Build(direct='right',cell=cell,
                  coord= coord,
                  anchor = anchor)

    # Стены
    walls_raw = build.get_walls()
    texture_path = src.add_wall.get_texture_wall(type_texture='wood')
    for i in range(len(walls_raw)):
        js_wall, js_tile = src.add_wall.add_wall(wall=walls_raw[i],
                          id_scene=id_scene,
                          elevation=0,
                          module_name=module_name,
                          path_to_texture=texture_path)
        tiles.append(js_tile)
        walls.append(js_wall)

    # Окна
    windows_raw = build.get_windows()
    for i in range(len(windows_raw)):
        js_wall, js_tile = src.add_wall.add_window(wall=windows_raw[i],
                                                   module_name=module_name,
                                                   cell=cell,
                                                   id_scene=id_scene,
                                                   type_texture='simple',
                                                   elevation=0)
        tiles.append(js_tile)
        walls.append(js_wall)

    # Двери
    doors_raw = build.get_doors()
    for i in range(len(doors_raw)):
        js_wall, js_tile = src.add_wall.add_door(wall=doors_raw[i],
                                                 id_scene=id_scene,
                                                 module_name=module_name,
                                                 type_texture='wood',
                                                 type_door='single',
                                                 elevation=0,
                                                 cell=cell)
        tiles.append(js_tile)
        walls.append(js_wall)

    # Полы
    floors_raw = build.get_floors()
    for i in range(len(floors_raw)):
        js_tile = src.add_tile.add_floor(polygon=floors_raw[i]['polygon'],
                               walls=walls,
                               elevation=floors_raw[i]['elevation'],
                               cell=cell,
                               module_name=module_name,
                               id_scene=id_scene)
        tiles.append(js_tile)

    out = {"walls": walls, 'tiles': tiles, "holes": holes}
    return out