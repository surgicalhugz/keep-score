# Instructions for AI agents

This repository holds one skill, `keep-score`: grade your own work honestly, log every correction of the user, and read the past mistakes before the next job.

**Using it for a user:** follow "For AI assistants" in [README.md](README.md), then [keep-score/SKILL.md](keep-score/SKILL.md).

In short, from the project's root (`S` is the path to `keep-score/scripts/score.py`):

| When | Do |
|---|---|
| Before work | see which topics in `lessons/` the job touches, read each file and what it points to **from the first line to the last**, then `python S begin <main topic> "what" --items N --with <other topics>` |
| The user corrects you | `python S said "their words"` (`--topic T` if it is about another topic than the main one, `--repeat` if it was said or written before); write cause and cure into the lessons file; look for the same fault elsewhere |
| Work is finished | `python S end --note "what cost time"`; give the score in one line, provisional until they judge it |
| They judge it | `python S verdict good\|ok\|poor "their words"` |
| They ask for the score | `python S show` |

Keep topics specific (`animation`, `physics-systems`, `gameplay-mechanics`, not `game`) and combine them. If the user asks for one for a speciality, make it, filled with their standards and a specialist's checks.

`python S example` lists ready-made lists to start from, `python S example animation` copies one into the project. They are somebody else's standards: read in full, strike what doesn't fit, and what your user says outranks them.

**Changing this repository:** `score.py` stays one file without dependencies, for Python 3.8 and up. `keep-score.skill` is a zip of the `keep-score/` folder; pack it again after a change. Keep `SKILL.md` short enough to be read every time.
