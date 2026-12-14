from setuptools import setup, find_packages

setup(
    name="dab_valst_project",
    version="0.0.1",
    description="This contains the code in the ./src directory of the project",
    author="Valeria Caras",
    packages=find_packages(where="./src"), # discover all subdirectories under src
    package_dir={"":"./src"},
    install_requires=["setuptools"],
    entry_points={
        "packages":[
            "main=dab_valst_project.main:main"
        ]
    } # used in wheel type job task, no op function 
)
