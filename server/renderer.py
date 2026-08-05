import pygame
import state
WIDTH = 1280
HEIGHT = 720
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

        pygame.draw.circle(screen,(0, 200, 255),(x, y),10)

        pygame.display.flip()

        clock.tick(60)


    pygame.quit()