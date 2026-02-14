import os
import sys
import time
import random
import platform

def get_desktop_path():
    if platform.system() == "Windows":
        return os.path.join(os.environ['USERPROFILE'], 'Desktop')
    else:
        if os.path.exists('/sdcard'):
            return '/sdcard'
        return os.path.join(os.path.expanduser('~'), 'Desktop')

def print_with_effect(text, duration_seconds):
    chars = list(text)
    delay = duration_seconds / len(chars) if chars else 0
    for char in chars:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def generate_filename():
    parts = ['Lag']
    for _ in range(5):
        group = ''.join(str(random.randint(1, 9)) for _ in range(4))
        parts.append(group)
    return '_'.join(parts) + '.txt'

def generate_content():
    base_text = "Привет, я Албанский вирус, так как в моей стране не очень хорошие материалы я слаб, можешь пожалуйста разослать меня всем друзьям по почте сам и удалить важные системные файлы сам?"
    x_count = random.randint(1, 30)
    return base_text + 'X' * x_count

def print_ascii_art():
    ascii_art = """
⢀⣴⠶⠿⠟⠛⠻⠛⠳⠶⣄⡀⠀⠀⠀⠀⠀⠀ 
⠀⠀⣠⣶⣿⣿⣿⣶⣖⠶⢶⣤⡀⠀⠈⢿⣆⠀⠀⠀⠀⠀ 
⢀⣴⣿⠋⠉⠉⠀⠀⠈⠉⠛⠿⢿⣷⡀⠀⠈⢷⡀⠀⠀⠀ 
⡾⠉⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⢦⡀⠘⣷⡀⠀⠀ 
⣷⢰⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢳⡀⢸⡇⠀⠀ 
⢻⡜⡄⠀⢀⣀⣤⣶⣶⡄⣴⣾⣿⣛⣓⠀⠀⣧⢸⣇⠀⠀ 
⢈⣧⣧⠀⢩⠞⠿⠿⠻⠀⠘⠙⠃⠛⠛⠓⠀⣿⣻⠿⣷⠀ 
⢸⡵⣿⠀⠀⠀⠀⠀⠀⠀⠀⠠⡀⠀⠀⠀⠀⠀⢻⣇⡟⠀ 
⠘⢧⣿⡀⠀⠀⠀⠀⢧⣤⣤⣶⣗⠀⠀⠀⠀⠀⠜⣽⠁⠀ 
⠀⠈⢿⣧⠀⠀⠀⠀⣿⣿⣿⣿⣿⣀⠀⠀⠀⢠⡟⠁⠀⠀ 
⠀⠀⠀⠘⣇⠀⠀⠰⠋⠉⠙⠂⠀⠉⠀⠀⠀⣼⡅⠀⠀⠀ 
⠀⠀⠀⠀⠹⣦⡀⠀⠀⠀⠉⠉⠁⠀⠀⠀⣠⠏⢻⣤⡀⠀ 
⠀⠀⠀⠀⠀⢹⡷⢦⣄⣀⣀⣀⣀⣤⣴⡾⠃⠀⠘⡿⠙⢶ 
⠀⠀⠀⠀⠀⢨⡷⣤⡀⠈⠉⠉⢁⡴⠋⠀⠀⠀⣸⠃⠀⠀
"""
    print(ascii_art)

def main():
    target_path = get_desktop_path()
    
    clear_screen()
    print_with_effect("Привет, ты запустил самый мощный софт для сноса во всем СНГ!", 4)
    time.sleep(3)
    clear_screen()
    
    print("Шучу нет -: )")
    time.sleep(3)
    clear_screen()
    
    print("Процесс загрузки системы бесполезными файлами для торможения, пожалуйста подождите")
    
    for i in range(100):
        filename = generate_filename()
        filepath = os.path.join(target_path, filename)
        content = generate_content()
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Sucesfull ! File {filename} create !")
        except:
            print(f"Error creating file {filename}")
    
    clear_screen()
    print("\nудаление всех системных файлов, пожалуйста подождите")
    time.sleep(3)
    clear_screen()
    print_ascii_art()
    time.sleep(5)

if __name__ == "__main__":
    main()