import pyxel 
pyxel.init(60,40)

rect_x = 50

def update():

    global rect_x

    if pyxel.btn(pyxel.KEY_RIGHT):
        rect_x += 1

    if pyxel.btn(pyxel.KEY_LEFT):
        rect_x -= 1
    
def draw():
    pyxel.cls(1)

    pyxel.rect(rect_x, 50, 10, 10, 7)

pyxel.run(update,draw)





