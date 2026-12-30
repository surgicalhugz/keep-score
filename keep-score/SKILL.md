---
name: keep-score
description: Grade your own work honestly and remember what went wrong, so the same mistake is never made twice. Keeps, for each kind of work, a file of the user's standards and past mistakes, a count of every correction and repeated mistake, and a score out of 100. Use it BEFORE starting work in an area that has a lessons/ folder or a lessons file; whenever the user corrects you, complains or repeats themselves ("no", "still wrong", "you didn't fix it", "I already told you", "again", "that looks bad"); when you finish a piece of work; and whenever they say score, grade, rate yourself, scorecard, lessons, "remember what you did wrong", "learn from this" or "get it right the first time". Works per speciality (animation, gameplay mechanics, physics systems, UI, emails ...) and combines several when one job needs them, so use it too when the user asks for lessons, a skill or a score for one particular kind of work.
---

# Keep score

The user should be able to hand over work and not have to correct it. This measures how close you are, and makes each correction count once instead of over and over.

Two things are kept, in `lessons/` at the root of the project:
- `lessons/<topic>.md`: what the user wants, what went wrong, what works instead. One file for each kind of work (`animation.md`, `emails.md`, `frontend.md`).
- `lessons/scores.json`: every batch of work with its corrections, repeats, time and verdict. Only the script writes it.

If the project already keeps such files under other names, go on using those. Two lists drift apart, and then neither is read.

The script is `scripts/score.py` beside this file; run it from the project's root. `python score.py -h` lists everything.

## The first time in a project
Set it up without a questionnaire; the conversation and the project already say most of it.
1. Pick the topics, as specific as the work is (see "Specific topics, used together").
2. `score.py begin <topic> "..." --with <other topics>` makes the folder and an empty lessons file for each.
   `score.py example` lists ready-made ones (`animation`, `cutscenes`, `level-design` come from real corrections; `physics-systems`, `gameplay-mechanics` are starters). If one fits, `score.py example animation` before `begin` copies it in. It holds somebody else's standards: read it in full, strike what doesn't fit this project, and tell the user that it is a starting point and not theirs yet. What this user said always outranks it.
3. Fill that file from what has already happened: go back through this conversation (and notes the project has) for everything the user corrected, repeated, praised or insisted on. Write it down in their words, with the cause and what worked. Log no old corrections as if you had counted them live; the score starts now.
4. Copy the fitting rows of `references/common-mistakes.md` into the checklist, and write two to five checks that belong to this kind of work: things that can be looked at and answered with yes or no.
5. A yardstick for speed only if the work comes in countable pieces and you have an idea of the time. Otherwise leave it out.
6. Tell the user in two or three lines what is kept, where, and that they need to do nothing but correct you as usual. Then get on with their actual task.

## Specific topics, used together
"Game" is too wide a topic: its list grows long, most of it doesn't fit today's job, and so it gets skimmed. `animation`, `gameplay-mechanics`, `physics-systems`, `level-design`, `ui`, `sound` each stay short and exact. The test: would a specialist in this read the whole list and find nearly all of it useful? If not, split it.

**The user asks for one** ("make this for physics", "I want one for our gameplay mechanics"): make that topic and fill it with what belongs to it: their standards from the conversation and the project, and the checks a specialist would make, such as "does it still work at 30 and at 144 pictures a second" for physics or "can the player tell why he was hit" for mechanics. Mark checks of your own as yours until the user agrees. If they gave only a wide word and the work clearly has several specialities, suggest two to four topics in one line and start with those the current job needs.

**You notice one is missing:** three corrections about the same speciality inside a wider topic are a reason to give it a file of its own. Move them there and say so.

**One job often needs several.** A creature that leaps on somebody is animation and physics and mechanics. Before starting, go through the topics that exist (`ls lessons/`) and take every one the job touches, not only the one the user named:
- `score.py begin animation "leap attack" --with physics-systems gameplay-mechanics`; the first is the main one, the rest are read just the same.
- Read all of their files in full. Where two disagree, the main topic decides, unless the other one is about something breaking; ask if it matters to the user.
- `score.py said "it slides after landing" --topic physics-systems`: a correction goes to the speciality it is about, so each keeps its own score and the weak one shows.
- Two or three are usual. If a job needs five, it is probably several jobs.

**Lessons that should go along to other projects:** when the user asks for a skill of its own for a speciality, make `<topic>-lessons/SKILL.md` in their skills folder: a description that names when to use it, then the content of the lessons file without what only holds in this project. In a project that has both, use both; new lessons go into the project's file first, and what proves to be general moves to the skill.

## Read in full
Work begins after the reading, not during it. First list what this job needs, then read each of them from the first line to the last:
- `lessons/<topic>.md` of **every** topic it touches
- what those files point to (a guide, a checklist, a style sheet), and the project's own instructions
- the documents the user named or attached for this job

The one line that would have saved the job is usually in the part that was skipped, so a search hit, a summary, the first page or your memory of it doesn't count as having read it.
- Tools often show only a part of a long file. Compare with the number of lines (`score.py begin` prints it for the lessons) and go on in pieces until the end.
- Read it again when it has changed, or when your earlier conversation was shortened or summarised: then you no longer have it, only the feeling of it.
- If something can't be read or is missing, say so before you start instead of working around it.
- Finish the same way: go through the whole checklist, not the points that come to mind.

In full means every document the job needs, not every file there is. If a needed one is too long to read each time, that is a reason to split or shorten it, not to skim it.

## Before you start
1. Read every document this job needs, each one completely (see "Read in full"). Most repeated mistakes happen because it was written down and nobody looked. If this kind of work is new, also read `references/common-mistakes.md` once.
2. `score.py begin <topic> "what you are about to do" --items N` (with `--with` for the other topics) starts the clock and prints the last score, the mistakes that keep coming back and the open faults. Say in one line which of them could bite this time.

## When the user corrects you
In the same turn, before or right after the fix:
1. Log it in **their** words: `score.py said "the hands go through the table"`. Add `--topic` if it is about another topic of this job than the main one, and `--repeat` if the lessons file already had it or they have told you before. It goes to the latest batch, also a finished one: a correction belongs to the work that caused it, not to the fix.
2. Write the lesson into `lessons/<topic>.md`: what was said, the real cause, what works. "Be more careful" is not a lesson, since nobody can check it. "Take the hand's direction from the shoulder, not the elbow" is.
3. Look for the same fault everywhere else. The thing they named is an example of its kind, rarely the only one.

A request for something new is not a correction. If you can't tell, ask yourself whether they'd have needed to say it had you done the work well.

## Before you show anything
Go through the checklist in the lessons file and look at the result the way the user will: the real thing, full size, moving if it moves, in the place they use it. Tell them the faults you know about before they find them.

## When you finish
1. `score.py end --note "what cost time"`. If you didn't start the clock, give `--minutes N`; it is then marked as an estimate. Never write a guess down as if it were measured.
2. Move what you learned into the lessons file, also what went wrong without the user noticing. Take repaired faults off the open list, put new ones on.
3. Give the score in one line, not a report. Until the user has judged the work it is provisional, so say that.

When they do judge it, `score.py verdict good|ok|poor "their words"`. Silence or moving on to the next thing is not "good"; leave it open.

## The score
- **Hands-off** starts at 100. Each correction costs 8, one that repeats a known lesson 16. A repeat costs double because the first correction was already paid for.
- **Speed** counts only if the topic has a yardstick: `score.py topic animation --unit motion --good 3 --bad 30` means 3 minutes each is full marks, 30 is none. Then the score is 70 % hands-off and 30 % speed. Speed means less of your time spent, never less care.

The number only helps if it is honest. Count what they said, not what you meant; don't fold five corrections into one; don't start a fresh batch to leave bad marks behind; and when you find an old entry was wrong, `score.py fix` it and tell them. A falling score is worth saying out loud, together with the reason.

## Keeping the lessons file useful
It is read before every job, so it has to stay short enough to be read:
- The user's own words where they are clear, with the cause and the cure beside them.
- Merge entries that say the same. Drop what no longer applies. Past about 300 lines, split it by theme.
- A mistake that came back twice moves to the checklist at the top, or better, into a script or test that catches it by itself. A check that runs beats a rule that has to be remembered.

So that later sessions find it, put one line in the project's CLAUDE.md and mention that you did: `Before <kind of work>: read lessons/<topic>.md. After a correction: add it there and log it (skill keep-score).` What holds for this user in every project belongs in your memory as well.
