# Scrabble counter

Scores a word the way Scrabble does, in English, French, Spanish or Italian.

```bash
python3 score.py QUIZ            # The word 'QUIZ' (EN) scores 22 points
python3 score.py CHEVAL -l FR    # The word 'CHEVAL' (FR) scores 14 points
python3 score.py JAZZ --double   # double word score
```

Tests: `pytest` (or `uv run --with pytest pytest`).

This repository is a git exercise for the *Advanced Programming for Economists* course
(Université de Strasbourg): <https://knuxv.github.io/cours-agents/exercises/>.
