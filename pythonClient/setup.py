import subprocess
import importlib
import sys


def install_dependencies(package):
    try:
        importlib.import_module(package)
        print(f"[importlib] the dependencie '{package}' is alrady installed.")
    except ImportError:
        print(f"[importlib] the dependencie '{package}' is not installed.")
        try:
            if package == 'PIL':
                package = 'pillow'
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"[pip] '{package}': package installed.")

        except subprocess.CalledProcessError as e:
            print(f"[error] couldn't install '{package}', Error: '{e}'")


required = ['requests', 'paho', 'spotipy', 'PIL']

for package in required:
    install_dependencies(package)
