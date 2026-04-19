import math
import sys

import pygame
from pygame.locals import DOUBLEBUF, K_DOWN, K_ESCAPE, K_LEFT, K_RIGHT, K_UP, OPENGL, QUIT
from OpenGL.GL import (
    GL_COLOR_BUFFER_BIT,
    GL_DEPTH_BUFFER_BIT,
    GL_DEPTH_TEST,
    GL_LINES,
    GL_QUADS,
    glBegin,
    glClear,
    glClearColor,
    glColor3f,
    glEnable,
    glEnd,
    glLoadIdentity,
    glMatrixMode,
    glVertex3f,
)
from OpenGL.GLU import gluLookAt, gluPerspective


MAZE_MAP = [
    "111111111111",
    "100000000001",
    "101111011101",
    "101000010001",
    "101011110101",
    "101010000101",
    "101011011101",
    "100000010001",
    "111111111111",
]

CELL_SIZE = 2.0
WALL_HEIGHT = 2.5
MOVE_SPEED = 0.10
TURN_SPEED = 2.2


class Camera:
    def __init__(self) -> None:
        self.x = CELL_SIZE * 1.5
        self.y = 0.8
        self.z = CELL_SIZE * 1.5
        self.yaw = 0.0

    def move(self, step: float) -> None:
        rad = math.radians(self.yaw)
        dx = math.sin(rad) * step
        dz = -math.cos(rad) * step
        nx = self.x + dx
        nz = self.z + dz

        if not is_wall(nx, nz):
            self.x = nx
            self.z = nz

    def rotate(self, delta_yaw: float) -> None:
        self.yaw = (self.yaw + delta_yaw) % 360


def is_wall(world_x: float, world_z: float) -> bool:
    col = int(world_x // CELL_SIZE)
    row = int(world_z // CELL_SIZE)
    if row < 0 or row >= len(MAZE_MAP):
        return True
    if col < 0 or col >= len(MAZE_MAP[0]):
        return True
    return MAZE_MAP[row][col] == "1"


def draw_floor() -> None:
    width = len(MAZE_MAP[0]) * CELL_SIZE
    depth = len(MAZE_MAP) * CELL_SIZE

    glColor3f(0.18, 0.18, 0.18)
    glBegin(GL_QUADS)
    glVertex3f(0, 0, 0)
    glVertex3f(width, 0, 0)
    glVertex3f(width, 0, depth)
    glVertex3f(0, 0, depth)
    glEnd()

    glColor3f(0.28, 0.28, 0.28)
    glBegin(GL_LINES)
    for x in range(len(MAZE_MAP[0]) + 1):
        xx = x * CELL_SIZE
        glVertex3f(xx, 0.001, 0)
        glVertex3f(xx, 0.001, depth)
    for z in range(len(MAZE_MAP) + 1):
        zz = z * CELL_SIZE
        glVertex3f(0, 0.001, zz)
        glVertex3f(width, 0.001, zz)
    glEnd()


def draw_wall(x: float, z: float) -> None:
    x2 = x + CELL_SIZE
    z2 = z + CELL_SIZE
    y = WALL_HEIGHT

    glColor3f(0.3, 0.65, 0.95)
    glBegin(GL_QUADS)
    # Front
    glVertex3f(x, 0, z)
    glVertex3f(x2, 0, z)
    glVertex3f(x2, y, z)
    glVertex3f(x, y, z)
    # Back
    glVertex3f(x, 0, z2)
    glVertex3f(x2, 0, z2)
    glVertex3f(x2, y, z2)
    glVertex3f(x, y, z2)
    # Left
    glVertex3f(x, 0, z)
    glVertex3f(x, 0, z2)
    glVertex3f(x, y, z2)
    glVertex3f(x, y, z)
    # Right
    glVertex3f(x2, 0, z)
    glVertex3f(x2, 0, z2)
    glVertex3f(x2, y, z2)
    glVertex3f(x2, y, z)
    # Top
    glVertex3f(x, y, z)
    glVertex3f(x2, y, z)
    glVertex3f(x2, y, z2)
    glVertex3f(x, y, z2)
    glEnd()


def draw_maze() -> None:
    draw_floor()
    for r, row in enumerate(MAZE_MAP):
        for c, cell in enumerate(row):
            if cell == "1":
                draw_wall(c * CELL_SIZE, r * CELL_SIZE)


def setup_scene(screen_width: int, screen_height: int) -> None:
    glEnable(GL_DEPTH_TEST)
    glClearColor(0.05, 0.05, 0.08, 1.0)
    glMatrixMode(5889)  # GL_PROJECTION
    gluPerspective(70, (screen_width / screen_height), 0.1, 100.0)
    glMatrixMode(5888)  # GL_MODELVIEW


def main() -> None:
    pygame.init()
    screen_size = (1100, 700)
    pygame.display.set_mode(screen_size, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("OpenGL 3D Maze")

    setup_scene(*screen_size)
    camera = Camera()
    clock = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN and event.key == K_ESCAPE:
                pygame.quit()
                return

        keys = pygame.key.get_pressed()
        if keys[K_UP]:
            camera.move(MOVE_SPEED)
        if keys[K_DOWN]:
            camera.move(-MOVE_SPEED)
        if keys[K_LEFT]:
            camera.rotate(-TURN_SPEED)
        if keys[K_RIGHT]:
            camera.rotate(TURN_SPEED)

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()

        look_x = camera.x + math.sin(math.radians(camera.yaw))
        look_z = camera.z - math.cos(math.radians(camera.yaw))
        gluLookAt(
            camera.x,
            camera.y,
            camera.z,
            look_x,
            camera.y,
            look_z,
            0,
            1,
            0,
        )

        draw_maze()

        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"运行失败: {exc}")
        pygame.quit()
        sys.exit(1)
