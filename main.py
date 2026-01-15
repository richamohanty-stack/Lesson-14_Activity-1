import turtle
turtle.Screen().bgcolor("lightblue")
turtle.Screen().setup(800, 600)
poly=turtle.Turtle()

num_s=6
side_l=90
angle=360/num_s

for i in range (num_s):
    poly.forward(side_l)
    poly.right(angle)

turtle.done()