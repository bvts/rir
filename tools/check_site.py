"""Validate local website references, fragment targets, and SVG well-formedness."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'docs'


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.refs, self.copies = set(), [], []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if 'id' in values:
            if values['id'] in self.ids:
                raise ValueError(f'Duplicate id {values["id"]}')
            self.ids.add(values['id'])
        for attr in ('src', 'href', 'poster'):
            if values.get(attr):
                self.refs.append(values[attr])
        if 'data-copy' in values:
            self.copies.append(values['data-copy'])
        if tag == 'img' and 'alt' not in values:
            raise ValueError('Image missing alt attribute')


def main():
    pages = {}
    for path in SITE.glob('*.html'):
        page = Page()
        page.feed(path.read_text(encoding='utf-8'))
        pages[path.resolve()] = page
    for path, page in pages.items():
        for ref in page.refs:
            parts = urlsplit(ref)
            if parts.scheme or parts.netloc:
                continue
            if parts.path.startswith('/rir/'):
                target = SITE / unquote(parts.path[5:])
            else:
                target = path.parent / unquote(parts.path) if parts.path else path
            if target.is_dir():
                target /= 'index.html'
            assert target.is_file(), f'{path.name}: missing {ref}'
            if parts.fragment and target.resolve() in pages:
                assert parts.fragment in pages[target.resolve()].ids, f'Missing fragment {ref}'
        for target in page.copies:
            assert target in page.ids, f'Missing copy source {target}'
    svgs = list((ROOT / 'branding' / 'logo').glob('*.svg')) + list((SITE / 'assets').glob('*.svg'))
    assert svgs, 'No SVG assets'
    for path in svgs:
        element = ET.parse(path).getroot()
        assert element.tag == '{http://www.w3.org/2000/svg}svg'
        assert element.get('viewBox'), f'Missing viewBox: {path.name}'
        if 'wordmark' in path.name:
            title = element.find('{http://www.w3.org/2000/svg}title')
            assert title is not None and title.text == 'RiR', f'Incorrect wordmark {path.name}'
    for path in ROOT.glob('*.md'):
        text = path.read_text(encoding='utf-8')
        for ref in re.findall(r'\]\(([^)]+)\)', text):
            if urlsplit(ref).scheme or ref.startswith('#'):
                continue
            assert (ROOT / unquote(ref.split('#')[0])).exists(), f'{path.name}: missing {ref}'
    print(f'Validated {len(pages)} HTML pages, {len(svgs)} SVGs, local references, fragments, copy sources, and root documentation links.')


if __name__ == '__main__':
    main()
