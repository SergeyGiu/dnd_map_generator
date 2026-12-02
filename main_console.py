import src.module_initialization as init_modules

import src.generate_menu as generate_menu

from src.utils import *

os.environ['TERM'] = 'dumb'




def menu_settings():
    """Главное меню общих настроек"""
    while True:
        clear_console()  # Windows
        conf = read_conf()
        lang = conf['lang']

        print(conf[lang]['settings'])
        print(f'{Color.YELLOW}0{Color.WHITE}-{conf[lang]["back"]}')
        print(f'{Color.YELLOW}1{Color.WHITE}-{conf[lang]["language_choice"]} ({lang})')
        print(f'{Color.YELLOW}2{Color.WHITE}-{conf[lang]["settings_output"]}')
        print(f'{Color.YELLOW}3{Color.WHITE}-{conf[lang]["map_settings_lb"]}')
        num = input()

        if num == '0' or num == '':
            break
        elif num == '1':
            menu_choice_lang()
        elif num == '2':
            menu_settings_output()
        elif num == '3':
            menu_map_settings()

def menu_settings_output():
    while True:
        clear_console()
        conf = read_conf()
        lang = conf['lang']

        print(f'{conf[lang]["settings_output"]}')
        print(f'0-{conf[lang]["back"]}')
        print(f'1-{conf[lang]["name_module"]} ({conf["module_settings"]["name_module"]})')
        print(f'2-{conf[lang]["name_module_date"]} ({conf["module_settings"]["name_module_date"]})')

        num = input()
        if num == '0' or num == '':
            break
        elif num == '1':
            clear_console()
            print(f'{conf[lang]["name_module"]} ({conf["module_settings"]["name_module"]})')
            new_num = input(f'{conf[lang]["en_new_num"]} ')
            if new_num != "":
                conf['module_settings']['name_module'] = new_num
                write_conf(conf)
        elif num == '2':
            clear_console()
            print(f'{conf[lang]["name_module_date"]} '
                  f'({conf["module_settings"]["name_module_date"]})')
            print(f'0-{conf[lang]["back"]}')
            print(f'1-Yes')
            print(f'2-No')
            num = input()
            if num == '0' or num == '':
                break
            elif num == '1':
                conf['module_settings']['name_module_date'] = 'Yes'
                write_conf(conf)
            elif num == '2':
                conf['module_settings']['name_module_date'] = 'No'
                write_conf(conf)

def menu_choice_lang():
    while True:
        clear_console()  # Windows
        conf = read_conf()
        lang = conf['lang']
        lang_available = conf['lang_available']
        print(f'{conf[lang]["language_choice"]} ({lang})')
        print(f'0-{conf[lang]["back"]}')
        for i in range(len(lang_available)):
            print(f'{i+1}-{lang_available[i]}')
        new_num = input()
        if new_num == '0' or new_num == '':
            break
        else:
            try:
                new_num = int(new_num) - 1
                conf['lang'] = lang_available[new_num]
                write_conf(conf)
                break
            except:
                pass

def menu_map_settings():
    while True:
        clear_console()
        conf = read_conf()
        lang = conf['lang']
        print(f'0-{conf[lang]["back"]}')
        print(f'1-{conf[lang]["map"]["cell_size_px"]} '
              f'({conf["map_settings"]["cell_size_px"]})')
        print(f'2-{conf[lang]["map"]["padding"]} '
              f'({conf["map_settings"]["padding"]})')

        print(f'3-{conf[lang]["texture_pack"]}')

        num = input()

        if num == '0' or num == '':
            break
        elif num == '1':
            clear_console()
            print(f'{conf[lang]["map"]["cell_size_px"]} '
                  f'({conf["map_settings"]["cell_size_px"]})')
            new_num = input(f'{conf[lang]["en_new_num"]} ')
            if new_num != "":
                try:
                    new_num = int(new_num)
                    conf['map_settings']['cell_size_px'] = new_num
                    write_conf(conf)
                except TypeError:
                    pass
        elif num == '2':
            clear_console()
            print(f'{conf[lang]["map"]["cell_size_px"]} '
                  f'({conf["map_settings"]["padding"]})')
            new_num = input(f'{conf[lang]["en_new_num"]} ')
            if new_num != "":
                try:
                    new_num = float(new_num)
                    if new_num > 1: new_num = 1.0
                    conf['map_settings']['padding'] = new_num
                    write_conf(conf)
                except TypeError:
                    pass


if __name__ == '__main__':
    my_os = init_os()
    conf = read_default_conf()
    list_pack = check_texture_pack()
    conf['os'] = my_os
    conf['map_settings']['texture_packs'] = list_pack
    conf['map_settings']['current_texture_pack'] = 'base'
    write_conf(conf)

    while True:
        clear_console()
        conf = read_conf()
        lang = conf['lang']
        print(conf[lang]['menu_main_lb'])
        print(f'{Color.YELLOW}0{Color.WHITE}-{conf[lang]["exit"]}')
        print(f'{Color.YELLOW}1{Color.WHITE}-{conf[lang]["settings"]}')
        print(f'{Color.YELLOW}2{Color.WHITE}-{conf[lang]["generate"]}')
        num = input()

        if num == '0':
            break
        elif num == '1':
            menu_settings()
        elif num == '2':
            generate_menu.menu()

