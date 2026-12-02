import asyncio

import pygame

from game import Game

WIDTH = 1000
HEIGHT = 700


async def main():
  pygame.init()

  screen = pygame.display.set_mode((WIDTH, HEIGHT))
  pygame.display.set_caption("Warcraft Card Duels")

  game = Game(screen)
  await game.run()

  pygame.quit()


# asyncio lets the same game run on the desktop and in a web browser
# (pygbag), where each frame has to hand control back to the browser
asyncio.run(main())
