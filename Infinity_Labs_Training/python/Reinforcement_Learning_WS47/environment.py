import pygame
from enum import Enum
from collections import namedtuple
import random
from pygame import gfxdraw


class Direction:
    RIGHT = 1
    DOWN = 2
    LEFT = 3
    UP = 4


pygame.init()
font = pygame.font.Font('arial.ttf', 25)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREY1 = (220, 220, 220)
GREY2 = (100, 100, 100)
MAGENTA = (201, 20, 140)
CYAN = (0, 158, 225)

Point = namedtuple('Point', 'x, y')


class SnakeGame:
    class Status(Enum):
        NEUTRAL = 1
        COLLISION = 2
        TIME_OUT = 3
        EAT = 4

    def __init__(self, dim=(32, 24), block_size=41, speed=10):
        self.w, self.h = dim

        self.block_size = block_size
        self.speed = speed
        self.surface = pygame.display.set_mode((self.w*block_size, self.h*block_size))
        pygame.display.set_caption('Snake')
        self.clock = pygame.time.Clock()
        self.walls = []
        # self.walls = [
        #     Point(x, y) for y in range(self.h) for x in range(self.w)
        #     if x not in range(1, self.w - 1) or y not in range(1, self.h - 1)
        # ]
        self.reset()

    def reset(self):
        self.direction = Direction.RIGHT
        self.head = Point(self.w//2, self.h//2)
        self.snake = [Point(self.head.x - n, self.head.y) for n in range(3)]
        self.score = 0
        self._place_food()
        self.step = 0

    def _place_food(self):
        x, y = random.randint(0, self.w - 1), random.randint(0, self.h - 1)
        self.food = Point(x, y)
        if self.food in self.snake or self.food in self.walls:
            self._place_food()

    def play_step(self, direction):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
        self._move(direction)
        self.snake.insert(0, self.head)
        self.step += 1

        if self.is_collision():
            return self.Status.COLLISION, (done := True), self.score
        elif self.step > 100 * len(self.snake):
            return self.Status.TIME_OUT, (done := True), self.score

        status = self.Status.NEUTRAL
        if self.head == self.food:
            self.score += 1
            self._place_food()
            self.step = 0
            status = self.Status.EAT
        else:
            self.snake.pop()

        self._update_ui()
        self.clock.tick(self.speed)
        return status, (done := False), self.score

    def is_collision(self, pt=None):
        if pt is None:
            pt = self.head
        return pt in self.snake[1:] or pt in self.walls

    def _draw_block(self, point, color, width=0):
        bs = self.block_size
        x, y = point
        pygame.draw.rect(self.surface, color, pygame.Rect(x*bs, y*bs, bs, bs), width)

    def _get_block_center(self, block):
        bs = self.block_size
        x, y = block
        return x*bs + bs//2, y*bs + bs//2

    def _draw_circle(self, point, radius, color):
        gfxdraw.aacircle(self.surface, *point, radius, color)
        gfxdraw.filled_circle(self.surface, *point, radius, color)

    def _fill_background(self):
        self.surface.fill(WHITE)
        for i in range(self.h):
            for j in range(self.w):
                if i % 2 == j % 2:
                    self._draw_block((j, i), GREY1)

    def _draw_food(self):
        self._draw_circle(self._get_block_center(self.food), self.block_size//2 - 1, MAGENTA)

    def _draw_score(self):
        text = font.render(f"Score: {self.score}", True, BLACK)
        self.surface.blit(text, [0, 0])

    def _draw_snake(self):
        for pt in self.snake:
            self._draw_block(pt, CYAN)
            self._draw_block(pt, (0, 101, 178), width=1)

        bs = self.block_size
        eye_radius = bs // 8
        x, y = self._get_block_center(self.head)
        match self.direction:
            case Direction.RIGHT:
                x += (bs//2 - eye_radius)

                lx = rx = x
                ly = y - (eye_radius*2)
                ry = y + (eye_radius*2)
            case Direction.LEFT:
                x -= (bs//2 - eye_radius)

                lx = rx = x
                ly = y + (eye_radius*2)
                ry = y - (eye_radius*2)
            case Direction.DOWN:
                y += (bs//2 - eye_radius)

                lx = x + (eye_radius * 2)
                rx = x - (eye_radius * 2)
                ly = ry = y
            case Direction.UP:
                y -= (bs//2 - eye_radius)

                lx = x - (eye_radius*2)
                rx = x + (eye_radius*2)
                ly = ry = y
        # pygame.draw.rect(self.surface, BLACK, pygame.Rect(x, y, eye_radius, eye_size))
        self._draw_circle((lx, ly), eye_radius, WHITE)
        self._draw_circle((lx, ly), eye_radius//2, BLACK)
        self._draw_circle((rx, ry), eye_radius, WHITE)
        self._draw_circle((rx, ry), eye_radius//2, BLACK)

    def _draw_walls(self):
        for pt in self.walls:
            self._draw_block(pt, GREY2)

    def _update_ui(self):
        self._fill_background()
        self._draw_snake()
        self._draw_walls()
        self._draw_food()
        self._draw_score()
        pygame.display.flip()

    def _move(self, direction):
        self.direction = direction
        x, y = self.head

        match self.direction:
            case Direction.RIGHT:
                x += 1
            case Direction.LEFT:
                x -= 1
            case Direction.DOWN:
                y += 1
            case Direction.UP:
                y -= 1
        self.head = Point(x%self.w, y%self.h)
