#!/usr/bin/env python3

from setuptools import setup, find_packages

setup(
    name='recipes_coursework',
    version='1.0.0',
    packages=find_packages("."),
    scripts=['bin/recipes.py'],
    url='https://github.com/mashgrad/recipes_coursework/',
    license='Apache-2.0',
    author='Боровская Мария',
    author_email='mariaborovskaa6447@gmail.com',
    description='Курсовая работа "Работа с рецептами"',
    include_package_data=True,
    package_data={'': []},
    install_requires=[],
)
