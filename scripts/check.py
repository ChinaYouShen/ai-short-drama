#!/usr/bin/env python3
"""一条命令跑完全部检查：自检、样例、分镜一致性、招式体检、文档断链与失效文件名引用。"""
import subprocess,sys,os,glob,re
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def run(cmd):
    p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
    out=(p.stdout+p.stderr).strip().splitlines()
    print(f"$ {' '.join(cmd)}")
    print('  '+(out[-1] if out else '(无输出)'))
    return p.returncode
bad=0
bad+=run([sys.executable,'scripts/validate.py','--self-test'])
bad+=run([sys.executable,'scripts/validate.py','samples/storyboard_sample.json'])
bad+=run([sys.executable,'scripts/consistency.py','samples/storyboard_sample.json'])
bad+=run([sys.executable,'scripts/audit_vfx.py','--quiet'])
links=[]
refs=[]
for f in glob.glob(os.path.join(ROOT,'**','*.md'),recursive=True)+glob.glob(os.path.join(ROOT,'**','*.mdc'),recursive=True):
    if '.git' in f.split(os.sep): continue
    text=open(f,encoding='utf-8').read()
    for m in re.finditer(r'\]\(([^)]+\.md)',text):
        t=os.path.normpath(os.path.join(os.path.dirname(f),m.group(1)))
        if not os.path.exists(t): links.append((os.path.relpath(f,ROOT),m.group(1)))
    body=re.sub(r'```.*?```','',text,flags=re.S)
    body=re.sub(r'`[^`\n]*`','',body)
    body=re.sub(r'https?://\S+','',body)
    body=re.sub(r'!?\[[^\]]*\]\([^)]*\)','',body)
    seen=set()
    for m in re.finditer(r'(?<![A-Za-z0-9_./-])((?:\.{1,2}/|/)?[A-Za-z0-9_][A-Za-z0-9_\-./]*\.md)(?![A-Za-z0-9_])',body):
        tok=m.group(1)
        if tok in seen: continue
        seen.add(tok)
        cands=[os.path.normpath(os.path.join(os.path.dirname(f),tok)),os.path.normpath(os.path.join(ROOT,tok)),os.path.normpath(os.path.join(ROOT,'references',tok))]
        if not any(os.path.exists(c) for c in cands): refs.append((os.path.relpath(f,ROOT),tok))
print(f"$ 文档断链\n  {len(links)} 处")
for l in links[:10]: print('   ',l)
print(f"$ 文档失效文件名引用\n  {len(refs)} 处")
for r in refs[:120]: print('   ',r)
print('\n结果：' + ('全部通过' if bad==0 and not links and not refs else '有项目未通过'))
sys.exit(0 if bad==0 and not links and not refs else 1)