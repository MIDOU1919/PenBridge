import pygame
import state
WIDTH = 1280
HEIGHT = 720
PEN_COLOR = (252, 53, 3)
pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("PenBridge")

clock = pygame.time.Clock()


def run():

    running = True

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False


        screen.fill((30, 30, 30))

        x = int(state.latest_packet["x"] * WIDTH)
        y = int(state.latest_packet["y"] * HEIGHT)
        radius = int(5+state.latest_packet["pressure"]*10)

        pygame.draw.circle(screen,PEN_COLOR,(x, y),radius)

        pygame.display.flip()

        clock.tick(60)


    pygame.quit()