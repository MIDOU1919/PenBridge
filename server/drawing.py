strokes = []
current_stroke = []
last_point = None


def add_point(x, y, pressure):
    current_stroke.append((x, y, pressure))

def finish_stroke():
    global current_stroke, last_point

    if current_stroke:
        strokes.append(current_stroke)
        current_stroke = []

    last_point = None


def draw(screen):
    import pygame

    for stroke in strokes:

        for i in range(len(stroke)-1):

            x1, y1, p1 = stroke[i]
            x2, y2, p2 = stroke[i+1]

            width = int(2 + p2)

            pygame.draw.line(screen,(255,255,255),(x1,y1),(x2,y2),width)

    for i in range(len(current_stroke) - 1):
        x1, y1, p1 = current_stroke[i]
        x2, y2, p2 = current_stroke[i + 1]

        width = int(2 + p2)

        pygame.draw.line(screen,(255, 255, 255),(x1, y1),(x2, y2),width)

def clear():
    strokes.clear()
    current_stroke.clear()