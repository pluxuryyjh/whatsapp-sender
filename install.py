import subprocess
import sys

def install_package(package):
    try: 
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"Пакет '{package}' успішно встановлено.")
    except subprocess.CalledProcessError:
        print(f"Помилка при встановленні пакета '{package}'.")

if __name__ == "__main__": 
    install_package("selenium")
