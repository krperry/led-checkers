"""Draws LED Checkers: the computer of 1978 with its board, and a big
board. Black men have a ring and white men a dot, so nobody needs to see
the colours; kings have a crown."""
import pygame

from device import AMBER, CYAN, GREY, Device
from panel import BLACK, RED, WHITE, YELLOW


class Board(Device):
    CASE, TRIM = (58, 34, 30), (224, 200, 160)

    def man(self, surface, center, size, piece) -> None:
        x, y = center
        fill, line = ((26, 26, 30), WHITE) if piece > 0 else (
            (240, 236, 224), BLACK)
        if self.contrast:
            fill = BLACK if piece > 0 else WHITE
        pygame.draw.circle(surface, (16, 12, 12), (x, y + size // 7), size)
        pygame.draw.circle(surface, fill, center, size)
        pygame.draw.circle(surface, line, center, size, 2)
        if abs(piece) == 2:
            w, h = size * 11 // 20, size * 9 // 20
            points = [(x - w, y + h), (x + w, y + h), (x + w, y - h),
                      (x + w // 2, y), (x, y - h), (x - w // 2, y),
                      (x - w, y - h)]
            pygame.draw.polygon(surface, line, points)
        elif piece > 0:
            pygame.draw.circle(surface, line, center, size * 6 // 10, 2)
        else:
            pygame.draw.circle(surface, line, center, size // 5)

    def board(self, surface, left, top, side, play, colors, goals=(),
              numbers=True) -> None:
        size = play.size
        step = side // size
        cells = play.cells
        pygame.draw.rect(surface, colors[0], (left, top, step * size,
                                              step * size))
        path = play.game.record[-1][0][0] if getattr(
            play.game, "record", ()) and play.seen < 0 else ()
        chosen = play.named(play.typed[0]) if play.part else None
        for square in range(size * size // 2):
            row, column = play.spot(square)
            box = pygame.Rect(left + column * step,
                              top + (size - 1 - row) * step, step, step)
            pygame.draw.rect(surface, colors[1], box)
            if self.contrast:
                pygame.draw.rect(surface, WHITE, box, 1)
            if square in path:
                pygame.draw.rect(surface, AMBER, box, 3)
            if square == chosen:
                pygame.draw.rect(surface, CYAN, box, 5)
            if cells[square]:
                self.man(surface, box.center, step * 38 // 100,
                         cells[square])
            if square in goals:
                pygame.draw.circle(surface, CYAN, box.center, step // 8)
            if numbers:
                image = self.font(14).render(play.name(square), True, WHITE)
                surface.blit(image, (box.x + 3, box.y + 1))
        row, column = play.turned(*play.focus)
        box = pygame.Rect(left + column * step,
                          top + (size - 1 - row) * step, step, step)
        if play.cursor is None:          # yellow alone is weak on light
            pygame.draw.rect(surface, BLACK, box.inflate(-2, -2), 8)
        pygame.draw.rect(surface, YELLOW, box.inflate(-6, -6), 4)
        pygame.draw.rect(surface, self.TRIM, (left, top, step * size,
                                              step * size), 2)

    # ---- the original ----------------------------------------------------
    def handheld(self, surface, play, digits, wins, loses, thinks, double
                 ) -> None:
        self.body(surface, (90, 140, 1020, 530), (112, 74, 44), radius=14)
        colors = ((214, 180, 130), (70, 44, 30))
        if self.contrast:
            colors = ((70, 70, 70), BLACK)
        self.board(surface, 125, 165, 480, play, colors)
        pygame.draw.rect(surface, BLACK, (650, 164, 430, 480),
                         border_radius=8)
        pygame.draw.rect(surface, WHITE if self.contrast else (190, 190,
                         186), (650, 164, 430, 480), 3, border_radius=8)
        self.text(surface, "LED CHECKERS", (865, 188), 24)
        for x, name, on in ((690, "I WIN", wins), (890, "I LOSE", loses)):
            self.lamp(surface, (x, 220), on, RED, 10)
            image = self.font(20).render(name, True, WHITE)
            surface.blit(image, (x + 20, 207))
        blink = pygame.time.get_ticks() // 400 % 2
        for i, (x, name) in enumerate(((762, "FROM"), (965, "TO"))):
            pygame.draw.rect(surface, (30, 8, 10), (x - 82, 242, 164, 92))
            dark = blink and (thinks or double and i == 1)
            self.segments_at(surface, (x, 288), "  " if dark else digits[i],
                             30, RED)
            self.text(surface, name, (x, 348), 18)
        orange, cream = (200, 90, 50), (232, 226, 206)
        rows = ((("RE", None), ("CL", pygame.K_DELETE), ("TO", pygame.K_t),
                 ("EN", pygame.K_RETURN)),
                (("LV", None), *((str(i), pygame.K_0 + i)
                                 for i in (7, 8, 9))),
                (("PV", pygame.K_v), *((str(i), pygame.K_0 + i)
                                       for i in (4, 5, 6))),
                tuple((str(i), pygame.K_0 + i) for i in range(4)))
        for j, row in enumerate(rows):
            for i, (name, key) in enumerate(row):
                number = name.isdigit()
                self.key(surface, (672 + i * 100, 368 + j * 66, 86, 52),
                         name, key, cream if number else orange,
                         BLACK if number else WHITE, 24)

    # ---- the new board ---------------------------------------------------
    def modern(self, surface, play, goals) -> None:
        colors = ((172, 178, 190), (44, 70, 60))
        if self.contrast:
            colors = ((70, 70, 70), BLACK)
        self.board(surface, 340, 146, 520, play, colors, goals)
        near = play.near
        for side in (near, -near):
            y = 520 if side == near else 260
            self.text(surface, "BLACK" if side > 0 else "WHITE",
                      (1000, y - 50), 26)
            count = sum(1 for piece in play.cells if piece * side > 0)
            self.segments_at(surface, (1000, y), f"{count:2}", 24, RED)
            if play.game.side == side:
                self.lamp(surface, (910, y - 50), True, AMBER, 9)
        for i, (name, key) in enumerate((
                ("ENTER", pygame.K_RETURN), ("CLEAR", pygame.K_DELETE),
                ("BACK", pygame.K_u), ("EARLIER", pygame.K_PAGEUP),
                ("LATER", pygame.K_PAGEDOWN))):
            self.key(surface, (110, 230 + i * 74, 150, 56), name, key,
                     size=20)

    def question(self, surface, play, text) -> None:
        colors = ((70, 70, 70), BLACK) if self.contrast else (
            (172, 178, 190), (44, 70, 60))
        self.board(surface, 340, 146, 520, play, colors, numbers=False)
        self.segments_at(surface, (1000, 380), f"{text:>2}", 50, RED)
        self.key(surface, (110, 360, 150, 70), "ENTER", pygame.K_RETURN,
                 GREY, size=22)


def draw_icon(big: pygame.Surface) -> None:
    for i in range(4):
        x, y = i % 2, i // 2
        pygame.draw.rect(big, ((214, 180, 130), (70, 44, 30))[(x + y) % 2],
                         (x * 512, y * 512, 512, 512))
    for center, fill, line in (((330, 640), (240, 236, 224), BLACK),
                               ((660, 370), (26, 26, 30), WHITE)):
        pygame.draw.circle(big, fill, center, 300)
        pygame.draw.circle(big, line, center, 300, 24)
        pygame.draw.circle(big, line, center, 180, 24)
