"""Check actual packaged inputs, PDF links and offline browser controls."""
import os, sys, re, tempfile, base64
from zipfile import ZipFile
from pathlib import Path
import build as b
from forms import ROOT, EDITION, read_sheets


def kit():
    import check
    os.environ['PATH']=str(Path(check.CSI).parent)+os.pathsep+os.environ['PATH']
    with ZipFile(ROOT/b.ZIP) as archive, tempfile.TemporaryDirectory() as path:
        assert archive.testzip() is None
        archive.extractall(path)
        print(len(archive.namelist()), 'kit files')
        root=Path(path)
        for item in b.blocks.blocks():
            work=(root/'blocks/work'/f'{item.name}.scm').read_text(encoding='utf8')
            assert work.replace('(error "Replace this line with your block")',item.code)==item.source(True)
        for item in b.pairs.read_pairs():
            for spell in (True,False):
                text=item.source(True,spell)
                for key in (item.choices if spell else item.values): text=text.replace('___',key,1)
                assert text.split('(let ()')[1:]==item.source(False).split('(let ()')[1:]
        def launch(name,inputs=''):
            r=check.execute(['-q','-b',name],cwd=path,input=inputs,timeout=120)
            assert not r.returncode,(name,r.stdout[:300],r.stderr[:600])
            return r.stdout
        def session(cmd,expected):
            output=launch('recall.scm',cmd+'\n')
            assert expected in output,output[:900]
        cards=list(b.deck(read_sheets()))
        assert len({c['id'] for c in cards})==len(cards)
        session('status',f'{len(cards)} cards')
        for i,group in enumerate(b.rewrite.rounds(),1):
            w=(root/'rewrite/work'/f'r{i:02}.scm').read_text(encoding='utf8')
            for c in group: w=w.replace('___',c.key,1)
            assert w==(root/'rewrite/answer'/f'r{i:02}.scm').read_text(encoding='utf8')
        session('rewrite 1 7\n:show','Review: 1')
        current=(root/(EDITION+'-missed.txt')).read_text().strip()
        session('review\n'+next(c['key'] for c in cards if c['id']==current),'Score: 1/1')
        session('spell 1 3\n:show','Review: 1')
        progress=root/(EDITION+'-missed.txt')
        key=progress.read_text().strip()
        card=next(c for c in cards if c['id']==key)
        session('review\n'+card['opposite']+'\n'+card['key'],'other variant')
        session('status','1 pending')
        session('review\n'+card['key'],'Review: 0')
        session('block 1 1\n(define (square x)\n  (* x x))','Score: 1/1')
        session('exam 2\n:show\n:show','Score: 0/2')
        print('Recall: prediction, reverse, retry, review, block and exam controls OK')
        for name in ['rewrite/run.scm','blocks/run.scm','pairs/run.scm','library.scm','probes.scm']:
            launch(name)
            print('Ran',name)


def book():
    import pymupdf
    doc=pymupdf.open(ROOT/f'{EDITION}.pdf')
    sheets=read_sheets()
    first=2+(len(sheets)+11)//12
    pages=len(doc)
    assert pages>first+len(sheets) and 'Shuffle and review' in doc[-1].get_text()
    count=0
    def normalize(s): return ''.join(s.split())
    for page in doc:
        full=normalize(page.get_text())
        assert f'{page.number+1}/{pages}' in full and '\ufffd' not in full,page.number+1
        for w in page.get_text('words'):
            assert w[0]>1 and w[2]<353 and w[1]>0 and w[3]<page.rect.height,(page.number+1,w)
        links=page.get_links()
        assert links and all(0<=l.get('page',-1)<pages for l in links), page.number+1
        count+=len(links)
    for s in sheets:
        page=normalize(doc[first+s.n-2].get_text())
        if s.trap:
            assert normalize(s.repair()[0]) in page,s.n
        for f in s.forms:
            assert normalize(f.code) in page,(s.n,f.code)
            if f.expected: assert normalize(f.assertion()) in page,(s.n,f.assertion())
    print(len(doc),'pages;',count,'internal links; all forms and checks present')


def site():
    from playwright.sync_api import sync_playwright
    source=ROOT/'index.html'
    text=source.read_text(encoding='utf8')
    assert source.read_bytes()==(ROOT/f'{EDITION}.html').read_bytes()
    ids=re.findall(r'\bid="([^"]+)"',text)
    assert len(ids)==len(set(ids)) and '<script' not in text
    assert not set(re.findall('href="#([^"]+)"',text))-set(ids)
    assert base64.b64decode(re.search('application/zip;base64,([^"]+)',text)[1])==(ROOT/b.ZIP).read_bytes()
    keys=[bytes(x,'ascii').decode('unicode_escape') for x in re.findall('required pattern="([^"]*)"',text)]
    cards=list(b.deck(read_sheets()))
    from collections import Counter
    assert Counter(keys)==Counter(k for c in cards for k in c['key'].splitlines())
    with sync_playwright() as pw:
        browser=pw.chromium.launch(channel=os.environ.get('BROWSER_CHANNEL','chrome'))
        page=browser.new_page(java_script_enabled=False,offline=True,viewport={'width':375,'height':815})
        page.set_default_timeout(15000)
        page.goto(source.as_uri())
        sheets=read_sheets()
        assert page.locator('#syntax-index .topic').count()==sum(not s.imports for s in sheets)
        assert page.locator('#library + .catalog .topic').count()==len(b.library(sheets))
        assert page.locator('input[type=text]').count()==len(keys)
        assert page.evaluate('document.documentElement.scrollWidth')<=375
        page.locator('nav a[href="#drills"]').click()
        page.locator('#drills a[href="#gap1"]').click()
        field=page.locator('#s1 .gap.practice input[type=text]').first
        field.fill('define')
        assert field.evaluate('el=>el.validity.valid')
        assert not page.locator('#s1 .answer').first.is_visible()
        page.locator('#s1 .gap footer a[href="#gap2"]').click()
        assert page.locator('#s2 .gap.intro').is_visible() and not page.locator('#s2 .answer').first.is_visible()
        assert page.locator('.round.fix mark').count()==sum(s.trap is not None and '\n' in s.repair()[0] for s in sheets)
        page.goto(source.as_uri()+'#fix1')
        page.locator('#fix1 .hint label').first.click()
        assert page.locator('#fix1 .hint > div').first.is_visible()
        page.locator('#fix1 .blind input').check()
        assert not page.locator('#fix1 .hint > div').first.is_visible()
        page.locator('#fix1 button').click()
        for route in ('result85','mix1','fix1','b01','p01','write-p01','line1','rewrite1','rewrite7'):
            page.goto(source.as_uri()+'#'+route)
            scope={'result85':'#s85 .result.practice','line1':'#s1 .line.practice'}.get(route,'#'+route)
            form=page.locator({'result85':'#s85','line1':'#s1'}.get(route,'#'+route))
            group=page.locator(scope).first
            field=group.locator('input[type=text]').first
            field.wait_for(state='visible')
            assert page.evaluate('document.documentElement.scrollWidth')<=375,route
            correct=field.get_attribute('pattern').encode('ascii').decode('unicode_escape')
            field.fill('WRONG')
            assert not field.evaluate('el=>el.validity.valid')
            field.fill(correct)
            assert field.evaluate('el=>el.validity.valid')
            group.locator('.solution label').first.click()
            assert group.locator('.solution > div').first.is_visible()
            form.locator('button[type=reset]').first.click()
            assert not field.input_value() and not group.locator('.solution > div').first.is_visible()
            print('Checked',route,flush=True)
        print('Offline HTML:',len(ids),'anchors;',len(keys),'fields;',len(cards),'card keys; all drill routes OK')
        browser.close()


if __name__=='__main__':
    for name in sys.argv[1:] or ['kit','book','site']:
        {'kit':kit, 'book':book, 'site':site}[name]()
