import os

folders = [
    "modules",
    "data",
    "outputs"
]

for f in folders:
    os.makedirs(f, exist_ok=True)

print("Project structure created!")