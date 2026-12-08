"""بازی کوچک Dodge: با کلیدهای جهت‌دار از مربع‌های قرمز دوری کنید.

اجرا:
    python examples/numpy_dodge.py
"""

from __future__ import annotations

import numpy as np
import pygame

from qcat import Entity, QcatGame


WIDTH, HEIGHT = 800, 520

game = QcatGame("Qcat NumPy Dodge", size=(WIDTH, HEIGHT), fps=60, background=(18, 22, 35))
player = game.add(Entity(WIDTH / 2 - 18, HEIGHT - 70, 36, 36, color=(70, 220, 160), speed=280))
enemies = [
    game.add(Entity(float(x), float(y), 28, 28, color=(240, 80, 85), speed=70 + index * 15))
    for index, (x, y) in enumerate([(100, 80), (320, 150), (580, 100), (700, 300)])
]


def update(current_game: QcatGame, dt: float) -> None:
    keys = pygame.key.get_pressed()
    direction = np.array(
        [keys[pygame.K_RIGHT] - keys[pygame.K_LEFT], keys[pygame.K_DOWN] - keys[pygame.K_UP]],
        dtype=float,
    )
    if np.linalg.norm(direction):
        direction /= np.linalg.norm(direction)
    player.vx, player.vy = direction * player.speed
    player.keep_inside(pygame.Rect((0, 0), current_game.size))

    for enemy in enemies:
        enemy.set_velocity_towards(player.center)
        if enemy.rect.colliderect(player.rect):
            current_game.stop()


def draw(current_game: QcatGame, screen: pygame.Surface) -> None:
    font = pygame.font.Font(None, 28)
    text = font.render("Move with arrow keys — avoid the red squares", True, (235, 235, 240))
    screen.blit(text, (18, 16))
    pygame.draw.circle(screen, (110, 130, 230), (WIDTH - 35, HEIGHT - 35), 8)


if __name__ == "__main__":
    game.run(on_update=update, on_draw=draw)
