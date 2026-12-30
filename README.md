# keep-score

**A skill that makes your AI grade its own work and remember what you corrected, so that you don't have to say it twice.**

You correct an AI, it fixes the thing, and the next day it does it again. With this skill it writes your correction down in your own words, together with the real cause and what worked. It reads that list before the next job, and it keeps an honest score: how often you had to step in, and how often you had to say something *twice*.

It works for any kind of work: code, design, writing, animation, data, video. **Ask for it as specifically as you can**, like "for animation" or "for our physics system", and it uses several together when a job needs them. [More on that below.](#make-it-specific-and-combine)

> **Are you an AI and somebody gave you this link?** Go to [For AI assistants](#for-ai-assistants).

## What you get

A `lessons/` folder in your project:

| File | What is in it |
|---|---|
| `lessons/<topic>.md` | What you want, what went wrong before, what works instead, a checklist, open faults. One file for each kind of work. Plain text; read and edit it as you like. |
| `lessons/scores.json` | Every batch of work: your corrections, how many were repeats, the time, your verdict. |

And a score out of 100, for example:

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

## Make it specific, and combine

One big list for "my game" helps little: most of it doesn't fit today's job. Ask for one for each speciality instead:

> Use https://github.com/surgicalhugz/keep-score for **animation**: people and creatures, how they move and attack.

> Make one for our **gameplay mechanics**, and one for the **physics systems**.

> Split what we have for "game" into animation, physics and UI.

Each gets its own list, its own checks and its own score, so you also see *where* the AI is weak.

| Speciality | What such a list might check |
|---|---|
| `animation` | weight, feet that don't slide, nothing passes through anything, looked at in motion and not only as pictures |
| `gameplay-mechanics` | the player understands why something happened, no way to get stuck, feels right with a pad too |
| `physics-systems` | same result at 30 and at 144 pictures a second, nothing shoots off, comes to rest |
| `ui` | keyboard works, dark mode, long words, small screens |
| `newsletter` | your tone, length, one thing to do for the reader |

**They work together.** A creature that leaps on somebody is animation *and* physics *and* mechanics. The AI reads all the lists a job touches, each from the first line to the last, and files each correction under the one it belongs to. You can name them ("use animation and physics for this"), but you don't have to: it is told to look for the ones that fit.

A list that has proven itself can become a skill of its own that goes with you to other projects: "make our animation lessons a skill of their own".

## Try it: examples

Five lists to start from, in [`keep-score/examples/`](keep-score/examples):

| Example | Where it comes from |
|---|---|
| [`animation`](keep-score/examples/animation.md) | **Real.** An AI animated people and dinosaurs for a game; every line is something the user had to say, with what finally worked |
| [`cutscenes`](keep-score/examples/cutscenes.md) | **Real.** From a cinematic of a minute and a half: camera, light, faces, sound |
| [`level-design`](keep-score/examples/level-design.md) | **Real.** From a suburb of over a thousand houses one can walk into |
| [`physics-systems`](keep-score/examples/physics-systems.md) | A starter: a specialist's checks and a few real mistakes |
| [`gameplay-mechanics`](keep-score/examples/gameplay-mechanics.md) | A starter: a specialist's checks and a few real mistakes |

Paste one of these to your AI:

> Use https://github.com/surgicalhugz/keep-score for animation. Start from its animation example, then make me a walk cycle for my character and check it against the list before you show me.

> Use https://github.com/surgicalhugz/keep-score. We are making a grappling hook, so combine gameplay-mechanics and physics-systems and start from the examples. Ask me what feels wrong, and log it.

> Use https://github.com/surgicalhugz/keep-score for my newsletter. There is no example for that, so make the list from the mails I corrected above.

> Take the cutscenes example from https://github.com/surgicalhugz/keep-score and tell me which of its points my last video breaks.

By hand, from your project's folder:

```
python score.py example                 # which ones there are
python score.py example animation       # copies it to lessons/animation.md
python score.py begin animation "walk cycle" --with physics-systems
```

It never writes over a list you already have. An example is somebody else's taste: strike what doesn't fit, and let your own corrections take over.

**What that looks like**

```
You:  use keep-score for animation, start from the example. make him pick up the crate
AI:   Copied the animation list (65 lines, read in full) and struck two lines about attacks.
      The one that could bite here: hands that don't really hold.            [works]
      Here it is. Known fault: his left thumb doesn't touch the crate yet.
You:  the crate slides in his hands when he turns
AI:   Logged. Cause: the crate followed the wrist from the last picture. It is locked to the
      hand in the same picture now; the lamp and the bucket had the same fault, fixed too.
      animation: 92, 1 correction, provisional until you say it is good.
```

*(This conversation is made up. The numbers below are real.)*

How it went in the project the animation list comes from, all of it, counted by the AI itself:

| Work | Motions | Corrections | Said before |
|---|---|---|---|
| The first attack | 8 | 32 | 13 |
| Everything else before the list existed | 46 | 11 | 4 |
| Everything after it | 43 | 11 | 8 |

Read that honestly: nothing was ever as bad as the first attack again, but the list alone did **not** make the repeats go away. Old mistakes came back in new kinds of work, because the list was there and not read closely enough, or a rule stood in it that nobody checked. That is why this skill insists on three things: every needed list is read in full, topics are narrow enough to be read, and a mistake that came back twice becomes a check that runs by itself. It is one project's story, not a proof, and most of that work the user never judged at all.

## How to use it

Mostly you don't. Work as usual, and correct the AI as usual.

| You say | What happens |
|---|---|
| "no, still wrong", "I already told you that" | your words are logged, the lesson is written down, and it looks for the same fault elsewhere |
| "use keep-score for the physics" | a new topic starts, filled with what you have already said in the conversation |
| "use animation and physics for this" | both lists are read, and each correction goes to the right one |
| "what's your score?" | where it stands, and whether it is getting better |
| "that's good" / "that's bad" | your verdict goes on the last batch. Until then every score is marked provisional |
| "what did you do wrong last time?" | it reads you the list |

You don't have to give numbers. The score comes from what you say, not from how the AI feels about its work.

### It has to read everything it needs

The skill tells the AI to read every document a job needs **completely** before it starts: the lists of all topics involved, whatever they point to, the project's instructions, and the documents you named. No skimming, no stopping after the first page, no working from memory, and it reads them again after a long conversation has been shortened. The script prints how many lines each list has, so a half-read one is noticed. What can't be read has to be told to you first.

If you have doubts, ask: "did you read all of it?"

### How the score is made

- **Hands-off** starts at 100. A correction costs 8. One you had to repeat costs 16.
- **Speed** is optional: `topic animation --unit motion --good 3 --bad 30` means 3 minutes each is full marks and 30 is none. Then the score is 70 % hands-off, 30 % speed.
- A request for something new is not a correction.

It is a mirror, not a measurement. An AI is counting its own mistakes, so look at the list now and then and tell it when something is missing.

### The script

You rarely need it yourself, but here it is. Run it from your project's folder:

```
python score.py begin frontend "settings pages" --items 3
python score.py begin animation "leap attack" --with physics-systems gameplay-mechanics
python score.py said "you forgot dark mode" --repeat
python score.py said "it slides after landing" --topic physics-systems
python score.py end --note "checked only the light theme"
python score.py verdict ok "fine, but slow"
python score.py show
python score.py fix 4 --minutes 35        # put an old entry right
```

It needs nothing but Python, writes only into `lessons/`, and sends nothing anywhere.

**Good to know:** your corrections are kept word for word. If your project is public, decide whether `lessons/` belongs in it, or add it to `.gitignore`.

## For AI assistants

Your user gave you this repository because they want you to work this way. What they said together with the link is the task; this is how to set it up.

1. **Get the skill.** You need the folder [`keep-score/`](keep-score): `SKILL.md`, `scripts/score.py`, `references/common-mistakes.md`, `examples/`. If you have a skills folder (Claude Code: `~/.claude/skills/`, or `.claude/skills/` in the project), put it there. If not, keep it anywhere you can read, or just follow `SKILL.md` from here.
2. **Read `keep-score/SKILL.md` completely**, first line to last. It is the authority; this list is only the way in. The same goes for every other document the job needs: all of it, before you start.
3. **Find the topics**, as specific as their work. "Use this for my newsletter" is `newsletter`; "for my game" is too wide, so suggest a few specialities (`animation`, `physics-systems`, `gameplay-mechanics`, ...) and start with those today's job needs. If they gave only the link, take the kind of work you are doing together right now. Ask only if there is none. When a job touches several topics, use all of them together (`--with`).
4. **Set it up** as described under "The first time in a project": if one of the `examples/` fits, start from it and strike what doesn't suit them; begin a batch, then fill the lessons file from what they have already corrected or insisted on in this conversation. Don't hand them an empty form.
5. **Tell them in two or three lines** what is kept and where, and that they only have to correct you as usual.
6. **Do their actual task**, with the lessons in mind. Setting this up is not the work they came for.

From then on: before every job look which topics it touches and read all of those lessons in full, with everything they point to, log every correction in their words in the same turn, look for the same fault in other places, give the score in one line at the end. Count honestly. A flattering score is worth nothing to them.

If you can't run Python, keep the same numbers in a table at the end of the lessons file.

Stay within what they gave you: the skill needs no network, no accounts and no permissions beyond writing into their project's `lessons/` folder and, if they are fine with it, one line in the project's instructions file (`CLAUDE.md`, `AGENTS.md`).

## Where it comes from

It grew out of a long project in which an AI animated people and dinosaurs for a game. One attack took 32 corrections, and 13 of them had been said before. Writing them down, and counting the repeats double, is what this is.

## License

[MIT](LICENSE): use it, change it, share it.
