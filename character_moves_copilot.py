from pico2d import *
import math

open_canvas()
character = load_image('character.png')

def move_circle(cx, cy, r, steps=360):
    for degree in range(steps):
        x = cx + r * math.cos(math.radians(degree))
        y = cy + r * math.sin(math.radians(degree))
        clear_canvas()
        character.draw(x, y)
        update_canvas()
        delay(0.01)

def move_rectangle(x1, y1, x2, y2, steps=100):
    # 아래->오른쪽
    for i in range(steps):
        x = x1 + (x2 - x1) * i / steps
        y = y1
        clear_canvas()
        character.draw(x, y)
        update_canvas()
        delay(0.01)
    # 오른쪽->위
    for i in range(steps):
        x = x2
        y = y1 + (y2 - y1) * i / steps
        clear_canvas()
        character.draw(x, y)
        update_canvas()
        delay(0.01)
    # 위->왼쪽
    for i in range(steps):
        x = x2 - (x2 - x1) * i / steps
        y = y2
        clear_canvas()
        character.draw(x, y)
        update_canvas()
        delay(0.01)
    # 왼쪽->아래
    for i in range(steps):
        x = x1
        y = y2 - (y2 - y1) * i / steps
        clear_canvas()
        character.draw(x, y)
        update_canvas()
        delay(0.01)

def move_triangle(ax, ay, bx, by, cx, cy, steps=100):
    # A->B
    for i in range(steps):
        x = ax + (bx - ax) * i / steps
        y = ay + (by - ay) * i / steps
        clear_canvas()
        character.draw(x, y)
        update_canvas()
        delay(0.01)
    # B->C
    for i in range(steps):
        x = bx + (cx - bx) * i / steps
        y = by + (cy - by) * i / steps
        clear_canvas()
        character.draw(x, y)
        update_canvas()
        delay(0.01)
    # C->A
    for i in range(steps):
        x = cx + (ax - cx) * i / steps
        y = cy + (ay - cy) * i / steps
        clear_canvas()
        character.draw(x, y)
        update_canvas()
        delay(0.01)

while True:
    move_circle(400, 300, 200)
    move_rectangle(50, 50, 750, 550)
    move_triangle(400, 550, 50, 50, 750, 50)

close_canvas()