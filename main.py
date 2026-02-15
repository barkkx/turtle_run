import time
import turtle
import random


COLORS = ['red', 'green', 'blue', 'orange', 'yellow', 'purple', 'pink', 'black', 'violet', 'brown']
WIDTH = 500
HEIGHT = 500


def get_number_of_racers():
    while True:
        racers = int(input('Введите кол-во черепах(2-10) '))
        if 1 < racers < 11:
            print(f'Число черепашек: {racers}')
            return racers
        else:
            print('Ошибка! Введите число от 2 до 10')
            break


def init_turtle():
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title('Черепашьи бега')


def create_turtles(racers):
    turtle_list = []
    spacing = WIDTH // (len(COLORS) + 1)
    color_count = random.sample(COLORS, racers) 
    for number, color in enumerate(color_count, 1):
        racer = turtle.Turtle()
        racer.shape("turtle")
        racer.color(color) 
        racer.left(90)
        racer.penup()
        x = -WIDTH // 2 + number * spacing
        y = -HEIGHT // 2 + 20
        racer.setpos(x, y)
        racer.pendown()
        turtle_list.append(racer)
    return turtle_list


def race(racers):
    turtles = create_turtles(racers)
    while True:
        for racer in turtles:
            distance = random.randrange(1, 20)
            racer.forward(distance)
            x, y = racer.pos()
            if racer.ycor() >= HEIGHT // 2 - 10:
                winner_turtle = racer
                return winner_turtle
            
        time.sleep(0.05)    


def main():
    racers = get_number_of_racers()
    init_turtle()
    winner_turtle = race(racers)
    print(f'Победитель: {winner_turtle.pencolor()}')
    turtle.done()


if __name__ == "__main__":
    main()