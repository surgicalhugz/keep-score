#!/usr/bin/env python3
"""Keeps score of one's own work: corrections, repeated mistakes, time, the user's verdict.

  score.py begin TOPIC "what"  [--items N] [--with T2 T3]  start a batch and the clock; shows what to watch for
                                                      (--with: other topics this work needs too)
  score.py said "their words"  [--repeat] [--topic T] [--batch N]   a correction by the user (default: the latest
                                                      batch, and its main topic)
  score.py end  [--items N] [--minutes M] [--note ..] finish; without a clock --minutes counts as an estimate
  score.py verdict good|ok|poor ["their words"]       only what the user really said
  score.py fix BATCH [--items N] [--minutes M] [--note ..] [--drop K]   put an old entry right (K: which correction)
  score.py topic TOPIC [--unit motion] [--good 3 --bad 30]              minutes for one: full marks, no marks
  score.py show [TOPIC]                               all batches and where things stand
  score.py example [NAME] [--as TOPIC]                the ready-made lists; with a name: copy it into the project to start from

Files are kept in ./lessons (another place: --dir). Needs nothing but Python 3.8.
"""
import argparse, datetime, json, os, re, sys

EACH, AGAIN = 8, 8  # what a correction costs, and what it costs on top when it repeats a known lesson
START = """# {t}: what the user wants, and what went wrong before

Read all of it before starting. Add to it in the same turn in which something is corrected or learned.

## What the user wants (their words)

## Before showing anything: all of these must be yes
1. Looked at closely, the way the user will see it?
2. Read the mistakes below again: is any of them in it?

## Mistakes, and what works instead
| What was said | What it really was | What works |
|---|---|---|

## Open faults
"""

def now(): return datetime.datetime.now().replace(microsecond=0)

class Book:
    def __init__(self, folder):
        self.dir, self.path = folder, os.path.join(folder, 'scores.json')
        self.d = {'topics': {}, 'batches': []}
        if os.path.exists(self.path):
            with open(self.path, encoding='utf-8') as f: self.d = json.load(f)
    def save(self):
        os.makedirs(self.dir, exist_ok=True); tmp = self.path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f: json.dump(self.d, f, indent=1, ensure_ascii=False)
        os.replace(tmp, self.path)
    def batch(self, n=None):
        b = self.d['batches']
        if not b: sys.exit('no batch yet: score.py begin TOPIC "what"')
        if n is None: return b[-1]
        for x in b:
            if x['id'] == n: return x
        sys.exit(f'there is no batch {n}')
    def lessons(self, topic): return os.path.join(self.dir, topic + '.md')
    def score(self, b, topic=None):
        """Of the whole batch, or only what it says about one of its topics."""
        c = [x for x in b['said'] if topic is None or x.get('topic', b['topic']) == topic]; hands = max(0, 100 - EACH * len(c) - AGAIN * sum(x['repeat'] for x in c)); t = self.d['topics'].get(b['topic'], {})
        if not t.get('bad') or b.get('minutes') is None or topic not in (None, b['topic']): return hands, hands, None
        each = b['minutes'] / max(1, b['items']); speed = max(0, min(100, (t['bad'] - each) / (t['bad'] - t['good']) * 100)); return .7 * hands + .3 * speed, hands, speed

def topics(b): return [b['topic']] + b.get('with', [])

def line(k, b):
    s, hands, speed = k.score(b); rep = sum(x['repeat'] for x in b['said']); unit = k.d['topics'].get(b['topic'], {}).get('unit', 'item'); parts = [f"#{b['id']} {b['began'][:10]} {' + '.join(topics(b))}: {s:.0f}", f"hands-off {hands}"]
    if speed is not None: parts.append(f"speed {speed:.0f}")
    parts.append(f"{len(b['said'])} correction{'s' if len(b['said']) != 1 else ''}" + (f" ({rep} repeated)" if rep else ''))
    if b.get('minutes') is not None: parts.append(f"{b['minutes']:g} min{'' if b['timed'] else ' (estimate)'} for {b['items']} {unit}{'s' if b['items'] != 1 else ''}")
    parts.append(b['verdict']['is'] if b.get('verdict') else 'still running' if not b.get('ended') else 'provisional, no verdict yet'); return ', '.join(parts) + f"  | {b['what']}"

def stand(k, topic):
    """Where things stand in one topic: average of the last three, and whether it is getting better."""
    s = [k.score(b, topic)[0] for b in k.d['batches'] if topic in topics(b) and b.get('ended')]
    if not s: return f'{topic}: no finished batch yet'
    last = sum(s[-3:]) / len(s[-3:]); t = f'{topic}: {last:.0f} of 100 (average of the last {len(s[-3:])})'
    if len(s) > 3: old = sum(s[:-3]) / len(s[:-3]); t += f', before that {old:.0f}: ' + ('better' if last > old + 2 else 'worse' if last < old - 2 else 'about the same')
    return t

def lines(path):
    with open(path, encoding='utf-8') as f: return len(f.read().splitlines())

def faults(path):
    if not os.path.exists(path): return []
    with open(path, encoding='utf-8') as f: m = re.search(r'^##\s*Open faults.*?$(.*?)(?=^## |\Z)', f.read(), re.S | re.M | re.I)
    return [l.strip() for l in m.group(1).splitlines() if l.strip().startswith('-')] if m else []

def main():
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, 'reconfigure'): s.reconfigure(encoding='utf-8', errors='replace')
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('--dir', default='lessons'); c = p.add_subparsers(dest='do', required=True)
    a = c.add_parser('begin'); a.add_argument('topic'); a.add_argument('what'); a.add_argument('--items', type=int, default=1); a.add_argument('--with', dest='others', nargs='+', default=[], metavar='TOPIC')
    a = c.add_parser('said'); a.add_argument('words'); a.add_argument('--repeat', action='store_true'); a.add_argument('--topic', dest='about'); a.add_argument('--batch', type=int)
    a = c.add_parser('end'); a.add_argument('--items', type=int); a.add_argument('--minutes', type=float); a.add_argument('--note', default='')
    a = c.add_parser('verdict'); a.add_argument('is_', choices=['good', 'ok', 'poor']); a.add_argument('words', nargs='?', default=''); a.add_argument('--batch', type=int)
    a = c.add_parser('fix'); a.add_argument('batch', type=int); a.add_argument('--items', type=int); a.add_argument('--minutes', type=float); a.add_argument('--note'); a.add_argument('--drop', type=int)
    a = c.add_parser('topic'); a.add_argument('topic'); a.add_argument('--unit'); a.add_argument('--good', type=float); a.add_argument('--bad', type=float)
    a = c.add_parser('show'); a.add_argument('topic', nargs='?')
    a = c.add_parser('example'); a.add_argument('name', nargs='?'); a.add_argument('--as', dest='topic')
    q = p.parse_args(); k = Book(q.dir)
    for t in [getattr(q, 'topic', None)] + getattr(q, 'others', []):
        if t and not re.fullmatch(r'[\w-]+', t): sys.exit('a topic is one word: letters, digits, - and _')
    if getattr(q, 'items', None) is not None and q.items < 1: sys.exit('--items has to be 1 or more')
    if getattr(q, 'minutes', None) is not None and q.minutes < 0: sys.exit('--minutes cannot be negative')

    if q.do == 'example':
        here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'examples'); have = sorted(f[:-3] for f in os.listdir(here) if f.endswith('.md')) if os.path.isdir(here) else []
        if not q.name: print('\n'.join(have) or 'no examples here'); return
        if q.name not in have: sys.exit(f"no example {q.name}; there are: {', '.join(have)}")
        to = k.lessons(q.topic or q.name)
        if os.path.exists(to): sys.exit(f'{to} exists already and stays as it is. Read the example and take over what fits: {os.path.normpath(os.path.join(here, q.name + ".md"))}')
        os.makedirs(q.dir, exist_ok=True)
        with open(os.path.join(here, q.name + '.md'), encoding='utf-8') as f: text = f.read()
        with open(to, 'w', encoding='utf-8') as f: f.write(text)
        print(f'{to} ({lines(to)} lines). These are somebody else\'s standards: read all of it, strike what does not fit, put in what this user wants')
    elif q.do == 'begin':
        if k.d['batches'] and not k.d['batches'][-1].get('ended'): sys.exit(f"batch #{k.d['batches'][-1]['id']} is still running: end it first ({k.d['batches'][-1]['what']})")
        others = [t for t in dict.fromkeys(q.others) if t != q.topic]; os.makedirs(q.dir, exist_ok=True)
        b = {'id': 1 + max([x['id'] for x in k.d['batches']], default=0), 'topic': q.topic, 'with': others, 'what': q.what, 'items': q.items, 'began': now().isoformat(), 'ended': None, 'minutes': None, 'timed': True, 'said': [], 'verdict': None, 'note': ''}
        stands = {t: stand(k, t) for t in topics(b)}; k.d['batches'].append(b); print(f"batch #{b['id']} runs, topics: {', '.join(topics(b))}")
        for t in topics(b):
            path = k.lessons(t); fresh = not os.path.exists(path); k.d['topics'].setdefault(t, {})
            if fresh:
                with open(path, 'w', encoding='utf-8') as f: f.write(START.format(t=t.capitalize()))
            print('\n' + stands[t]); print(('  new, empty: ' if fresh else f'  READ ALL OF IT FIRST ({lines(path)} lines): ') + path)
            again = [x['words'] for o in k.d['batches'] for x in o['said'] if x['repeat'] and x.get('topic', o['topic']) == t]
            if again: print('  came back before:', *[f'    - {w}' for w in again[-6:]], sep='\n')
            if faults(path): print('  open faults:', *['    ' + f for f in faults(path)[:8]], sep='\n')
        k.save()
    elif q.do == 'said':
        b = k.batch(q.batch); t = q.about or b['topic']
        if not re.fullmatch(r'[\w-]+', t): sys.exit('a topic is one word: letters, digits, - and _')
        if t not in topics(b): # the job touched more than was thought at the start
            b.setdefault('with', []).append(t); k.d['topics'].setdefault(t, {})
            if not os.path.exists(k.lessons(t)):
                with open(k.lessons(t), 'w', encoding='utf-8') as f: f.write(START.format(t=t.capitalize()))
            print(f"{t} belongs to batch #{b['id']} now too")
        b['said'].append({'words': q.words, 'repeat': q.repeat, 'topic': t, 'at': now().isoformat()}); k.save(); print(line(k, b)); print('now write what it really was, and what works, into', k.lessons(t))
    elif q.do == 'end':
        b = k.batch()
        if b.get('ended'): sys.exit(f"batch #{b['id']} is finished already; put it right with: fix {b['id']}")
        b['ended'] = now().isoformat(); b['timed'] = q.minutes is None; b['minutes'] = round((now() - datetime.datetime.fromisoformat(b['began'])).total_seconds() / 60, 1) if q.minutes is None else q.minutes; b['items'] = q.items or b['items']; b['note'] = q.note; k.save(); print(line(k, b)); print(*[stand(k, t) for t in topics(b)], sep='\n')
    elif q.do == 'verdict':
        b = k.batch(q.batch); b['verdict'] = {'is': q.is_, 'words': q.words}; k.save(); print(line(k, b))
    elif q.do == 'fix':
        b = k.batch(q.batch)
        if q.items: b['items'] = q.items
        if q.minutes is not None: b['minutes'], b['timed'] = q.minutes, False
        if q.note is not None: b['note'] = q.note
        if q.drop is not None:
            if not 1 <= q.drop <= len(b['said']): sys.exit(f"it has {len(b['said'])} corrections")
            print('taken off:', b['said'].pop(q.drop - 1)['words'])
        k.save(); print(line(k, b))
    elif q.do == 'topic':
        t = k.d['topics'].setdefault(q.topic, {}); t.update({n: v for n, v in (('unit', q.unit), ('good', q.good), ('bad', q.bad)) if v is not None})
        if ('good' in t) != ('bad' in t) or 'good' in t and t['good'] >= t['bad']: sys.exit('speed needs both --good and --bad, and good has to be the smaller one')
        k.save(); print(q.topic, t)
    else:
        for t in [q.topic] if q.topic else k.d['topics']:
            for b in k.d['batches']:
                if t not in topics(b): continue
                print(line(k, b))
                for i, x in enumerate(b['said'], 1):
                    of = x.get('topic', b['topic'])
                    if of == t: print(f"     {i}. {'AGAIN: ' if x['repeat'] else ''}{x['words']}")
                if b['note'] and t == b['topic']: print('     note:', b['note'])
            print(stand(k, t))
if __name__ == '__main__': main()
