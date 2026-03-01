import sys
from pathlib import Path
from colorama import Fore, Style, init


def print_structure(path: Path, indent: str = ""):
    for item in sorted(path.iterdir()):
        if item.is_dir():
            print(indent + Fore.BLUE + f"{item.name}" + Style.RESET_ALL)
            print_structure(item, indent + "    ")
        else:
            print(indent + Fore.GREEN + f"{item.name}" + Style.RESET_ALL)


def main():
    init(autoreset=True)

    if len(sys.argv) != 2:
        print(Fore.RED + "Використання: python task3.py /шлях/до/директорії")
        return

    dir_path = Path(sys.argv[1])

    if not dir_path.exists():
        print(Fore.RED + "Шлях не існує.")
        return

    if not dir_path.is_dir():
        print(Fore.RED + "Це не директорія.")
        return

    print(Fore.MAGENTA + f"{dir_path.name}" + Style.RESET_ALL)
    print_structure(dir_path)


if __name__ == "__main__":
    main()