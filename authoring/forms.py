"""Five forms share one CHICKEN top level. One marked span per form."""
from dataclasses import dataclass
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
EDITION = 'chicken-v2'
VERSION = '6.1.0'
GAP = '___'
BASE = '(import (scheme base) (chicken base))'


def assertion(expr, expected):
    return f'(assert (equal? {expr} {expected}))'


@dataclass
class Form:
    marked: str
    prompt: str
    note: str
    expression: str = ''
    expected: str = ''

    @property
    def answer(self):
        return self.marked.split('«')[1].split('»')[0]

    def replace(self, text):
        return self.marked.replace('«'+self.answer+'»', text)

    @property
    def code(self):
        return self.replace(self.answer)

    @property
    def line(self):
        return next(x for x in self.marked.splitlines() if '«' in x)

    @property
    def target(self):
        return self.marked.partition('«')[0].count('\n')+1

    @property
    def full(self):
        return self.line.replace('«','').replace('»','').lstrip()

    @property
    def blank(self):
        return self.marked.replace(self.line.lstrip(), GAP)

    @property
    def cue(self):
        # Tokenize the intact line: a gap inside a string must not produce a
        # fictitious literal, and #\space must not eat closing parentheses.
        start = self.line.lstrip().index('«')
        end = start + len(self.answer)
        tokens = re.finditer(r'"(?:\\.|[^"\\])*"|#\\(?:[a-zA-Z]+|.)|[^\s()\[\]\'`,;\"]+', self.full)
        return ' · '.join(m[0] for m in tokens if m.end()<=start or m.start()>=end)

    def assertion(self, hide=False):
        return assertion(self.expression, GAP if hide else self.expected)


@dataclass
class Sheet:
    n: int
    group: str
    title: str
    keys: list
    forms: list
    trap: tuple | None
    imports: str = ''
    probe: str = ''

    @property
    def filename(self):
        return f's{self.n:02}.scm'

    def earlier(self, i):
        return '\n'.join(f.code for f in self.forms[:i-1])

    def repair(self):
        i,wrong,why = self.trap
        form = self.forms[i-1]
        bad = form.replace(wrong)
        prompt = form.prompt
        if '\n' in bad:
            prompt = f'Rewrite line {form.target}. '+prompt
        return bad, prompt, form.full, why

    def source(self, mode='answer'):
        out = [f'; {self.n:02} / {self.title}', BASE]
        if self.imports and self.imports != BASE:
            out.append(self.imports)
        for i, f in enumerate(self.forms, 1):
            code = f.code
            cue = ''
            if mode == 'gap':
                code = f.replace(GAP)
            elif mode == 'line':
                code = f.blank
                if f.cue:
                    cue = '\n; Given: '+f.cue
            elif mode == 'reject' and self.trap[0] == i:
                code = f.replace(self.trap[1])
                cue = f'\n; Repair line {f.target} of this form.'
            if f.expected:
                code += '\n' + f.assertion(mode == 'result')
            out.append(f'\n; {i}. {f.prompt}{cue}\n{code}')
        if self.probe:
            out.append('\n; Check the final state\n(assert '+self.probe+')')
        return '\n'.join(out)+'\n'


def read_sheets():
    sheets = []
    for path in sorted(HERE.glob('[0-9]*.txt')):
        group, *entries = path.read_text(encoding='utf8').strip().split('\n@@ ')
        assert len(entries)==6, path
        for raw in entries:
            header,*lines = raw.strip().splitlines()
            title, terms, *imp = header.split(' | ')
            imports = f'(import {imp[0]})' if imp else ''
            forms, trap, probe = [], None, ''
            for line in lines:
                if line.startswith('!'):
                    pos,wrong,why = line[1:].split(' | ')
                    assert 1<=int(pos)<=5 and not trap
                    trap = int(pos),wrong,why
                elif line.startswith('= '):
                    probe = line[2:]
                elif line:
                    parts = line.replace('↵','\n').split(' | ')
                    if imp and len(parts)==4:
                        call, expected, prompt, note=parts
                        var='abcde'[len(forms)]
                        if call.startswith(':'):
                            var,code=call[1:].split(' ',1)
                        else:
                            fn,_,args=call.partition(' ')
                            code=f'(define {var} («{fn}»'+(' '+args if args else '')+'))'
                            if len(code)>54:
                                code=code.replace('» ','»\n    ',1)
                        parts=[code,prompt,note,var,expected]
                    assert len(parts)==(5 if imp else 3), line
                    f=Form(*parts)
                    assert f.marked.count('«')==f.marked.count('»')==1, line
                    assert f.answer.strip()==f.answer and f.answer and '\n' not in f.answer, line
                    assert f.note.count('`')%2==0 and GAP not in line, line
                    assert f.replace(GAP).replace(GAP,f.answer)==f.blank.replace(GAP,f.full)==f.code, line
                    assert max(map(len,f.code.splitlines()))<=54, line
                    forms.append(f)
            assert len(forms)==5, title
            keys=terms.split(' · ')
            assert len(keys)==5, header
            sheets.append(Sheet(len(sheets)+1, group.strip(), title, keys, forms, trap, imports, probe))
    return sheets


def runner(sheets):
    return run_files('answer/'+s.filename for s in sheets if s.imports)


def probes(sheets):
    return run_files('answer/'+s.filename for s in sheets if not s.imports)


def run_files(names):
    # Each .scm has a fresh namespace, just as it does when studied alone.
    return '''; From the kit root, with CHICKEN 6 csi on PATH.
(import (scheme base) (chicken base) (chicken process))
(for-each
  (lambda (path)
    (unless (zero? (system (string-append "csi -n -q -b " path)))
      (error "Check failed" path)))
  '(\n''' + ''.join(f'    "{n}"\n' for n in names) + '    ))\n'
