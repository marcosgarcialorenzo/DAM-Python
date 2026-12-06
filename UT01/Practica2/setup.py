from setuptools import setup, find_packages

setup(
    name="Practica2MGL",
    version="1.0.0",
    description="Creación de una aplicación de gestión de un catálogo de productos",
    author="Marcos García Lorenzo",
    packages=find_packages(exclude=["tests*"]),
    py_modules=["main", "main_gui"],
    install_requires=["pydantic>=2.0"],
    python_requires=">=3.10",
    entry_points={
        "console_scripts": ["catalogo=main:main"],
        "gui_scripts": ["catalogo-gui=main_gui:main"],
    },
)
