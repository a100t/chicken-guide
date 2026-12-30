"""Paired expressions, checked on the same inputs, with two independent prompts."""
from dataclasses import dataclass
from forms import BASE, GAP, HERE


@dataclass(frozen=True)
class Rewrite:
    number: int
    sheet: int
    title: str
    expected: str
    task: str
    key: str
    prompt: str
    note: str
    direction: str

    @property
    def ref(self):
        return f'R{self.number:02}{self.direction}'

    def card(self):
        return dict(id='rewrite:'+self.ref, mode='rewrite', sheet=self.sheet,
                    question=f'{self.title} · Keep {self.expected}\n{self.task}\n{self.prompt}',
                    key=self.key,note=self.note,context=f'Use one line. Review sheet {self.sheet:02}.')

    def source(self,work):
        return (f'; {self.ref} / {self.title}\n; {self.prompt}\n'
                f'(let ()\n  (define given {self.task})\n'
                f'  (define mine {GAP if work else self.key})\n'
                f'  (assert (equal? given {self.expected}))\n'
                '  (assert (equal? mine given)))\n')


def rounds():
    forward,back=[],[]
    for i,entry in enumerate((HERE/'rewrite.txt').read_text(encoding='utf8').strip().split('\n\n'),1):
        head,a,b,note=entry.splitlines()
        sheet,title,expected=head.removeprefix('@@ ').split(' | ')
        left,ask_left=a.split(' | ')
        right,ask_right=b.split(' | ')
        assert left!=right and max(len(left),len(right))<=54 and note.count('`')%2==0,head
        for direction,task,key,prompt,dest in [('A',left,right,ask_right,forward),('B',right,left,ask_left,back)]:
            dest.append(Rewrite(i,int(sheet),title,expected,task,key,prompt,note,direction))
    assert len(forward)%4==0
    return [items[i:i+4] for items in [forward,back] for i in range(0,len(items),4)]


def kit():
    all_checks=[]
    for i,group in enumerate(rounds(),1):
        for kind in ('work','answer'):
            text=BASE+'\n\n'+'\n'.join(c.source(kind=='work') for c in group)
            yield f'rewrite/{kind}/r{i:02}.scm',text
        all_checks.extend(c.source(False) for c in group)
    yield 'rewrite/run.scm',BASE+'\n\n'+'\n'.join(all_checks)
