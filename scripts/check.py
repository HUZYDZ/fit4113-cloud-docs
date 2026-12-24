"""Check all local HTML links, fragments, assets, and the search manifest."""
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
from bs4 import BeautifulSoup
import xml.etree.ElementTree as ET

def audit(site):
    site=Path(site).resolve()
    pages={p:BeautifulSoup(p.read_text(encoding='utf8'),'html.parser') for p in site.rglob('*.html')}
    errors=[]
    count=0
    for page,doc in pages.items():
        for tag in doc.select('[href], [src]'):
            link=urlsplit(tag.get('href',tag.get('src','')))
            if link.scheme in ('https','mailto'):
                continue
            if link.scheme or link.netloc:
                errors.append(f'{page.name}: giao thức không cho phép {link.geturl()}')
                continue
            count+=1
            path=unquote(link.path)
            target=((site if path.startswith('/') else page.parent)/path.lstrip('/')).resolve() if path else page
            if target.is_dir():
                target=target/'index.html'
            if not target.is_relative_to(site) or not target.is_file():
                errors.append(f'{page.name}: thiếu {path}')
            elif link.fragment and target in pages and not pages[target].find(id=unquote(link.fragment)):
                errors.append(f'{page.name}: không có mục {link.geturl()}')
            if tag.name=='img' and 'alt' not in tag.attrs:
                errors.append(f'{page.name}: ảnh thiếu mô tả')
    for f in site.rglob('*.svg'):
        ET.parse(f)
    index=json.loads((site/'assets/index.js').read_text(encoding='utf8').strip().removeprefix('window.lessons=').rstrip(';'))
    lessons={p.name for p,doc in pages.items() if doc.select_one('article[data-lesson]')}
    if len(lessons)<10 or lessons!={i['url'] for i in index} or len(index)!=len(lessons):
        errors.append('Chỉ mục tìm kiếm thiếu bài hoặc có dưới 10 bài.')
    if not pages[site/'index.html'].select_one('.art img'):
        errors.append('Thiếu ảnh trang chủ.')
    json.loads((site/'staticwebapp.config.json').read_text(encoding='utf8'))
    if errors:
        raise ValueError('\n'.join(errors))
    print(f'OK: {len(lessons)} bài, {len(pages)} trang HTML, {count} tham chiếu nội bộ.')

if __name__=='__main__':
    audit('site')
