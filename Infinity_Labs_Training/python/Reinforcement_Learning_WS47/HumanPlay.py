import pygame
from environment import Direction, SnakeGame

class HumanPlay:
    def __init__(self):
        self.direction = Direction.RIGHT

    def get_action(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_UP]:
            self.direction = Direction.UP
        elif keys[pygame.K_DOWN]:
            self.direction = Direction.DOWN
        elif keys[pygame.K_LEFT]:
            self.direction = Direction.LEFT
        elif keys[pygame.K_RIGHT]:
            self.direction = Direction.RIGHT

        return self.direction

def main():
    game = SnakeGame(dim=(32, 24), block_size=41, speed=10)
    agent = HumanPlay()
    done = False
    while not done:
        action = agent.get_action()
        status, done, score = game.play_step(action)
    print("Final score:", score)
    pygame.quit()

if __name__ == "__main__":
    main()