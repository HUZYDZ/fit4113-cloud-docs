"""Build a local, accent-insensitive search index for file:// and HTTPS."""
import json
from pathlib import Path
from bs4 import BeautifulSoup

def on_post_build(config, **kwargs):
    site = Path(config.site_dir)
    entries = []
    for html in sorted(site.glob('*.html')):
        data = BeautifulSoup(html.read_text(encoding='utf8'), 'html.parser')
        article = data.select_one('article[data-lesson]')
        if not article:
            continue
        title = article.h1.get_text(strip=True)
        entries.append(dict(title=title, url=html.name, number=article['data-lesson'],
                            text=' '.join(article.stripped_strings)))
    entries.sort(key=lambda e: int(e['number']))
    (site/'assets'/'index.js').write_text('window.lessons='+json.dumps(entries, ensure_ascii=False)+';\n', encoding='utf8')
