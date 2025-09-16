import pygame
from constants import *
from player import Player

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    timer = pygame.time.Clock()
    dt = 0

    updatable_group = pygame.sprite.Group()
    drawable_group = pygame.sprite.Group()
    Player.containers = (updatable_group, drawable_group)

    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        updatable_group.update(dt)
        pygame.Surface.fill(screen,(0, 0, 0))
        for drawable in drawable_group:
            drawable.draw(screen)
        pygame.display.flip()
        dt = timer.tick(60) / 1000.0  # Amount of seconds between each loop.


if __name__ == "__main__":
    main()
