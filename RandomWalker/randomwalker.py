from turtle import *
from random import *

i = 1000

while i != 0: 
    x = randint(1,4)
    if x == 1: 
        forward(5)
        color("blue")
    if x == 2:
        backward(5)
        color("black")
    if x == 3:
        left(5)
        color("red")
    if x == 4:
        right(5)
        color("green") 


done()