# LED Checkers

Checkers for blind and sighted players. The original game plays like
Fidelity's Checker Challenger of 1978: a board with numbers, four red digits,
sixteen keys and two lights that say I WIN and I LOSE. You can play it
entirely by ear, and both kinds of player play the same game by the same
rules.

The extended games have six levels, two players, international draughts with
100 squares, replay and practice.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-checkers/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it. If there is no release yet, run it from
the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This plays like the Checker Challenger by Fidelity of 1978, with its two
levels. You have black and begin.

The dark squares have the numbers 1 to 32. Your men begin on 1 to 12, at the
bottom. Number 1 is in the right corner, and each row counts from right to
left, as you see it.

Type the number of your man and then the number of the square where it goes,
such as 11 15. After a number with one digit press T for To. Enter plays the
move, and Delete clears it.

Men go one square forward, corner to corner. They jump over a man of the other
side to the empty square behind it, and take it. Who can jump must jump, and
jump on with the same man. For a long jump type each square and Enter, or only
the last one.

When you must jump, the arrows start from a man that can jump, and you hear
its square.

A man on the last row becomes a king, and its move ends. Kings also go and
jump backward. Who has no man or no move left loses.

The digits show your move, and then the move of the computer. If the last two
blink, the computer jumps more than once. A light says I WIN or I LOSE; it is
the computer that speaks.

Arrow keys go over the whole board, one square at a time. The light squares
between the dark ones are blank: no man ever stands there. A dark square
without a man is empty. Enter alone goes through all men, as the key PV did.

Control with an arrow key goes to the end of the row or column. Home and End go
to the top left and bottom left corners, and Control with Home and End to the
top right and bottom right corners. The top is where Up Arrow leads, for
white and for black.

You can also move without typing. Press Space on your man to pick it up, go to
another square with the arrows, and press Space to put it down. That plays the
move, without Enter. If the move is not possible, you hear why and are back
where the man stands. Space on the same square puts the man back.

The handheld made no sound, so here you only hear sounds that help blind
players.

| Key | What it does |
|---|---|
| Arrow keys | Go one square, also over the blank ones |
| Control with an arrow key | Go to the end of the row or column |
| Home and End | The top left corner, and the bottom left corner |
| Control with Home and End | The top right corner, and the bottom right corner |
| 0 to 9 | Type the numbers of the squares |
| T or Minus | To: after a number with one digit |
| Space | Pick up a man, and on another square put it down |
| Enter | Play the move that is typed |
| Delete | Clear what is typed |
| W | Who moves, and what is typed |
| L | The last move |
| P and O | Your men, and the other side's men |
| C | Count the men |
| Enter alone | Go through all men on the board |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original game

Options:

- **Level of play:** 1; 2. At first 1. In the original: 1 or 2, as on the
  handheld.
- **Names of the squares:** numbers; rows and columns. At first numbers. The
  usual numbers, or row and column from your left corner.
- **Computer speed:** slow; regular; fast. At first regular. The pause before
  the computer thinks.

### The extended games

- **Checkers:** against the computer, with six levels
- **Checkers for two:** two people at one keyboard, and the board turns around
- **Checkers on a chess grid:** the same as Checkers, but the squares have a
  letter and a number, such as c3
- **International draughts:** 100 squares, flying kings, and you must take the
  most
- **Draughts for two:** the same for two people

Options:

- **Computer's level:** 1; 2; 3; 4; 5; 6. At first 2. In the new games: 1 is
  the easiest, 6 the hardest.
- **Who begins:** you; the computer; by chance. At first you. In checkers
  black begins, in draughts white.
- **Taking back:** allowed; not allowed. At first allowed. A game with a move
  taken back is not a high score.
- **Show moves:** on or off. At first off. The picture marks where the man
  under the cursor can go. V tells it at any time.
- **Names of the squares:** numbers; rows and columns. At first numbers. The
  usual numbers, or row and column from your left corner.
- **Computer speed:** slow; regular; fast. At first regular. The pause before
  the computer thinks.
- **Practice:** Find the shot; Long jumps; Long jumps in draughts; Find the
  number.

## How to play the extended games

Checkers has the rules of the original, and the computer has six levels. In a
game for two the board turns around for each player.

Checkers on a chess grid has the rules of checkers, but every square has a
letter and a number, as in chess. The letters a to h go from left to right and
the numbers 1 to 8 away from you, if you have black. The corner a1 is a dark
square. Black begins on the rows 1 to 3 and white on 6 to 8. If you have
white, the board is turned around, and h8 is your left corner.

Type the square of your man and the square where it goes, such as C 3 D 4, and
press Enter. Or pick the man up with Space, go on with the arrows and put it
down with Space. The arrows also tell the names of the blank squares. C is a
letter of the board here, so M counts the men. The option Names of the squares
does not change this game. A saved game has the usual numbers 1 to 32, so that
other programs can read it.

International draughts has 100 squares, 50 of them with numbers, and 20 men
for each side. White begins. Men also jump backward, and kings go any
distance. You must take as many men as you can. A man that only jumps over the
last row does not become a king.

V tells where the man under the cursor can go, or which men can move if there
is none. L tells the last move, C counts the men and N reads all moves.

U takes your last move back, if the option allows it. Then the game does not
count for the high scores. Page Up and Page Down go back and forward in the
game.

The third time the same board is a draw. So are 40 moves of each side with
kings only and no jump, or 25 in draughts. Draughts has two more draws for a
king alone: see the README.

Q pressed twice resigns. X saves the game as a PDN file, which other programs
can read.

In Find the shot, one move wins two men or more; H shows it. In Long jumps,
play each square of the jump. In Find the number, go to a square by ear and
press Enter.

| Key | What it does |
|---|---|
| Arrow keys | Go one square, also over the blank ones |
| Control with an arrow key | Go to the end of the row or column |
| Home and End | The top left corner, and the bottom left corner |
| Control with Home and End | The top right corner, and the bottom right corner |
| 0 to 9 | Type the numbers of the squares |
| T or Minus | To: after a number with one digit |
| Space | Pick up a man, and on another square put it down |
| Enter | Play the move that is typed |
| Delete | Clear what is typed |
| W | Who moves, and what is typed |
| L | The last move |
| P and O | Your men, and the other side's men |
| C | Count the men |
| V | Where this man can go, or which men can move |
| U | Take back |
| N | All moves of the game |
| Page Up and Page Down | Go through the game |
| Q, twice | Resign |
| X | Save the game as a PDN file |
| H | In the practice: show the answer |
| A to H and 1 to 8 | On the chess grid: type a move, such as C 3 D 4 |
| M | On the chess grid: count the men, instead of C |

## Practice

Practice is in Options, when Game type is extended.

- **Find the shot:** one move wins two men or more; five boards
- **Long jumps:** play a jump over three men or more, square by square
- **Long jumps in draughts:** the same with a flying king
- **Find the number:** learn where the numbers are

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Go one square, also over the blank ones. |
| A | Pick up a man, and on another square put it down. |
| B | Clear what is typed. |
| X | Your men. |
| Y | The other side's men. |
| Left bumper | Who moves, and what is typed. |
| Right bumper | The last move. |
| Left trigger | Count the men. |
| Right trigger | Play the move that is typed. |
| Right stick, left and right | Choose a character. Press the stick to type it. Type the numbers of the squares. |
| Right stick, up and down | Choose one of these, and press the stick to do it: The top left corner; The bottom left corner; To: after a number with one digit. |

### The new games

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Go one square, also over the blank ones. |
| A | Pick up a man, and on another square put it down. |
| B | Take back. |
| X | Your men. |
| Y | The other side's men. |
| Left bumper | Who moves, and what is typed. |
| Right bumper | The last move. |
| Left trigger | Count the men. |
| Right trigger | Where this man can go, or which men can move. |
| Right stick, left and right | Choose a character. Press the stick to type it. Type the numbers of the squares. |
| Right stick, up and down | Choose one of these, and press the stick to do it: The top left corner; The bottom left corner; To: after a number with one digit; Play the move that is typed; Clear what is typed; All moves of the game; Back through the game; Forward through the game; Resign; Save the game as a PDN file; In the practice: show the answer. |

### The chess grid

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Go one square, also over the blank ones. |
| A | Pick up a man, and on another square put it down. |
| B | Take back. |
| X | Your men. |
| Y | The other side's men. |
| Left bumper | Who moves, and what is typed. |
| Right bumper | The last move. |
| Left trigger | Count the men, instead of C. |
| Right trigger | Where this man can go, or which men can move. |
| Right stick, left and right | Choose a character. Press the stick to type it. Type a move, such as C 3 D 4. |
| Right stick, up and down | Choose one of these, and press the stick to do it: The top left corner; The bottom left corner; Play the move that is typed; Clear what is typed; All moves of the game; Back through the game; Forward through the game; Resign; Save the game as a PDN file; In the practice: show the answer. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Checkers`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game. The
  handheld made none, so in the original game there are none.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDCheckersSetup-<version>.exe` with Inno Setup 6. If Inno Setup
is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `rules.py`: the rules of checkers and of draughts, and the notation
- `brain.py`: how the computer looks ahead
- `game.py`: games, draws and practice
- `shots.py`: boards with one winning move
- `handheld.py`: keys, words and sounds of the original
- `tables.py`: keys, words and sounds of the new games
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Checkers is open source under the [MIT License](LICENSE). It is by Ken
Perry and builds on [LED Baseball](https://github.com/krperry/led-baseball)
and [LED Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Fidelity, and contains no
part of its programs, manuals or artwork.
