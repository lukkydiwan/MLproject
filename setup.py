from setuptools import setup, find_packages

def get_requirements(file_path):
    with open(file_path, 'r') as file:
        requirements = file.readlines()
    return [req.strip() for req in requirements if req.strip() and not req.startswith(('#' , '-'))]

setup( 
    name='Mlproject',
    version='0.1.0',
    author='Lakshya Singh',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
    
    )