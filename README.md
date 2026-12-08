# project-py

## Featured game · Last Relay

[Download the standalone game](https://raw.githubusercontent.com/mrinal788011-ai/project-py/main/last-relay/index.html) and open the saved HTML file in a browser, or open `last-relay/index.html` after cloning. No installation or internet connection is needed to play.

Deliver power cells across three districts while an interceptor tracks your route. Move with WASD, arrow keys, or the on-screen pad. Press X to freeze the drone for two of its moves and P to pause. Return to each depot with every cell and try to beat your best turn count.

## Python mini-projects

Three standalone Python mini-projects for the terminal. Each runs with Python 3.8+ and the standard library.

| Project | Try it | What it does |
| --- | --- | --- |
| [Maze solver](maze.py) | `python maze.py` | Uses breadth-first search to mark a shortest route with stars and report its length. |
| [Word statistics](word_stats.py) | `python word_stats.py` | Counts total and unique words and prints the five most frequent words. |
| [Binary quiz](binary_quiz.py) | `python binary_quiz.py --rounds 5` | Tests four-bit binary-to-decimal conversion and scores your answers. |

Run these commands from the repository directory. On Windows you can use `py` in place of `python`.

## Custom inputs

- **Maze solver** accepts a map file, for example `python maze.py map.txt`. Make a rectangular grid with one start (`S`), one goal (`G`), open tiles (`.`) and walls (`#`). Movement is horizontal or vertical.
- **Word statistics** accepts a UTF-8 file, for example `python word_stats.py notes.txt`. In typed-text mode, enter a line and press Enter. Try `Play, learn, play!` to get three words and two unique words.
- **Binary quiz** accepts 1–16 rounds. Use `python binary_quiz.py --rounds 3 --seed 42` to replay the same questions.
