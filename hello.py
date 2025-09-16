from pico2d import *

open_canvas()

img =load_image('character.png')

img.draw_now(400, 300)
delay(2)

close_canvas()