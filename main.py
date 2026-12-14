from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()
screen.screensize(200, 200)

def move_forwards():
    tim.forward(20)

def move_back():
    tim.backward(20)

def turn_left():
    tim.left(20)

def turn_right():
    tim.right(20)

def clear():
    screen.reset()

screen.listen()

commands = {
    'w': move_forwards,
    's': move_back,
    'a': turn_left,
    'd': turn_right,
    'c': clear,
}

for key, value in commands.items():
    commands[key]()

screen.onkey(key='w', fun=move_forwards)
screen.onkey(key='s', fun=move_back)
screen.onkey(key='a', fun=turn_left)
screen.onkey( key='d', fun=turn_right)
screen.onkey(key='c', fun=clear)

screen.exitonclick()