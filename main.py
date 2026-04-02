import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state


pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

while True:
    log_state()
    for event in pygame.event.get():
        pass
    screen.fill((0, 0, 0))
    pygame.display.flip()


def main():
    print("Starting Asteroids with pygame version: " + pygame.version.ver + "\n" + f"Screen width: {SCREEN_WIDTH} " + "\n" + f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
