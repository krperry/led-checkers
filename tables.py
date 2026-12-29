"""More levels, draughts on 100 squares, replay, notation and practice."""
import datetime
import random

import pygame

from game import Checkers, Jumps, Numbers, Shots
from handheld import COLORS, PlayBoard
from players import ACT, OVER
from rules import BLACK, ENGLISH
from shell import plural

LEVEL, FIRST, BACK, SHOW = ("Computer's level", "Who begins", "Taking back",
                            "Show moves")
OPTIONS = {LEVEL: (tuple("123456"), "2"),
           FIRST: (("you", "the computer", "by chance"), "you"),
           BACK: (("allowed", "not allowed"), "allowed"),
           SHOW: (("off", "on"), "off")}


class PlayModern(PlayBoard):
    TOPIC = "The new games"
    HINT = ("Type two numbers, or arrows and Space, then Enter   V: moves   "
            "U: take back   N: all moves   F1: help")
    HELP = [
        "Checkers has the rules of the original, and the computer has six "
        "levels. In a game for two the board turns around for each player.",
        "International draughts has 100 squares, 50 of them with numbers, "
        "and 20 men for each side. White begins. Men also jump backward, "
        "and kings go any distance. You must take as many men as you can. "
        "A man that only jumps over the last row does not become a king.",
        "V tells where the man under the cursor can go, or which men can "
        "move if there is none. L tells the last move, C counts the men and "
        "N reads all moves.",
        "U takes your last move back, if the option allows it. Then the "
        "game does not count for the high scores. Page Up and Page Down go "
        "back and forward in the game.",
        "The third time the same board is a draw. So are 40 moves of each "
        "side with kings only and no jump, or 25 in draughts. Draughts has "
        "two more draws for a king alone: see the README.",
        "Q pressed twice resigns. X saves the game as a PDN file, which "
        "other programs can read.",
        "In Find the shot, one move wins two men or more; H shows it. In "
        "Long jumps, play each square of the jump. In Find the number, go "
        "to a square by ear and press Enter."]
    KEYS = [*PlayBoard.KEYS,
            ("V", "Where this man can go, or which men can move"),
            ("U", "Take back"), ("N", "All moves of the game"),
            ("Page Up and Page Down", "Go through the game"),
            ("Q, twice", "Resign"),
            ("X", "Save the game as a PDN file"),
            ("H", "In the practice: show the answer")]
    quits = 0.0
    helped = False                       # a move was taken back

    def setup(self, people=1, rules=ENGLISH):
        chosen = self.app.chosen
        begins = {"you": 1, "the computer": -1}.get(
            chosen[FIRST], random.Random(self.seed).choice((1, -1)))
        self.game = Checkers(self.seed, int(chosen[LEVEL]),
                             rules.first * begins if people == 1 else 0,
                             rules, self.pace)
        self.RECORD = "" if people > 1 else rules.name
        self.cursor = self.square_there(rules.size // 2 - 2, 0) or 0

    def questions(self):
        return {**super().questions(), pygame.K_v: self.legal_text,
                pygame.K_n: lambda: self.game.moves_text()
                or "There was no move yet.",
                pygame.K_x: self.save_game}

    # ---- keys ------------------------------------------------------------
    def press(self, key):
        if key in (pygame.K_PAGEUP, pygame.K_PAGEDOWN):
            self.replay(-1 if key == pygame.K_PAGEUP else 1)
        elif self.seen >= 0 and key == pygame.K_RETURN:
            self.seen = -1
            self.say("Back in the game.")
        else:
            super().press(key)

    def more_keys(self, key):
        if key == pygame.K_u:
            if self.app.chosen[BACK] != "allowed":
                self.say("Taking back is not allowed.")
            elif not self.game.undo():
                self.app.play("keys", "refused")
        elif key == pygame.K_q:
            if self.quits > 0:
                self.game.resign()
            else:
                self.quits = 3.0
                self.say("Press Q again to resign.")

    def listen(self, seconds):
        self.quits = max(0.0, self.quits - seconds)

    def replay(self, way):
        """Look at the past. The game itself does not change."""
        g = self.game
        now = len(g.record) if self.seen < 0 else self.seen
        new = now + way
        if not 0 <= new <= len(g.record):
            self.app.play("keys", "edge")
            return
        self.seen, self.past = new, g.at(new)
        self.app.play("keys", "typed")
        if new == 0:
            self.say("The start.")
            return
        move, written = g.record[new - 1]
        self.cursor = move[0][-1]
        end = " The game is here." if new == len(g.record) else ""
        self.say(f"{(new + 1) // 2}, {COLORS[-self.past.side]}: "
                 f"{written}.{end}")

    # ---- words -----------------------------------------------------------
    def goals(self) -> list[int]:
        """Where the man under the cursor can go next."""
        g = self.game
        if self.seen >= 0 or self.thinking() or g.state == OVER:
            return []
        count = len(g.so_far) or 1
        return sorted({m[0][count] for m in g.able()
                       if m[0][count - 1] == self.cursor})

    def legal_text(self):
        goals, g = self.goals(), self.game
        if goals:
            word = "jump" if g.must_jump else "go"
            return f"It can {word} to {', '.join(map(self.at, goals))}."
        if g.state == OVER or self.thinking() or self.seen >= 0:
            return "No move now."
        starts = sorted({(g.so_far or m[0])[-1 if g.so_far else 0]
                         for m in g.able()})
        word = "jump" if g.must_jump else "move"
        return f"These can {word}: {', '.join(map(self.at, starts))}."

    def save_game(self):
        """A file in the folder of the high scores."""
        g = self.game
        if not g.record:
            return "There is nothing to save yet."
        names = ["Player", "Player 2" if not g.human else
                 f"LED Checkers level {self.app.chosen[LEVEL]}"]
        if g.human and g.human != g.rules.first:
            names.reverse()
        now = datetime.datetime.now()
        folder = self.app.folder / "games"
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f"{g.rules.name}-{now:%Y-%m-%d-%H-%M-%S}.pdn"
        path.write_text(g.pdn(*names, now.date()), encoding="ascii")
        return f"Saved as {path.name} in the folder {folder}."

    def what_to_do(self):
        if self.seen >= 0:
            return "You look at the past. Enter goes back to the game."
        return super().what_to_do()

    # ---- what happened ---------------------------------------------------
    def on_undone(self):
        self.helped = True
        self.clear()
        self.app.play("keys", "unmark")
        self.note("Taken back. " + self.last_text(), log=False)

    def end_words(self, winner):
        if winner != self.game.human or not winner or self.helped:
            return ""
        return self.keep(int(self.app.chosen[LEVEL]))

    def draw(self, panel, surface):
        show = self.app.chosen[SHOW] == "on"
        panel.modern(surface, self, self.goals() if show else ())

    @classmethod
    def learn_items(cls):
        return [*super().learn_items(),
                ("You put a man down", "arcade", "put", (True,), 0),
                ("The computer puts a man down", "arcade", "put",
                 (False,), 0),
                ("You take a man", "arcade", "jump", (1, True), 0),
                ("You take three men", "arcade", "jump", (3, True), 0),
                ("The computer takes a man", "arcade", "jump",
                 (1, False), 0),
                ("A man becomes a king", "arcade", "crown", (), 0),
                ("You win", "arcade", "win", (), 0),
                ("You lose", "arcade", "lose", (), 0),
                ("A draw", "arcade", "tie", (), 0)]


class PlayPractice(PlayModern):
    """What the practice games share. Black men and white men are not
    yours or the computer's here."""

    @property
    def near(self): return self.game.side

    def more_keys(self, key):
        if key == pygame.K_h:
            self.game.show()

    def replay(self, way): self.app.play("keys", "edge")

    def on_solved(self, words, tries):
        self.app.play("arcade", "point")
        self.after = 0.4
        text = " ".join(words)
        self.note(f"{'Right' if not tries else 'The answer'}: {text}.")

    def on_wrong(self, move):
        self.clear()
        self.app.play("arcade", "refused")
        self.after = 0.2
        self.note(f"{self.at(move[0][-1])} is not the answer. H shows it.",
                  log=False)

    def finish_text(self, good):
        self.app.play("arcade", "win")
        self.after = 0.9
        self.note(f"{good} of {self.game.count} at the first try.")

    def score_line(self):
        g = self.game
        return f"Question {g.asked} of {g.count}   Right {g.good}"

    def try_out(self): self.game.show()


class PlayShots(PlayPractice):
    def setup(self):
        self.game, self.RECORD = Shots(5, self.seed), ""

    def on_shot(self, number, side):
        self.clear()
        self.cursor = self.game.p.men(side)[0]
        self.after = 0.3
        self.note(f"Shot {number}. {COLORS[side].capitalize()} moves. "
                  f"{self.men_text(side)} {self.men_text(-side)}", log=False)

    on_shots_over = PlayPractice.finish_text

    def what_to_do(self):
        if self.game.state == OVER:
            return "Press Enter for the menu."
        return f"{COLORS[self.game.side].capitalize()} moves and wins two " \
               "men or more."


class PlayJumps(PlayPractice):
    def setup(self, rules=ENGLISH):
        self.game, self.RECORD = Jumps(5, self.seed, rules), ""

    def on_chain(self, number, count):
        g = self.game
        start = g.legal[0][0][0]
        self.clear()
        self.typed, self.part, self.cursor = (str(start + 1), ""), 1, start
        self.after = 0.3
        self.note(f"Jump {number}. Your king is on {self.at(start)}. "
                  f"{self.men_text(-1)} Take {plural(count, 'man')}."
                  .replace("mans", "men"), log=False)

    def clear(self):
        g = self.game
        super().clear()
        if g.state != OVER and not g.so_far and g.asked:
            self.typed, self.part = (str(g.legal[0][0][0] + 1), ""), 1

    on_jumps_over = PlayPractice.finish_text

    def what_to_do(self):
        g = self.game
        if g.state == OVER:
            return "Press Enter for the menu."
        at = g.so_far[-1] if g.so_far else g.legal[0][0][0]
        return f"From {self.at(at)}: choose the next square and press Enter."

    def take_square(self):
        self.part = 1
        super().take_square()


class PlayNumbers(PlayModern):
    """Find a square with the arrows. The game keeps its number secret."""
    HINT = "Arrows: go   Enter: this one   W: the number again   F1: help"

    def setup(self):
        self.game, self.RECORD = Numbers(8, self.seed), ""
        self.cursor = 0

    @property
    def near(self): return BLACK

    @property
    def cells(self): return [0] * (self.size ** 2 // 2)

    def questions(self): return {pygame.K_w: self.what_to_do}

    def press(self, key):
        if key in (pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT,
                   pygame.K_RIGHT):
            super().press(key)
        elif key in ACT:
            self.game.reply(self.cursor)

    def thinking(self): return False

    def square_text(self, square):
        """Only the place, so the ear has to count."""
        row, column = self.spot(square)
        return f"Row {row + 1}, square {column // 2 + 1} from the left."

    def on_asked(self, square):
        self.note(f"Go to {square + 1}.", log=False)

    def on_checked(self, right, square, wanted):
        self.app.play("arcade", "point" if right else "bad")
        self.after = 0.4
        self.note("Right." if right else f"No, that is {square + 1}. "
                  f"{wanted + 1} is in {self.square_text(wanted).lower()}")

    def on_numbers_over(self, good):
        self.app.play("arcade", "win")
        self.after = 0.9
        self.note(f"{good} of {self.game.count} were right.")

    def ready_text(self):
        return f"{self.app.line}. Number 1 is in the right corner below."

    def what_to_do(self):
        g = self.game
        if g.state == OVER:
            return "Press Enter for the menu."
        return f"Go to {g.square + 1} with the arrows, then press Enter."

    def score_line(self):
        g = self.game
        return f"Question {g.asked} of {g.count}   Right {g.good}"

    def try_out(self): self.game.reply(0)

    def board_view(self): return (*super().board_view(), self.game.asked)

    def draw(self, panel, surface):
        g = self.game
        panel.question(surface, self, "" if g.state == OVER
                       else str(g.square + 1))
