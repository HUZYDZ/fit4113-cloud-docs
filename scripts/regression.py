"""Deliberately break a temporary copy and verify the checks reject it."""
from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copytree
from spell import unknown,vocabulary
from check import audit

known=vocabulary()
if unknown('Điện toán đám mây',known) or 'mâyy' not in unknown('Điện toán đám mâyy',known):
    raise RuntimeError('Không phân biệt được mẫu đúng và sai chính tả.')
print('PASS: phát hiện lỗi chính tả.')
with TemporaryDirectory() as temp:
    site=Path(temp)/'site'
    copytree('site',site)
    path=site/'index.html'
    original=path.read_text(encoding='utf8')
    for link in ['khong-ton-tai.html','preview.html#khong-co-muc','assets/anh-hong.svg']:
        extra=f'<img alt="test" src="{link}">' if link.endswith('svg') else f'<a href="{link}">thử</a>'
        path.write_text(original.replace('</body>',extra+'</body>'),encoding='utf8')
        try:
            audit(site)
        except ValueError as err:
            if link not in str(err):
                raise
            print('PASS: phát hiện',link)
        else:
            raise RuntimeError('Bỏ sót lỗi '+link)
