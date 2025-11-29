import turtle
turtle.Screen().bgcolor("yellow")
turtle.Screen().setup(300,400)
polygon=turtle.Turtle()
n=6
s=70
a=360/n
for i in range(n):
    polygon.forward(s)
    polygon.right(a)
turtle.done()