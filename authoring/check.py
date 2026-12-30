"""Execute complete answers and ensure that each broken input fails independently."""
from concurrent.futures import ThreadPoolExecutor
import os, sys, subprocess, tempfile, pathlib, shutil, re
from forms import read_sheets

CSI = os.environ.get('CSI',shutil.which('csi'))
if CSI and pathlib.Path(CSI).with_name('chicken.base.import.so').exists():
    os.environ['CHICKEN_REPOSITORY_PATH']=str(pathlib.Path(CSI).parent)

def execute(args, **kw):
    return subprocess.run([CSI,'-n',*args], capture_output=True, encoding='utf8', errors='replace', timeout=kw.pop('timeout',15), **kw)

def check(job):
    name, source, bad = job
    with tempfile.TemporaryDirectory() as where:
        path = pathlib.Path(where)/name
        path.write_text(source, encoding='utf8')
        r = execute(['-q','-b',name],cwd=where)
        log = (r.stderr + r.stdout).strip()
        if bad and r.returncode and 'Error' in log and 'assertion failed' not in log.lower():
            return None
        if not bad and not r.returncode and 'Warning:' not in log:
            return None
        return (name, 'rejection' if bad else 'answer', log.split('Call history:')[0][:390] or 'did not fail')

def verify(jobs):
    jobs=list(jobs)
    with ThreadPoolExecutor(max_workers=5) as pool:
        errors=list(filter(None,pool.map(check,jobs)))
    for row in errors: print(*row)
    print(len(jobs),'runs;',len(errors),'problems')
    if errors: raise SystemExit(1)

if __name__=='__main__':
    assert 'chicken-6.1' in execute(['-q','-e','(import (scheme base) (chicken base)) (print (features))']).stdout, 'Select CHICKEN 6.1 with CSI'
    sheets=read_sheets()
    jobs=[]
    for s in sheets:
        if sys.argv[1:] and s.n<int(sys.argv[1]): continue
        jobs.append((s.filename,s.source(),False))
        if s.trap:
            source=s.source('reject')
            # Do not accept a repair on the strength of a mismatched value alone.
            source='\n'.join(x for x in source.splitlines() if not x.startswith('(assert '))
            jobs.append((s.filename,source,True))
    verify(jobs)
