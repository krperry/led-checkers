"""The rules of checkers and draughts, and the computer's search."""
import random

import pytest

import shots
from brain import LEVELS, WIN, Brain
from rules import (BLACK, ENGLISH, INTERNATIONAL, WHITE, Position, different,
                   perft, place, read)


def moves(p):
    return sorted(p.write(m) for m in p.moves())


# Numbers that programs all over the world agree on
@pytest.mark.parametrize("rules, counts", [
    (ENGLISH, (7, 49, 302, 1469, 7361, 36768)),
    (INTERNATIONAL, (9, 81, 658, 4265, 27117))])
def test_the_number_of_ways_to_move(rules, counts):
    p = Position(rules)
    for depth, count in enumerate(counts, 1):
        assert perft(p, depth) == count
    assert p.key == Position(rules).key


def test_the_start():
    p = Position()
    assert p.side == BLACK and len(p.men(BLACK)) == len(p.men(WHITE)) == 12
    assert moves(p) == ["10-14", "10-15", "11-15", "11-16", "12-16", "9-13",
                        "9-14"]
    p = Position(INTERNATIONAL)
    assert p.side == WHITE and len(p.men(WHITE)) == 20


def test_all_squares_are_dark():
    for size in (8, 10):
        spots = [place(s, size) for s in range(size * size // 2)]
        assert len(set(spots)) == size * size // 2
        assert all((row + column) % 2 for row, column in spots)
        assert place(size // 2 - 1, size) == (0, size - 1)


def test_who_can_jump_must_jump():
    p = read("B:W18,32:B14,1")
    assert moves(p) == ["14x23"]


def test_men_do_not_jump_backward_in_checkers_but_in_draughts():
    assert moves(read("B:W10,30:B14")) == ["14-17", "14-18"]
    assert moves(read("B:W18,50:B23", INTERNATIONAL)) == ["23x12"]


def test_a_long_jump_goes_to_its_end():
    p = read("B:W10,18,27:B6")
    jump, = p.moves()
    assert [s + 1 for s in jump[0]] == [6, 15, 22]
    p = read("B:W9,18:B6,1")
    assert "6x13" in moves(p)


def test_two_ways_to_the_same_square_are_written_out():
    p = read("B:W6,7,14,15:BK2")
    assert moves(p) == ["2x11x18x9x2", "2x9x18x11x2"]
    assert different(p.moves()) == 1


def test_a_new_king_ends_its_jump():
    # 22 jumps to 31 and is crowned; as a king it could jump on
    p = read("B:W26,27:B22")
    jump, = p.moves()
    assert p.write(jump) == "22x31"
    p.make(jump)
    assert p.cells[30] == 2 and p.cells[26] == -1


def test_in_draughts_a_man_that_jumps_on_is_no_king():
    # it touches the last row and jumps backward to 39
    p = read("B:W42,43,1:B37", INTERNATIONAL)
    jump, = p.moves()
    assert [s + 1 for s in jump[0]] == [37, 48, 39]
    p.make(jump)
    assert p.cells[38] == 1


def test_flying_kings():
    p = read("W:WK46:B50,1", INTERNATIONAL)
    assert len(p.moves()) == 9
    p = read("W:WK46:B28,1", INTERNATIONAL)
    assert moves(p) == ["46x10", "46x14", "46x19", "46x23", "46x5"]
    # not over two men in a row
    p = read("W:WK46:B28,23", INTERNATIONAL)
    assert not any(taken for _, taken in p.moves())


def test_the_most_men_must_be_taken():
    p = read("W:W33,40:B29,34,24", INTERNATIONAL)
    counts = {len(taken) for _, taken in p.moves()}
    assert len(counts) == 1
    p = read("B:W17,18,26:B14", ENGLISH)     # free to choose in checkers
    assert {len(taken) for _, taken in p.moves()} == {1, 2}


def test_making_and_unmaking_keeps_everything():
    for rules in (ENGLISH, INTERNATIONAL):
        for seed in range(15):
            p, dice, keys = Position(rules), random.Random(seed), []
            for _ in range(120):
                options = p.moves()
                if not options:
                    break
                keys.append(p.key)
                move = dice.choice(options)
                before = len(p.men(-p.side))
                p.make(move)
                assert len(p.men(p.side)) == before - len(move[1])
                assert read(p.text(), rules).key == p.key
            while keys:
                p.unmake()
                assert p.key == keys.pop()


# ---- the computer ----------------------------------------------------------
def test_both_colours_are_worth_the_same():
    p = read("B:W21,K30:B1,10,K15")
    q = Position(ENGLISH, [-piece for piece in reversed(p.cells)], WHITE)
    assert Brain(p, LEVELS[1]).value() == Brain(q, LEVELS[1]).value()


def test_it_finds_the_shots():
    for text in shots.SHOTS[:10]:
        p = read(text)
        assert Brain(p, LEVELS[3]).choose() == shots.shot(p)
        assert p.text() == text


def test_it_wins_a_won_ending():
    p = read("W:WK18,K19:BK1")
    brain = Brain(p, LEVELS[4])
    brain.choose()
    assert brain.score > 100
    p = read("B:BK14,K15:W32,28")
    assert Brain(p, LEVELS[3]).choose() in p.moves()


def test_the_same_seed_gives_the_same_move():
    assert len({Brain(Position(), LEVELS[2], 5).choose()
                for _ in range(3)}) == 1


@pytest.mark.parametrize("rules, high", [(ENGLISH, 2), (INTERNATIONAL, 1)])
def test_a_higher_level_wins_more(rules, high):
    points = 0
    for seed in range(6):
        p, dice, seen = Position(rules), random.Random(seed), []
        strong = WHITE if seed % 2 else BLACK
        for ply in range(200):
            options = p.moves()
            if not options or seen.count(p.key) > 1:
                break
            seen.append(p.key)
            level = LEVELS[high if p.side == strong else 0]
            p.make(dice.choice(options) if ply < 4 else Brain(
                p.copy(), level, ply, seen).choose())
        if not p.moves():
            points += 1 if p.side != strong else -1
    assert points >= 3 and WIN


def test_each_shot_has_one_answer():
    assert len(set(shots.SHOTS)) == len(shots.SHOTS) == 30
    for text in shots.SHOTS:
        p = read(text)
        move = shots.shot(p)
        assert move and not move[1]
        # play it out: at least two men are won
        now, side = shots.count(p, p.side), p.side
        p.make(move)
        for step in shots.best_line(p, shots.DEEP)[1]:
            p.make(step)
        assert shots.count(p, side) >= now + 4 or not p.moves()
