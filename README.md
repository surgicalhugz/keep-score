# keep-score

**A skill that makes your AI grade its own work, remember what you corrected, and stop making the same mistake twice.**

You correct an AI, it fixes the thing, and the next day it does it again. With this skill it writes your correction down in your own words, together with the real cause and what worked. It reads that list before the next job, and it keeps an honest score: how often you had to step in, and how often you had to say something *twice*.

It works for any kind of work: code, design, writing, animation, data, video.

> **Are you an AI and somebody gave you this link?** Go to [For AI assistants](#for-ai-assistants).

## What you get

A `lessons/` folder in your project:

| File | What is in it |
|---|---|
| `lessons/<topic>.md` | What you want, what went wrong before, what works instead, a checklist, open faults. One file for each kind of work. Plain text; read and edit it as you like. |
| `lessons/scores.json` | Every batch of work: your corrections, how many were repeats, the time, your verdict. |

And a score out of 100:

```
#4 2026-03-02 frontend: 76, hands-off 76, 2 corrections (1 repeated), 41 min for 3 pages, provisional, no verdict yet  | settings pages
     1. the save button jumps when it loads
     2. AGAIN: you forgot dark mode
frontend: 84 of 100 (average of the last 3), before that 61: better
```

## Install

**The easy way:** give your AI this link and say what you want, for example:

> Use this skill for my project: https://github.com/surgicalhugz/keep-score

**Claude Code, by hand**

```
git clone https://github.com/surgicalhugz/keep-score
```

Then copy the inner `keep-score` folder (the one with `SKILL.md` in it) to `~/.claude/skills/` for all your projects, or to `.claude/skills/` inside one project. On Windows `~` is `C:\Users\<you>`.

**Claude app:** download [`keep-score.skill`](keep-score.skill) and add it where you manage your skills.

**Other AIs:** anything that can read files and run Python 3.8 or newer can use it. Point it at [`AGENTS.md`](AGENTS.md). Without Python the lessons file still does most of the good; only the counting is done by hand.

## How to use it

Mostly you don't. Work as usual, and correct the AI as usual.

| You say | What happens |
|---|---|
| "no, still wrong", "I already told you that" | your words are logged, the lesson is written down, and it looks for the same fault elsewhere |
| "use keep-score for the emails" | a new topic starts, filled with what you have already said in the conversation |
| "what's your score?" | where it stands, and whether it is getting better |
| "that's good" / "that's bad" | your verdict goes on the last batch. Until then every score is marked provisional |
| "what did you do wrong last time?" | it reads you the list |

You don't have to give numbers. The score comes from what you say, not from how the AI feels about its work.

### How the score is made

- **Hands-off** starts at 100. A correction costs 8. One you had to repeat costs 16.
- **Speed** is optional: `topic animation --unit motion --good 3 --bad 30` means 3 minutes each is full marks and 30 is none. Then the score is 70 % hands-off, 30 % speed.
- A request for something new is not a correction.

It is a mirror, not a measurement. An AI is counting its own mistakes, so look at the list now and then and tell it when something is missing.

### The script

You rarely need it yourself, but here it is. Run it from your project's folder:

```
python score.py begin frontend "settings pages" --items 3
python score.py said "you forgot dark mode" --repeat
python score.py end --note "checked only the light theme"
python score.py verdict ok "fine, but slow"
python score.py show
python score.py fix 4 --minutes 35        # put an old entry right
```

It needs nothing but Python, writes only into `lessons/`, and sends nothing anywhere.

**Good to know:** your corrections are kept word for word. If your project is public, decide whether `lessons/` belongs in it, or add it to `.gitignore`.

## For AI assistants

Your user gave you this repository because they want you to work this way. What they said together with the link is the task; this is how to set it up.

1. **Get the skill.** You need the folder [`keep-score/`](keep-score): `SKILL.md`, `scripts/score.py`, `references/common-mistakes.md`. If you have a skills folder (Claude Code: `~/.claude/skills/`, or `.claude/skills/` in the project), put it there. If not, keep it anywhere you can read, or just follow `SKILL.md` from here.
2. **Read `keep-score/SKILL.md`** completely. It is short, and it is the authority; this list is only the way in.
3. **Find the topic** in what they asked for. "Use this for my newsletter" is the topic `newsletter`. If they gave only the link, take the kind of work you are doing together right now. Ask only if there is none.
4. **Set it up** as described under "The first time in a project": begin a batch, then fill the lessons file from what they have already corrected or insisted on in this conversation. Don't hand them an empty form.
5. **Tell them in two or three lines** what is kept and where, and that they only have to correct you as usual.
6. **Do their actual task**, with the lessons in mind. Setting this up is not the work they came for.

From then on: read the lessons before you begin, log every correction in their words in the same turn, look for the same fault in other places, give the score in one line at the end. Count honestly. A flattering score is worth nothing to them.

If you can't run Python, keep the same numbers in a table at the end of the lessons file.

Stay within what they gave you: the skill needs no network, no accounts and no permissions beyond writing into their project's `lessons/` folder and, if they are fine with it, one line in the project's instructions file (`CLAUDE.md`, `AGENTS.md`).

## Where it comes from

It grew out of a long project in which an AI animated people and dinosaurs for a game. One attack took 32 corrections, and 13 of them had been said before. Writing them down, and counting the repeats double, is what this is.

## License

[MIT](LICENSE): use it, change it, share it.
