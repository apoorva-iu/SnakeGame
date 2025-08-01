import turtle
import time
import random
import winsound


# Initial settings
delay = 0.13
score = 0
highestscore = 0
bodies = []

# Main screen
main_Screen = turtle.Screen()
main_Screen.title('Snake Game')
main_Screen.bgcolor('green')
main_Screen.setup(width=600, height=600)

# Snake Head
head = turtle.Turtle()
head.speed(0)
head.shape('square')
head.color('white')
head.fillcolor('blue')
head.penup()
head.goto(0, 0)
head.direction = 'stop'

# Food
food = turtle.Turtle()
food.speed(0)
food.shape('circle')
food.color('white')
food.fillcolor('red')
food.penup()
food.goto(0, 100)

# Scoreboard
sb = turtle.Turtle()
sb.speed(0)
sb.color('white')
sb.penup()
sb.hideturtle()
sb.goto(-180, 260)
sb.write(f'Score: {score}  |  Highest: {highestscore}', font=('Arial', 14, 'bold'))

# Game Over text turtle
game_text = turtle.Turtle()
game_text.hideturtle()
game_text.penup()
game_text.color("yellow")

# Movement functions
def moveup():
    if head.direction != 'down':
        head.direction = 'up'

def movedown():
    if head.direction != 'up':
        head.direction = 'down'

def moveleft():
    if head.direction != 'right':
        head.direction = 'left'

def moveright():
    if head.direction != 'left':
        head.direction = 'right'

def movestop():
    head.direction = 'stop'

def move():
    if head.direction == 'up':
        head.sety(head.ycor() + 20)
    elif head.direction == 'down':
        head.sety(head.ycor() - 20)
    elif head.direction == 'left':
        head.setx(head.xcor() - 20)
    elif head.direction == 'right':
        head.setx(head.xcor() + 20)

# Game Over function
def game_over():
    game_text.goto(0, 0)
    game_text.write("GAME OVER", align="center", font=("Arial", 24, "bold"))
    game_text.goto(0, -30)
    game_text.write("Press 'R' to Restart", align="center", font=("Arial", 16, "normal"))
    head.direction = 'stop'
    return True

# Restart game function
def restart_game():
    global score, delay, bodies
    score = 0
    delay = 0.1
    head.goto(0, 0)
    head.direction = 'stop'

    for body in bodies:
        body.hideturtle()
    bodies.clear()

    sb.clear()
    sb.goto(-180, 260)
    sb.write(f'Score: {score}  |  Highest: {highestscore}', font=('Arial', 14, 'bold'))

    game_text.clear()
    main()

# Key bindings
main_Screen.listen()
main_Screen.onkey(moveup, 'Up')
main_Screen.onkey(movedown, 'Down')
main_Screen.onkey(moveleft, 'Left')
main_Screen.onkey(moveright, 'Right')
main_Screen.onkey(movestop, 'space')
main_Screen.onkey(restart_game, 'r')

# Main game logic in function
def main():
    global score, highestscore, delay, bodies
    while True:
        main_Screen.update()

        # Border collision
        if abs(head.xcor()) > 280 or abs(head.ycor()) > 280:
            if game_over():
                break

        # Food collision
        if head.distance(food) < 20:
            winsound.PlaySound(r"C:\Users\Admin\Documents\SnakeGame\crunchy.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)

            x = random.randint(-270, 270)
            y = random.randint(-270, 270)
            food.goto(x, y)

            body = turtle.Turtle()
            body.speed(0)
            body.shape('square')
            body.color('red')
            body.penup()
            bodies.append(body)

            score += 10
            delay = max(0.07, delay - 0.001)

            if score > highestscore:
                highestscore = score

            sb.clear()
            sb.goto(-180, 260)
            sb.write(f'Score: {score}  |  Highest: {highestscore}', font=('Arial', 14, 'bold'))

        # Move the body
        for i in range(len(bodies) - 1, 0, -1):
            x = bodies[i - 1].xcor()
            y = bodies[i - 1].ycor()
            bodies[i].goto(x, y)

        if len(bodies) > 0:
            bodies[0].goto(head.xcor(), head.ycor())

        move()

        # Self-collision
        for body in bodies:
            if body.distance(head) < 20:
                if game_over():
                    return

        time.sleep(delay)

# Start the game
main_Screen.update()
main()
main_Screen.mainloop()
