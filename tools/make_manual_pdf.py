"""skill-manual.html을 인쇄해 skill-manual_s8b.pdf를 만든다.
쓰기: python tools/make_manual_pdf.py   (저장소 맨 위에서. 크롬이나 엣지가 있어야 한다)
머리글·바닥글은 넣지 않는다(다섯 벌: 쪽 번호 없음). 문안이나 글꼴을 고쳤으면 make_fonts.py를 먼저 돌린다.
"""
import os, shutil, subprocess, sys, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
src = root / 'skill-manual.html'
out = root / 'skill-manual_s8b.pdf'
cands = [shutil.which(n) for n in ('chrome', 'google-chrome', 'chromium', 'msedge')] + [
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
browser = next((c for c in cands if c and os.path.exists(c)), None)
if not browser: sys.exit('크롬이나 엣지를 찾지 못했습니다.')
subprocess.run([browser, '--headless', '--disable-gpu', '--no-pdf-header-footer',
                '--print-to-pdf=' + str(out), src.as_uri()], check=True)
print(out, out.stat().st_size, 'bytes')
