# Napisz prosty skrypt, który:

# Wyświetli wersję Pythona,
# Wypisze ścieżkę do interpretera,
# Pokaże listę wszystkich modułów wbudowanych
# Pokaże listę wszystkich modułów w standardowej bibliotece

import sys
import pkgutil

print("=== Python Version ===")
print("sys.version", sys.version)
print("sys.version.info: ", sys.version_info)
print()

print("=== Interpreter ===")
print("sys.executable", sys.executable)
print()

print("=== Bulit-in Modules ===")
print(sorted(sys.builtin_module_names))
print()

print("=== Standard Modules (stdlib) ===")
print(sorted(sys.stdlib_module_names))
print()
