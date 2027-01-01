"""Whole games, draws and practice, and all of it with keys."""
import datetime
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

from game import Checkers, Jumps, Numbers, Shots
from main import App
from players import OVER, Turns
from rules import (BLACK, ENGLISH, INTERNATIONAL, WHITE, Position, read)


@pytest.fixture(autouse=True)
def at_once(monkeypatch):
    monkeypatch.setattr(Turns, "AT_ONCE", True)


def play(game, *steps):
    for start, to in steps:
        assert game.play(start - 1, to - 1)


def wait(game):
    for _ in range(300):
        if not game.moving:
            return
        game.update(0.1)
    raise AssertionError("it does not end")


def two(text, rules=ENGLISH):
    return Checkers(human=0, rules=rules, start=read(text, rules))


def test_moves_and_wrong_moves():
    game = Checkers(human=0)
    for start, to in ((11, 19), (1, 5), (22, 18), (15, 18), (11, 8)):
        assert not game.play(start - 1, to - 1)
    assert not game.record
    play(game, (11, 15), (22, 18))
    assert not game.play(11, 15)                 # 15 must jump
    assert game.must_jump
    play(game, (15, 22))
    assert game.moves_text() == "1. 11-15 22-18 2. 15x22"


def test_a_long_jump_step_by_step_or_at_once():
    text = "B:W10,18,32:B6"
    game = two(text)
    play(game, (6, 15))
    assert game.so_far and game.cells()[14] == 1 and not game.cells()[5]
    assert not game.play(14, 18)                 # it must jump on
    assert game.undo() and not game.so_far
    play(game, (6, 15), (15, 22))
    whole = two(text)
    play(whole, (6, 22))
    assert game.p.key == whole.p.key and len(game.record) == 1


def test_two_ways_to_one_square_need_the_next_square():
    game = two("B:W6,7,15,32:BK2")
    assert game.play(1, 17)
    assert len(game.record) == 1


def test_no_man_and_no_move():
    game = two("B:W18:B14")
    play(game, (14, 23))
    assert game.winner == BLACK and game.reason == "no man left"
    # 13 is blocked by 9, and 6 stands behind 9
    game = two("B:W13:B5,6,2")
    play(game, (5, 9))
    assert game.winner == BLACK and game.reason == "no move left"


def test_the_draws():
    game = two("B:WK32:BK1")
    for _ in range(2):
        play(game, (1, 5), (32, 28), (5, 1), (28, 32))
    assert game.state == OVER and "three times" in game.reason
    game = two("B:WK32:BK1")
    game.quiet[-1] = 78
    play(game, (1, 5))
    assert game.state != OVER
    play(game, (32, 28))
    assert game.state == OVER and game.reason.startswith("40")
    game = two("B:WK46:BK5,K1", INTERNATIONAL)
    assert game.few() == 5
    assert two("B:WK46:BK1,2,3", INTERNATIONAL).few() == 16
    assert two("B:WK46:B1,2,3", INTERNATIONAL).few() == 0


def test_the_computer_answers_and_undo():
    game = Checkers(seed=4)
    play(game, (11, 15))
    assert game.moving and not game.play(9, 13)
    wait(game)
    assert len(game.record) == 2
    assert game.undo() and game.p.key == Position().key
    game = Checkers(seed=4, human=WHITE)
    wait(game)
    assert len(game.record) == 1 and game.side == WHITE


@pytest.mark.parametrize("rules", [ENGLISH, INTERNATIONAL])
@pytest.mark.parametrize("level", [1, 2])
def test_whole_games_against_a_random_player(level, rules):
    wins = 0
    for seed in range(4):
        game, dice = Checkers(seed, level, rules=rules), random.Random(seed)
        for _ in range(3000):
            if game.state == OVER:
                break
            if game.moving:
                game.update(0.5)
            else:
                path = dice.choice(game.able())[0]
                count = len(game.so_far) or 1
                assert game.play(path[count - 1], path[count])
        assert game.state == OVER and game.winner != game.human
        wins += game.winner == game.computer
        assert game.at(len(game.record)).key == game.p.key
    assert wins >= 3


def test_pdn():
    game = Checkers(human=0)
    play(game, (11, 15), (22, 18))
    game.resign()
    text = game.pdn("Player", "Player 2", datetime.date(1978, 3, 1))
    assert '[Date "1978.03.01"]' in text and '[GameType "21"]' in text
    assert '[Black "Player"]' in text
    assert text.endswith("\n1. 11-15 22-18 0-1\n")


def test_practice():
    game = Shots(3, 2)
    wrong = next(m for m in game.legal if m != game.best)
    game.play(*wrong[0][:2])
    assert game.tries == 1 and game.asked == 1
    while game.state != OVER:
        game.play(*game.best[0][:2])
    assert game.good == 2
    for rules in (ENGLISH, INTERNATIONAL):
        game = Jumps(3, 5, rules)
        while game.state != OVER:
            path = game.legal[0][0]
            count = len(game.so_far) or 1
            assert game.play(path[count - 1], path[count])
        assert game.good == 3
    game = Numbers(4, 1)
    game.reply(99)
    while game.state != OVER:
        game.reply(game.square)
    assert game.good == 3


# ---- with sounds and keys ------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option("Game type", "original")
    return app


def write(app, text, enter=True):
    for letter in text:
        app.key(getattr(pygame, f"K_{letter}"))
    if enter:
        app.key(pygame.K_RETURN)


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    run_for(app, 1, 0.05)
    app.draw()
    for key in (pygame.K_UP, pygame.K_SPACE, pygame.K_RETURN, pygame.K_l,
                pygame.K_h, pygame.K_PAGEUP, pygame.K_DELETE):
        app.key(key)
    write(app, "1115")
    app.draw()
    run_for(app, 2, 0.05)
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game"


def test_a_move_of_the_original(app):
    app.start_play("The original game", 3)
    run_for(app, 1)
    write(app, "11", enter=False)
    assert app.spoken[-1] == "From 11, your man."
    assert app.now.digits() == ("11", "  ")
    write(app, "15", enter=False)
    assert app.spoken[-1] == "To 15. Enter plays."
    app.key(pygame.K_RETURN)
    run_for(app, 4, 0.05)
    assert app.spoken[-1].startswith("11 to 15.")
    path = app.game.record[1][0][0]
    assert app.now.digits() == (f"{path[0] + 1:2}", f"{path[-1] + 1:2}")
    assert not any(sound[0] == "arcade" for sound in app.played)


def test_numbers_with_one_digit_and_wrong_ones(app):
    app.start_play("The original game", 3)
    write(app, "9t13")
    assert app.game.record[0][1] == "9-13"
    app.start_play("The original game", 3)
    write(app, "33", enter=False)
    assert app.spoken[-1] == "There is no square 33."
    write(app, "09", enter=False)
    assert app.spoken[-1] == "From 9, your man."


def test_the_board_lies_as_in_the_picture(app):
    app.start_play("The original game", 3)
    assert app.now.spot(0) == (0, 6)             # 1 is right, below
    assert app.now.spot(3) == (0, 0)
    assert app.now.spot(31) == (7, 1)
    app.now.cursor = 3
    names = []
    for key in (pygame.K_RIGHT, pygame.K_UP, pygame.K_UP, pygame.K_LEFT,
                pygame.K_LEFT):
        app.key(key)
        at = app.now.cursor
        names.append(at if at is None else at + 1)
    assert names == [None, 8, None, 12, 12]      # the last is the edge
    assert app.now.turned(*app.now.focus) == (2, 0)
    for square in range(32):
        assert app.now.square_there(*app.now.spot(square)) == square


def test_the_original_shows_all_men(app):
    app.start_play("The original game", 3)
    for _ in range(24):
        app.key(pygame.K_v)
    assert app.spoken[-1] == "32, computer's man."
    app.draw()


def test_must_jump_and_the_end(app):
    app.start_play("The original game", 3)
    app.now.game = app.game = Checkers(1, start=read("B:W18:B14,1"))
    write(app, "1t5")
    run_for(app, 1)
    assert "You must jump." in app.spoken[-1]
    write(app, "1423")
    run_for(app, 3)
    assert "No man left. You win." in app.spoken[-1]
    assert app.records["original"] == 1
    app.draw()


def test_a_long_jump_with_keys(app):
    app.set_option("Game type", "extended")
    app.start_play("Checkers for two", 3)
    app.now.game = app.game = two("B:W10,18,32:B6")
    write(app, "6t15")
    run_for(app, 1)
    assert "Jump on" in app.spoken[-1]
    assert app.now.typed == ("15", "")           # only the goal is missing
    app.draw()
    write(app, "22")
    run_for(app, 1)
    assert "6 to 15 to 22, takes 2." in app.spoken[-1]


def test_choosing_with_the_arrows(app):
    app.set_option("Game type", "extended")
    app.start_play("Checkers for two", 3)
    run_for(app, 1)
    app.now.cursor = 10
    app.key(pygame.K_v)
    assert app.spoken[-1] == "It can go to 15, 16."
    app.key(pygame.K_SPACE)
    app.key(pygame.K_UP)
    assert app.spoken[-1] == "Blank."
    app.key(pygame.K_SPACE)
    assert "blank" in app.spoken[-1] and app.now.typed == ("11", "")
    app.key(pygame.K_RIGHT)
    app.key(pygame.K_SPACE)                      # no Enter
    assert app.game.record and app.game.side == WHITE
    assert app.now.spot(31) == (0, 6)            # the board turned around
    app.set_option("Names of the squares", "rows and columns")
    app.key(pygame.K_p)
    assert "row 1 column 1" in app.spoken[-1]
    app.draw()


def test_replay_and_saving_without_names(app):
    app.set_option("Game type", "extended")
    app.start_play("Checkers", 3)
    write(app, "1115")
    run_for(app, 3)
    now = app.game.p.key
    app.key(pygame.K_PAGEUP), app.key(pygame.K_PAGEUP)
    assert app.spoken[-1] == "The start."
    app.draw()
    app.key(pygame.K_RETURN)
    assert app.now.seen < 0 and app.game.p.key == now
    app.key(pygame.K_x)
    path, = (app.folder / "games").glob("*.pdn")
    assert '[Black "Player"]' in path.read_text("ascii")


def test_a_game_with_help_is_not_kept(app):
    app.set_option("Game type", "extended")
    app.start_play("Checkers", 3)
    write(app, "1115")
    run_for(app, 3)
    app.key(pygame.K_u)
    run_for(app, 1)
    assert "Taken back" in app.spoken[-1]
    app.game.finish(BLACK, "resigned")
    run_for(app, 2)
    assert "checkers" not in app.records


def test_the_words_name_every_man(app):
    app.set_option("Game type", "extended")
    app.start_play("Draughts for two", 3)
    dice = random.Random(2)
    for _ in range(30):
        app.game.do(dice.choice(app.game.legal))
    for side in (BLACK, WHITE):
        names = app.now.men_text(side).replace(",", " ").replace(
            ";", " ").replace(".", " ").split()
        assert {int(n) - 1 for n in names if n.isdigit()} == set(
            app.game.p.men(side))


@pytest.mark.parametrize("line", [
    line for names in App.GAMES.values() for line in names])
@pytest.mark.parametrize("begins", ["you", "the computer"])
def test_arrows_reach_every_square_and_the_blanks(app, line, begins):
    app.set_option("Who begins", begins)
    app.start_play(line, 3)
    play, size = app.now, app.now.size
    for _ in range(size):
        app.key(pygame.K_DOWN), app.key(pygame.K_LEFT)
    found, blanks = [], 0
    for row in range(size):
        for column in range(size):
            assert play.turned(*play.focus) == (row, column)
            assert (play.cursor is None) == bool((row + column) % 2)
            if play.cursor is None:
                blanks += 1
            else:
                found.append(play.cursor)
            app.key(pygame.K_RIGHT)
            if column < size - 1:
                assert ("blank" in app.spoken[-1].lower()) == (
                    play.cursor is None)
        for _ in range(size):
            app.key(pygame.K_LEFT)
        app.key(pygame.K_UP)
        app.draw()
    assert sorted(found) == list(range(size ** 2 // 2))
    assert blanks == size ** 2 // 2


def test_the_chess_grid(app):
    app.set_option("Game type", "extended")
    app.start_play("Checkers on a chess grid", 3)
    run_for(app, 1)
    play = app.now
    assert [play.name(s) for s in (0, 3, 10, 14, 28, 31)] == [
        "g1", "a1", "c3", "d4", "h8", "b8"]
    assert all(play.named(play.name(s)) == s for s in range(32))
    write(app, "3", enter=False)
    assert app.spoken[-1] == "First a letter, then a number."
    write(app, "b1", enter=False)
    assert app.spoken[-1].startswith("b1 is blank.")
    write(app, "b9", enter=False)
    assert app.spoken[-1] == "There is no square b9."
    write(app, "c3", enter=False)
    assert app.spoken[-1] == "From c3, your man."
    app.key(pygame.K_RIGHT)
    write(app, "d4")
    assert app.game.record[0][1] == "11-15"
    run_for(app, 4, 0.05)
    assert app.spoken[-1].startswith("C3 to d4.")
    app.key(pygame.K_n)
    assert app.spoken[-1].startswith("1. c3-d4 ")
    app.key(pygame.K_m)
    assert app.spoken[-1].startswith("You have 12 men")
    assert "[" in app.game.pdn("a", "b", datetime.date(1978, 3, 1))
    assert "11-15" in app.game.moves_text()
    app.draw()


def test_a_blank_square_is_no_answer(app):
    app.start_play("Find the number", 3)
    run_for(app, 1)
    app.key(pygame.K_LEFT)
    assert app.spoken[-1] == "Row 1, column 6 from the left, blank."
    app.key(pygame.K_RETURN)
    assert app.game.asked == 1


# ---- Space picks up and puts down ----------------------------------------
def carry(app, start, to):
    """Numbers of squares, as a player says them."""
    app.now.cursor = start - 1
    app.key(pygame.K_SPACE)
    app.now.cursor = to - 1
    app.key(pygame.K_SPACE)


@pytest.mark.parametrize("kind, line", [
    ("original", "The original game"), ("extended", "Checkers"),
    ("extended", "Checkers for two"),
    ("extended", "Checkers on a chess grid")])
def test_space_plays_and_a_wrong_move_goes_back(app, kind, line):
    app.set_option("Game type", kind)
    app.start_play(line, 3)
    run_for(app, 1)
    carry(app, 11, 20)
    assert not app.game.record and app.now.typed == ("", "")
    assert app.now.cursor == 10
    run_for(app, 1)
    at = app.now.at
    assert app.spoken[-1].endswith(
        f"{at(10)} to {at(19)} is not possible. Back on {at(10)}.")
    carry(app, 11, 15)
    assert app.game.record[0][1] == "11-15"


def test_a_typed_wrong_move_leaves_the_focus(app):
    app.start_play("The original game", 3)
    app.now.cursor = 2
    write(app, "1120")
    run_for(app, 1)
    assert app.now.cursor == 2 and "Back on" not in app.spoken[-1]


def test_space_needs_a_man_of_yours_and_puts_back(app):
    app.start_play("The original game", 3)
    for square in (15, 22):
        app.now.cursor = square - 1
        app.key(pygame.K_SPACE)
        assert app.spoken[-1] == f"No black man on {square}."
        assert app.now.typed == ("", "")
    app.now.cursor = 10
    app.key(pygame.K_SPACE)
    assert app.spoken[-1] == "From 11, your man."
    app.key(pygame.K_SPACE)
    assert app.spoken[-1] == "Put back." and app.now.typed == ("", "")


def test_a_long_jump_with_space(app):
    app.set_option("Game type", "extended")
    app.start_play("Checkers for two", 3)
    app.now.game = app.game = two("B:W10,18,32:B6")
    carry(app, 6, 15)
    run_for(app, 1)
    app.now.cursor = 18
    app.key(pygame.K_SPACE)
    assert app.now.cursor == 14 and app.game.so_far
    run_for(app, 1)
    assert app.spoken[-1].endswith("Your man must jump on. Back on 15.")
    app.now.cursor = 21
    app.key(pygame.K_SPACE)
    assert app.game.record[0][0][0] == (5, 14, 21)


def test_space_in_the_practice(app):
    app.start_play("Find the shot", 3)
    run_for(app, 1)
    game = app.game
    wrong = next(m for m in game.legal if m != game.best and
                 len(m[0]) == 2 and m[0][:2] != game.best[0][:2])
    carry(app, wrong[0][0] + 1, wrong[0][1] + 1)
    assert game.tries == 1 and app.now.cursor == wrong[0][0]
    run_for(app, 1)
    assert "Back on" in app.spoken[-1]
    app.start_play("Long jumps", 3)
    run_for(app, 1)
    game, path = app.game, app.game.legal[0][0]
    app.now.cursor = path[1]
    app.key(pygame.K_SPACE)
    assert game.so_far == path[:2]


def test_space_does_not_move_in_the_past(app):
    app.set_option("Game type", "extended")
    app.start_play("Checkers for two", 3)
    write(app, "1115")
    app.key(pygame.K_PAGEUP)
    carry(app, 22, 18)
    assert len(app.game.record) == 1 and "the past" in app.spoken[-1]


# ---- the focus goes to a man that must jump ------------------------------
def test_the_focus_goes_to_the_man_that_must_jump(app):
    app.start_play("The original game", 3)
    app.now.game = app.game = Checkers(1, start=read("B:W18:B14,1"))
    carry(app, 1, 5)                             # 14 must jump
    assert not app.game.record
    run_for(app, 1)
    assert app.spoken[-1] == "You must jump. On 14."
    assert app.now.cursor == 13
    app.key(pygame.K_SPACE)
    app.now.cursor = 22
    app.key(pygame.K_SPACE)
    assert app.game.record[0][1] == "14x23"


def test_the_focus_after_the_move_of_the_computer(app):
    app.start_play("The original game", 3)
    app.now.game = app.game = Checkers(1, start=read("B:W22,32:B14,1"))
    app.game.do(next(m for m in app.game.legal if m[0] == (0, 4)))
    app.game.wait, app.game.legal = 0.0, app.game.p.moves()
    app.game.do(next(m for m in app.game.legal if m[0] == (21, 17)))
    run_for(app, 1)
    assert app.now.cursor == 13
    assert app.spoken[-1].endswith("You must jump. On 14.")


def test_more_men_that_can_jump_and_a_long_name(app):
    app.set_option("Game type", "extended")
    app.start_play("Checkers for two", 3)
    write(app, "1115"), run_for(app, 1)
    write(app, "2218"), run_for(app, 1)
    men = {m[0][0] for m in app.game.legal}
    assert app.now.cursor in men
    assert "Black must jump. On " in app.spoken[-1]
    assert ("one of" in app.spoken[-1]) == (len(men) > 1)
    app.key(pygame.K_PAGEUP), app.key(pygame.K_PAGEUP)
    app.key(pygame.K_RETURN)
    assert app.now.cursor in men and "must jump" in app.spoken[-1]


def test_the_practice_does_not_lead_to_the_answer(app):
    app.start_play("Find the shot", 3)
    run_for(app, 1)
    assert app.now.lead() == "" and "must jump. On" not in app.spoken[-1]


def hold(monkeypatch, control: bool) -> None:
    monkeypatch.setattr(pygame.key, "get_mods",
                        lambda: pygame.KMOD_LCTRL if control else 0)


def test_far_jumps(app, monkeypatch):
    app.start_play("The original game", 3)

    def go(key, control=False):
        hold(monkeypatch, control)
        app.key(key)
        return app.now.turned(*app.now.focus)    # in the picture
    app.now.cursor = 10
    row, column = app.now.turned(*app.now.focus)
    assert go(pygame.K_UP, True) == (7, column)
    assert go(pygame.K_DOWN, True) == (0, column)
    assert go(pygame.K_LEFT, True) == (0, 0)
    assert app.spoken[-1].startswith("4,")
    assert go(pygame.K_RIGHT, True) == (0, 7)
    assert app.spoken[-1] == "Blank."
    assert go(pygame.K_HOME) == (7, 0)
    assert go(pygame.K_END) == (0, 0)
    assert go(pygame.K_HOME, True) == (7, 7)
    assert app.spoken[-1].startswith("29,")
    assert go(pygame.K_END, True) == (0, 7)
    before = len(heard(app, "edge"))
    assert go(pygame.K_END, True) == (0, 7)      # it is there already
    assert len(heard(app, "edge")) == before + 1
    assert app.spoken[-1] == "Blank."
    assert go(pygame.K_LEFT) == (0, 6)           # one step without Control


def test_far_jumps_in_find_the_number(app, monkeypatch):
    app.set_option("Game type", "extended")
    app.start_play("Find the number", 3)
    hold(monkeypatch, False)
    app.key(pygame.K_HOME)
    assert app.now.turned(*app.now.focus) == (7, 0)
    hold(monkeypatch, True)
    app.key(pygame.K_DOWN)
    assert app.spoken[-1] == "Row 1, column 1 from the left."
