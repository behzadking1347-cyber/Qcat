"""A small Pygame and NumPy survival game built with Qcat.

The player moves with the arrow keys and avoids red enemies. The example
includes a title menu, pause state, score, persistent high score, and restart
flow.

Run from the repository root with::

    python examples/numpy_dodge.py
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Literal

import numpy as np
import pygame

from qcat import Entity, QcatGame

WIDTH, HEIGHT = 800, 520
State = Literal["menu", "playing", "paused", "game_over"]
SCORE_FILE = Path(os.environ.get("QCAT_HIGH_SCORE_FILE", ".qcat_numpy_dodge_high_score.json"))


def load_high_score() -> int:
    """Load the saved high score, returning zero when no valid file exists."""
    try:
        return max(0, int(json.loads(SCORE_FILE.read_text(encoding="utf-8"))["high_score"]))
    except (FileNotFoundError, KeyError, TypeError, ValueError, json.JSONDecodeError):
        return 0


def save_high_score(high_score: int) -> None:
    """Persist the high score as a small UTF-8 JSON document."""
    SCORE_FILE.write_text(json.dumps({"high_score": high_score}, indent=2), encoding="utf-8")


def build_game() -> tuple[QcatGame, Entity, list[Entity]]:
    """Create a new game world and return its player and enemies."""
    current_game = QcatGame("Qcat NumPy Dodge", size=(WIDTH, HEIGHT), fps=60, background=(18, 22, 35))
    player = current_game.add(
        Entity(WIDTH / 2 - 18, HEIGHT - 70, 36, 36, color=(70, 220, 160), speed=280)
    )
    enemies = [
        current_game.add(
            Entity(float(x), float(y), 28, 28, color=(240, 80, 85), speed=70 + index * 15)
        )
        for index, (x, y) in enumerate([(100, 80), (320, 150), (580, 100), (700, 300)])
    ]
    return current_game, player, enemies


def reset_round(player: Entity, enemies: list[Entity]) -> None:
    """Reset the existing entities without replacing the game world's list."""
    player.x, player.y = WIDTH / 2 - 18, HEIGHT - 70
    player.vx = player.vy = 0
    for enemy, (x, y) in zip(enemies, [(100, 80), (320, 150), (580, 100), (700, 300)]):
        enemy.x, enemy.y = float(x), float(y)
        enemy.vx = enemy.vy = 0


def update_game(
    current_game: QcatGame,
    player: Entity,
    enemies: list[Entity],
    state: dict[str, object],
    dt: float,
) -> None:
    """Update gameplay while the state is active."""
    if state["mode"] != "playing":
        player.vx = player.vy = 0
        for enemy in enemies:
            enemy.vx = enemy.vy = 0
        return

    keys = pygame.key.get_pressed()
    direction = np.array(
        [keys[pygame.K_RIGHT] - keys[pygame.K_LEFT], keys[pygame.K_DOWN] - keys[pygame.K_UP]],
        dtype=float,
    )
    magnitude = np.linalg.norm(direction)
    if magnitude:
        direction /= magnitude
    player.vx, player.vy = direction * player.speed
    player.keep_inside(pygame.Rect((0, 0), current_game.size))

    for enemy in enemies:
        enemy.set_velocity_towards(player.center)
        if enemy.rect.colliderect(player.rect):
            state["mode"] = "game_over"
            state["high_score"] = max(int(state["high_score"]), int(state["score"]))
            save_high_score(int(state["high_score"]))
            player.vx = player.vy = 0
            for stopped_enemy in enemies:
                stopped_enemy.vx = stopped_enemy.vy = 0
            return

    state["score"] = float(state["score"]) + dt * 10


def draw_text(screen: pygame.Surface, text: str, size: int, position: tuple[int, int], color=(235, 235, 240)) -> None:
    """Render one line of interface text."""
    font = pygame.font.Font(None, size)
    screen.blit(font.render(text, True, color), position)


def draw_game(
    current_game: QcatGame,
    screen: pygame.Surface,
    state: dict[str, object],
) -> None:
    """Render the game world and the current interface state."""
    mode = state["mode"]
    if mode == "menu":
        draw_text(screen, "QCAT NUMPY DODGE", 54, (190, 120), (70, 220, 160))
        draw_text(screen, "Press ENTER or SPACE to start", 30, (235, 220))
        draw_text(screen, "Arrow keys: move    P: pause    ESC: quit", 24, (240, 270), (180, 185, 200))
        draw_text(screen, f"High score: {int(state['high_score'])}", 26, (315, 330), (240, 210, 90))
        return

    draw_text(screen, f"Score: {int(state['score']):04d}", 26, (18, 16))
    draw_text(screen, f"High score: {int(state['high_score']):04d}", 26, (620, 16), (240, 210, 90))

    if mode == "paused":
        pygame.draw.rect(screen, (10, 12, 20), (180, 145, 440, 180))
        draw_text(screen, "PAUSED", 52, (315, 175), (240, 210, 90))
        draw_text(screen, "Press P to resume", 28, (292, 245))
    elif mode == "game_over":
        pygame.draw.rect(screen, (10, 12, 20), (145, 120, 510, 235))
        draw_text(screen, "GAME OVER", 52, (278, 150), (240, 80, 85))
        draw_text(screen, f"Final score: {int(state['score'])}", 30, (290, 220))
        draw_text(screen, "Press R to restart or M for the menu", 26, (220, 275), (190, 195, 210))


def main() -> None:
    """Run the sample game."""
    current_game, player, enemies = build_game()
    state: dict[str, object] = {"mode": "menu", "score": 0.0, "high_score": load_high_score()}

    def on_update(game: QcatGame, dt: float) -> None:
        update_game(game, player, enemies, state, dt)

    def on_draw(game: QcatGame, screen: pygame.Surface) -> None:
        draw_game(game, screen, state)

    def on_event(game: QcatGame, event: pygame.event.Event) -> None:
        if event.type != pygame.KEYDOWN:
            return
        if state["mode"] == "menu" and event.key in (pygame.K_RETURN, pygame.K_SPACE):
            state["mode"] = "playing"
        elif state["mode"] == "playing" and event.key == pygame.K_p:
            state["mode"] = "paused"
        elif state["mode"] == "paused" and event.key == pygame.K_p:
            state["mode"] = "playing"
        elif state["mode"] == "game_over" and event.key == pygame.K_r:
            reset_round(player, enemies)
            state["score"] = 0.0
            state["mode"] = "playing"
        elif state["mode"] == "game_over" and event.key == pygame.K_m:
            state["score"] = 0.0
            state["mode"] = "menu"

    current_game.run(on_update=on_update, on_draw=on_draw, on_event=on_event)


if __name__ == "__main__":
    main()
