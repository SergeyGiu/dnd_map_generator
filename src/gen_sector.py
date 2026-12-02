import random
from typing import Union, Callable, Any

import src.Sector
import importlib


def add_building(id_scene, cell, points, type_sector, module_name, padding, ruin_lvl=0) -> \
Union[Callable, Any]:
    """Начало и конец серии генераций
    id_scene - id сцены
    points - координаты вершин сектора. За них постройка не выйдет ни на пиксель
    type_sector - Тип сектора (Например простой дом)
    """
    # direct - направление главного выхода в сектор

    directs = ['up', 'down', 'left', 'right']
    direct = random.choice(directs)
    direct = 'up'


    sector = src.Sector.Sector( id_scene=id_scene,
                     points=points,
                     type_sector = type_sector,
                     ruin_lvl = ruin_lvl,
                     cell = cell,
                     module_name = module_name,
                     direct = direct)

    # 1. Формируем полный путь к модулю
    type_sector = 'house_002'
    module_path = f"src.generate_building.{type_sector}.main_gen"
    # 3. Получаем функцию из импортированного модуля
    data = {"sector": sector,
            "padding": padding,
            'x': points[0][0],
            'y': points[0][1]}

    # Я пока не решил как определять координату дома, так что задам жестко
    # 2. Динамически импортируем модуль
    try:
        module = importlib.import_module(module_path)


        start_generate = getattr(module, 'start_generate')

        # 4. Вызываем функцию
        if callable(start_generate):
            info_sector = start_generate(data = data)
            return info_sector
        else:
            print("Функция start_generate не найдена или не является вызываемой")


    except ModuleNotFoundError as e:

        print(f"Модуль {module_path} не найден. Проверьте наличие файла generate_building.py в папке {type_sector}")
        print(f"Детали: {e}")
        # Показываем, какие модули вообще доступны в предполагаемой папке
        try:
            import os
            base_dir = os.path.dirname(
                module_path.replace('.', os.sep)) or '.'
            if os.path.isdir(base_dir):
                files = [f for f in os.listdir(base_dir) if f.endswith('.py')]
                print(f"Доступные .py-файлы в {base_dir}: {files}")
            else:
                print(f"Папка {base_dir} не существует.")
        except Exception:
            pass
        return None
    except AttributeError:
        print(f"В модуле {module_path} нет функции start_generate")

    js_sector = sector.js
    return js_sector