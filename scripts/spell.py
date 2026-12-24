"""Vietnamese syllable check for visible Markdown. No external writing service."""
import hashlib, re, unicodedata, urllib.request
from pathlib import Path
from markdown import markdown
from bs4 import BeautifulSoup

SOURCE = 'https://raw.githubusercontent.com/LibreOffice/dictionaries/79195b017e6d70151337856c59e7d13d311d6630/vi/vi_VN.dic'
SHA = '21d59c8385d2ac8d708bc5dfe83b62753d7769a8b2c9c38d319ce5c57bfba0c7'

def vocabulary():
    path = Path('.cache/vi_VN.dic')
    if not path.exists():
        path.parent.mkdir(exist_ok=True)
        data = urllib.request.urlopen(SOURCE, timeout=30).read()
        if hashlib.sha256(data).hexdigest() != SHA:
            raise SystemExit('Sai mã xác minh từ điển')
        path.write_bytes(data)
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA:
        raise SystemExit('Cần tải lại từ điển .cache/vi_VN.dic')
    words = {w.split('/')[0].strip().casefold() for w in data.decode('utf8').splitlines()[1:]}
    return words | set(Path('scripts/terms.txt').read_text(encoding='utf8').casefold().split())

def unknown(source, known):
    doc = BeautifulSoup(markdown(source,extensions=['fenced_code','tables']), 'html.parser')
    for tag in doc.select('pre,code'):
        tag.decompose()
    text = doc.get_text(' ',strip=True)+' '+' '.join(t.get('alt','') for t in doc.select('img'))
    return sorted({w for w in re.findall(r'[^\W\d_]+',unicodedata.normalize('NFC',text).casefold()) if w not in known})

if __name__ == '__main__':
    known=vocabulary()
    pages=list(Path('docs').rglob('*.md'))
    failed=False
    for page in sorted(pages):
        bad=unknown(page.read_text(encoding='utf8'),known)
        if bad:
            print(f'{page} → {", ".join(bad)}')
            failed=True
    if failed:
        raise SystemExit('Kiểm tra các từ trên. Chỉ thêm thuật ngữ hợp lệ vào scripts/terms.txt.')
    print(f'OK: {len(pages)} tệp Markdown.')
