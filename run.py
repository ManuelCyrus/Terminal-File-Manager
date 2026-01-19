import os

# Cores ANSI
CYAN = "\033[36m"
YELLOW = "\033[33m"
WHITE = "\033[37m"
RESET = "\033[0m"

# Limpa a tela
def clear():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

# Banner cyrus

def show_header():
    clear()
    print(f"{CYAN}          ______               ")
    print(f"   __    / ____/_  ___________  _____")
    print(f" <(o )  / /   / / / / ___/ / / / ___/")
    print(f"  ( . >/ /___/ /_/ / /  / /_/ (__  ) ")
    print(f"   `--- \____/\__, /_/   \__,_/____/  ")
    print(f"            /____/                   {RESET}")
    print(f"{YELLOW}          > Terminal Interface v1.0{RESET}\n")
    
    print(f"{CYAN}  ◢◤ {YELLOW}FILES MANAGEMENT SYSTEM {CYAN}◢◤{RESET}")
    print(f"{CYAN}  ──────────────────────────────────────────{RESET}")
    print(f"{WHITE}     C o n t r o l  &  A n a l y s i s{RESET}")
    print(f"{CYAN}  ──────────────────────────────────────────{RESET}\n")

#Show menu commands
def show_menu():
    show_header()
    print(f"{YELLOW}Available Commands:{RESET}")
    print(f"{YELLOW}1. create <filename>{RESET}")
    print(f"{YELLOW}2. read <filename>{RESET}")
    print(f"{YELLOW}3. update <filename> <content>{RESET}")
    print(f"{YELLOW}4. delete <filename>{RESET}")
    print(f"{YELLOW}5. To list, use ls{RESET}")
    print(f"{YELLOW}6. exit{RESET}\n")
    print

#call the menu
show_menu()

def list_files():
    files = os.listdir('.')
    print(f"{YELLOW}Files in current directory:{RESET}")
    for file in files:
        print(f"{file}",end=' ')



while True:
    
    command = input(f"{CYAN}cyrus@terminal:{WHITE}$ {RESET}").strip()
    if command == "exit":
        print(f"{YELLOW}Exiting...{RESET}")
        break
    if command == "ls":
        list_files()
        print("")
        

