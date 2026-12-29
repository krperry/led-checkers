# Testing

## Automatic tests

    uv run pytest

- `tests/test_rules.py`: all rules with known numbers, the search and the
  shots
- `tests/test_game.py`: whole games, draws, practice, and the keys and words
- `tests/test_shell.py`, `tests/test_menu.py` and
  `tests/test_sound_switches.py`: menus, settings, speech, stopping, high
  scores and missing sound devices

They use dummy sound and video devices, and also run on GitHub for every push.
The build script starts the compiled game with `--self-test`, which checks its
files, its sound device and its speech libraries.

## What the tests of this game cover

- The number of ways to move from the start, six moves deep in checkers and
  five in draughts
- Jumps that must be made, long jumps, and two ways to one square
- New kings, flying kings, and taking the most men
- All draws, and losing without a man
- That making and unmaking moves changes nothing, in long random games
- That a higher level wins more often
- That the words name every man on the board

## Tests that need a person

None of these had been done when version 1.0.0 was made.

- [ ] JAWS: every menu, a whole game, every question key
- [ ] NVDA: the same
- [ ] Windows speech with no screen reader running: the same
- [ ] A Monarch or another braille display
- [ ] Learn the sounds from scratch with ACCESSIBILITY.md
- [ ] A whole game in mono with one ear
- [ ] A whole game by keyboard with the screen off
- [ ] A blind and a sighted player taking turns
- [ ] Whether any sound is unpleasant, too loud or hides another
- [ ] Install, play and uninstall on a clean computer
- [ ] High contrast and full screen, by a player with low vision

## Known limits

- The delay from a key press to the sound was not measured.
- The installer is not signed.
- Linux and macOS have not been tried.
- The computer plays well for a hobby program, but strong club players will
  beat it.
