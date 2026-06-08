import turtle
import random
import time

# Game Variables
delay = 0.1
ScoreCard = 0
HighScore = 0
bodies = []

# Create Screen
s1 = turtle.Screen()
s1.title("Snake Game")
s1.bgcolor("light blue")
s1.setup(width=600, height=600)
s1.tracer(0)

# Snake Head
h1 = turtle.Turtle()
h1.shape("circle")
h1.speed(0)
h1.color("red")
h1.fillcolor("green")
h1.penup()
h1.goto(0, 0)
h1.direction = "stop"

# Food
f1 = turtle.Turtle()
f1.speed(0)
f1.shape("square")
f1.color("red")
f1.penup()
f1.goto(280, 280)

# Score Board
sb = turtle.Turtle()
sb.hideturtle()
sb.penup()
sb.goto(-270, 260)
sb.write(
    "Score: 0 | Highest Score: 0",
    font=("Arial", 14, "normal")
)

# Movement Functions
def moveup():
    if h1.direction != "down":
        h1.direction = "up"

def movedown():
    if h1.direction != "up":
        h1.direction = "down"

def moveleft():
    if h1.direction != "right":
        h1.direction = "left"

def moveright():
    if h1.direction != "left":
        h1.direction = "right"

def movestop():
    h1.direction = "stop"

def move():
    if h1.direction == "up":
        h1.sety(h1.ycor() + 20)

    elif h1.direction == "down":
        h1.sety(h1.ycor() - 20)

    elif h1.direction == "left":
        h1.setx(h1.xcor() - 20)

    elif h1.direction == "right":
        h1.setx(h1.xcor() + 20)

# Keyboard Controls
s1.listen()
s1.onkeypress(moveup, "Up")
s1.onkeypress(movedown, "Down")
s1.onkeypress(moveleft, "Left")
s1.onkeypress(moveright, "Right")
s1.onkeypress(movestop, "space")

# Main Game Loop
try:
    while True:
        s1.update()

        # Border Collision (Wrap Around)
        if h1.xcor() > 290:
            h1.setx(-290)

        if h1.xcor() < -290:
            h1.setx(290)

        if h1.ycor() > 290:
            h1.sety(-290)

        if h1.ycor() < -290:
            h1.sety(290)

        # Food Collision
        if h1.distance(f1) < 20:

            x = random.randint(-280, 280)
            y = random.randint(-280, 280)
            f1.goto(x, y)

            # Add Body Part
            b1 = turtle.Turtle()
            b1.speed(0)
            b1.shape("square")
            b1.color("blue")
            b1.penup()
            bodies.append(b1)

            # Update Score
            ScoreCard += 100

            if ScoreCard > HighScore:
                HighScore = ScoreCard

            sb.clear()
            sb.write(f"Score: {ScoreCard} | Highest Score: {HighScore}",font=("Arial", 14, "normal")
            )

            # Increase Speed
            if delay > 0.03:
                delay -= 0.001

        # Move Snake Body
        for index in range(len(bodies) - 1, 0, -1):
            x = bodies[index - 1].xcor()
            y = bodies[index - 1].ycor()
            bodies[index].goto(x, y)

        if len(bodies) > 0:
            bodies[0].goto(h1.xcor(), h1.ycor())

        # Move Head
        move()

        # Body Collision
        for b in bodies:
            if b.distance(h1) < 20:

                time.sleep(1)

                h1.goto(0, 0)
                h1.direction = "stop"

                for segment in bodies:
                    segment.goto(1000, 1000)

                bodies.clear()

                ScoreCard = 0
                delay = 0.1

                sb.clear()
                sb.write(f"Score: {ScoreCard} | Highest Score: {HighScore}",font=("Arial", 14, "normal")
                )

        time.sleep(delay)

except turtle.Terminator:
    print("Game Closed")
