# Research

The original is the Checker Challenger by Fidelity Electronics, sold from
1978. There were two versions: this one with two levels, and one with four.
Notes by the MAME project tell its keys, digits, lights and what the manual
says about blinking. We found no manual to read, so some things are guesses.

## Sources

Read in December 2026:

- **Keys, digits, levels and lights:** the notes and the [layout in
  MAME](https://github.com/mamedev/mame/blob/master/src/mame/layout/fidel_cr.lay),
  in the public domain. No program code was used.
- **Rules of checkers:** the [World Checkers and Draughts
  Federation](https://wcdf.net/rules.htm)
- **Rules of draughts:** the [World Draughts
  Federation](https://www.fmjd.org/)
- **Numbers for the tests:** counts of moves that authors of programs publish
  and agree on

## How the original plays

| Fact | Finding | Source |
|---|---|---|
| Keys | RE, CL, TO, EN, LV, PV and 0 to 9 | MAME |
| Digits | two under FROM and two under TO | MAME |
| Lights | I WIN and I LOSE | MAME |
| Squares | 1 to 32 | MAME, rules |
| Long jumps | the digits under TO blink when the computer jumps twice | manual, as MAME tells it |
| Levels | two | MAME |
| Sound | none | MAME |

## Guesses and choices

- That you have black and begin.
- How you typed your own long jump. Here you type each square, or only the
  last.
- What PV showed. Here it goes through all men, one by one.
- How strong each level is, and how long the computer thinks. Here it needs
  less than a second.
- The colours of the case, and the exact place of the board beside the keys.

## Not in the original

- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.
- The men move by themselves in the picture. On the old board people moved
  them by hand.
- Arrows, spoken squares and moves, and the questions
- Checkers on a chess grid. There a1 is the left corner of black, who begins
- Space to choose a square, and a reason when a move is refused

Checkers: black begins. Who can jump must jump, with any man and any way, but
to the end. A man that becomes a king stops there.

Checkers is a draw when the same board comes for the third time, or after 40
moves of each side with kings only and no jump. The federation lets a player
claim this; here it comes by itself.

Draughts: white begins, men also jump backward, kings fly, and you must take
the most men. Taken men leave the board after the jump, and no man is jumped
twice.

Draughts is a draw when the same board comes for the third time, or after 25
moves of each side with kings only and no jump. If a king stands alone against
three with a king among them, it is a draw after 16 moves of each side, and
against two or one after 5.

In a PDN file, 1-0 means that the side which began has won.

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. The manual
and pictures were only used to learn how it plays and what it looks like.
