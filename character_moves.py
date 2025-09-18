from pico2d import *

open_canvas()

boy = load_image('character.png')


def move_top():
    print('Moving top')
    for x in range(0, 750, 5):
        draw_boy(x, 550)
    pass


def move_right():
    print('Moving right')
    for y in range(550, 50, -5):
        draw_boy(750, y)
    pass


def move_bottom():
    print('Moving bottom')
    for x in range(750, 50, -5):
        draw_boy(x, 50)
    pass


def move_left():
    print('Moving left')
    for y in range(50, 550, 5):
        draw_boy(50, y)
    pass


def move_rectangle():
    print('Move Rectangle')
    move_top()
    move_right()
    move_bottom()
    move_left()
    pass


def move_circle():
    print('Move Circle')
    r = 200
    for deg in range(0, 360):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        draw_boy(x, y)
    pass


def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.01)


def move_triangle():
    print('Move Triangle')
    x1, y1 = 400, 550
    x2, y2 = 50, 50
    x3, y3 = 750, 50
    steps = 200

    draw_line(steps, x1, x2, y1, y2)
    draw_line(steps, x2, x3, y2, y3)
    draw_line(steps, x3, x1, y3, y1)

    pass


def draw_line(steps: int, x1: int, x2: int, y1: int, y2: int):
    for i in range(steps + 1):
        n = i / steps
        x = (1 - n) * x1 + n * x2
        y = (1 - n) * y1 + n * y2
        draw_boy(x, y)


while True:
    # move_circle()
    # move_rectangle()
    move_triangle()
    break
    pass

close_canvas()
