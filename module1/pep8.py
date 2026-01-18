#this is a sample Python file to demonstrate PEP 8 compliance.
#standard importants ...
import os
import sys
import random
import csv

#third-party imports
#imports from external libraries should be placed here
#import numpy as np

#local imports
#imports from your own modules should be placed here
#from my_module import my_function

#variables should be lowercase with words separated by underscores.
base = 10
altura = 15

def calcular_area(base, altura):
    #this is a docstring in python 
    """
    Calculate the area of a triangle.
    
    :param base: base of the triangule
    :param altura: height of the triangule
    :return: area of the triangule
    """
    return (base * altura) / 2

