#!/usr/bin/env python3
"""Build dist/artifact.html: the same site as index.html, as Claude Artifact page content
(the Artifact publisher adds the doctype/head skeleton). curriculum.json and lessons/*.html
are published beside it unchanged. index.html stays the single source (GitHub Pages too)."""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[1]
s = (R / 'index.html').read_text()
head_end = s.index('<body>')
head = s[:head_end]
keep = '\n'.join(l for l in head.splitlines()
                 if l.strip().startswith(('<style', '<link rel="stylesheet"')) and 'html,body{margin:0' not in l)
body = s[head_end + len('<body>'):]
body = body.replace('</body>', '').replace('</html>', '').strip()
title = re.search(r'<title>.*?</title>', body).group(0)
body = body.replace(title, '', 1)
out = title + '\n<meta name="claude:viewport-fit-sides" content="cover">\n' + keep + '\n' + body + '\n'
(R / 'dist').mkdir(exist_ok=True)
(R / 'dist' / 'artifact.html').write_text(out)
print('dist/artifact.html', len(out), 'bytes')
