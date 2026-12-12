from pathlib import Path

folders = [
    "app",
    "app/pages",
    "app/components",
    "app/services",
    "app/database",
    "app/models",
    "tests"
]

files = [
    "app/main.py",
    "app/pages/__init__.py",
    "app/components/__init__.py",
    "app/services/__init__.py",
    "app/database/__init__.py",
    "app/models/__init__.py",
    "tests/__init__.py",
    ".gitignore",
    "README.md"
]

for folder in folders:
    Path(folder).mkdir(parents=True, exist_ok=True)

for file in files:
    Path(file).touch(exist_ok=True)

print("Project structure created successfully!")