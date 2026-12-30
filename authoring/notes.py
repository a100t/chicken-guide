from forms import ROOT,EDITION,VERSION
from html import escape


def practice_notes():
    return [
        ('csi -n -q -b recall.scm', 'Use CHICKEN 6.1 from the extracted ZIP directory. Type one command at the prompt. The deck is in cards.scm.'),
        ('all 10','Draw ten questions without replacement. Match the spelling in Forms.'),
        ('line 5 37','Write five lines from sheet 37. Substitute gap, result, fix or mix to change mode.'),
        ('block 3','Build three complete constructs. Enter one line at a time, including indentation.'),
        ('pair 8','Predict eight results. Each version starts fresh.'),
        ('spell 8','Supply the missing syntax from a required result. The opposite answer gets a contrast hint.'),
        ('rewrite 4','Replace a whole expression with an equivalent spelling. Follow the requested form and keep the result.'),
        ('exam 20','Try twenty mixed blanks. One attempt per question. Check corrections after the score.'),
        (':context','Show earlier bindings, indentation or the other variant. Available outside exams.'),
        (':show','Skip and record a miss. For a typo, retry once at the indicated position. Only first attempts count.'),
        (':quit','End this session. Only missed IDs are stored locally, never your answers.'),
        ('status','List the IDs saved for review.'),
        ('carry old.txt','Merge known IDs from an earlier progress file.'),
        ('review','Revisit misses. A correct first attempt clears the saved card.')]


def shuffle_notes():
    body=''.join(f'<p><code>{escape(c)}</code> · {escape(t)}</p>' for c,t in practice_notes())
    return '<div class="topic" id="shuffle"><h2>Shuffle and revisit misses</h2>'+body+'</div>'


def kit_notes():
    return ['# CHICKEN Scheme 6.1.0 · Practice kit','',
            'Use a CHICKEN 6.1 installation. Check `csi -version` first. The scripts need only bundled libraries. Run from the extracted kit root.',
            '', '## Shuffled recall', '', *[f'- `{cmd}` · {t}' for cmd,t in practice_notes()], '',
            'The trainer reads `cards.scm` as data. With a configured compiler you can also build `csc recall.scm` and run `./recall spell 8` or `.\\recall.exe spell 8` on Windows from this directory.',
            '', '## One sheet at a time', '',
            '1. Study `answer/s01.scm`. The five forms on each sheet share one environment. Start a new process for the next sheet.',
            '2. In `gap/s01.scm` replace `___` with the missing tokens. In `line/s01.scm` restore a complete line at each blank.',
            '3. Run `csi -n -q -b line/s01.scm`. Compare your spelling too: a blank in a literal can still parse.',
            '4. In `result/s85.scm` supply the expected expressions in `equal?`. Run `csi -n -q -b result/s85.scm`. Success is silent.',
            '', 'Open `repair.md` for rejected inputs and `mixed.md` for shuffled topics. Check `mixed-key.md` afterward.',
            'For blocks replace the error line in `blocks/work/b01.scm`. For prediction fill `pairs/work/p01.scm`; for reverse recall use `pairs/spell/p01.scm`. The matching `answer` directories contain complete versions.',
            'For equivalent expressions replace the four `___` markers in `rewrite/work/r01.scm`. Run `csi -n -q -b rewrite/work/r01.scm`. Compare with `rewrite/answer/r01.scm`. Round 7 reverses the direction of round 1.',
            'Run `csi -n -q -b library.scm`, `probes.scm`, `blocks/run.scm`, `pairs/run.scm` or `rewrite/run.scm` from the kit root to check an entire set. The batch commands use the first `csi` on PATH.',
            '', '## Answers', '']


def guide_readme(sheets,p,card_count,block_count,pair_count,mix_count):
    releases=(ROOT/'authoring'/'editions.txt').read_text(encoding='utf8').strip().splitlines()
    assert releases[-1].split(' | ')[0]==EDITION
    def go(title,k):
        return f'[{title}]({EDITION}.pdf#page={p[k] if isinstance(k,str) else k})'
    lines=[f'# CHICKEN Scheme {VERSION} · Syntax & standard library','',
           f'**[Download the offline trainer](https://github.com/a100t/chicken-guide/raw/refs/heads/main/{EDITION}.html)** · [{p["pages"]}-page PDF]({EDITION}.pdf) · [Practice kit](https://github.com/a100t/chicken-guide/raw/refs/heads/main/{EDITION}-examples.zip) · [Typst source]({EDITION}.typ)','',
           f'**{EDITION}** · '+releases[-1].split(' | ')[1], '',
           'Open the downloaded HTML or `index.html` in a modern browser. **Syntax** shows five forms per topic. **Drills** opens the exercises without revealing the answers. Next keeps the same mode. No JavaScript or internet connection is needed.', '',
           ' · '.join(go(t,k) for t,k in [('Syntax','syntax'), ('Drills','drills'), ('Imports','library'), ('Symbols','symbols'), ('A–Z','index')]),'',
           '```scheme','(import (scheme base) (chicken base))',"(define xs '(2 3))", "(assert (equal? `(1 ,xs)  '(1 (2 3))))", "(assert (equal? `(1 ,@xs) '(1 2 3)))",'```','',
           'Comma inserts one value. Comma-at splices its elements. '+go('See the forms',p['forms']+28)+' · '+go('Predict both results',p['pairs']+13)+' · '+go('Write both spellings',p['spell']+13), '',
           '## Syntax index','','| Sheets | Topic |','|---|---|']
    for i in range(0,len(sheets),6):
        lines.append(f'| {i+1:02}–{i+6:02} | {go(sheets[i].group,p["forms"]+i)} |')
    lines+=['','## Drill index','', ' · '.join(go(k.title(),k) for k in ('gaps','lines','results','repairs','mixed','blocks','pairs','spell','rewrite','shuffle')), '',
            '- **Rewrite** asks you to preserve a result while changing the syntax. For example, turn `(let ((x 4)) (* x x))` into an immediately applied `lambda`. '+go('Try round 2',p['rewrite']+2)+' · '+go('Try the reverse',p['rewrite']+8)+' · `rewrite 4` in the local trainer.',
            '- **Gaps** asks for the marked tokens. **Lines** asks for the entire target line without its leading spaces. **Results** asks for the last expression in each equality check, including quotes where needed.',
            f'- **Repairs** shows the complete faulty form. Enter only the indicated line. **Mixed** has {mix_count} independent rounds. **Blocks** checks complete definitions with indentation. **Pairs** and **Spell** use the same contrast in opposite directions.',
            '- For the command-line trainer, extract the ZIP and run `csi -n -q -b recall.scm` with CHICKEN 6.1. Enter `all 10`, `exam 20` or `review`. The kit README has the commands. Check `csi -version` if more than one CHICKEN is installed.', '',
            f'{len(sheets)} sheets · {len(sheets)*5} forms · {sum(bool(s.trap) for s in sheets)} checked rejections · {sum(bool(s.imports) for s in sheets)*5} library checks · {block_count} blocks · {pair_count} pairs · {card_count:,} cards.', '',
            'The examples target CHICKEN 6.1.0 and its included modules. Each sheet starts in a fresh process. `!` on a procedure name often signals mutation; it is not an instruction to the compiler. Match the model spelling in the trainer or run another valid solution in the kit.', '',
            '[Local CHICKEN setup, authoring and checks](CONTEXT.md)', '', '## Editions', '']
    for entry in reversed(releases):
        name,desc=entry.split(' | ')
        lines.append(f'- [{name}]({name}.pdf) · [HTML](https://github.com/a100t/chicken-guide/raw/refs/heads/main/{name}.html) · [ZIP]({name}-examples.zip) · [Typst]({name}.typ) · {desc}')
    (ROOT/'README.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
