

from pico2d import *
import math

open_canvas()

grass=load_image('grass.png')
character=load_image('character.png')

def draw_square():
    x,y=400,90

    while x<790:
        clear_canvas_now()
        grass.draw_now(400,30)
        character.draw_now(x,y)
        x=x+2
        delay(0.02)

    while y<590:
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        y = y + 2
        delay(0.02)

    while x>10:
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x = x - 2
        delay(0.02)

    while y>90:
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        y = y - 2
        delay(0.02)

    while x<400:
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x = x + 2
        delay(0.02)

    x,y=400,90
    return x,y



def draw_circle(star_x, star_y):
    r = 200
    cx = star_x
    cy = star_y + r
    for degree in range(270, 270 - 360, -2):
        clear_canvas_now()
        grass.draw_now(400, 30)
        radian = math.radians(degree)
        x = cx + r * math.cos(radian)
        y = cy + r * math.sin(radian)
        character.draw_now(x, y)
        delay(0.02)


while True:
    end_x, end_y= draw_square()
    draw_circle(end_x,end_y)





close_canvas()
