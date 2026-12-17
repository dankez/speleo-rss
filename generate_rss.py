#!/usr/bin/env python3
"""Generate Boone speleo RSS 2.0 from rss-items.json in the same directory."""
import json, html
from datetime import datetime
from email.utils import format_datetime
from pathlib import Path
base = Path(__file__).resolve().parent
data = json.loads((base/"rss-items.json").read_text(encoding="utf-8"))
items = sorted(data.get("items", []), key=lambda x: x.get("pubDate",""), reverse=True)[:100]
now = format_datetime(datetime.now().astimezone())
def esc(x): return html.escape(str(x or ""), quote=True)
out = ['<?xml version="1.0" encoding="UTF-8"?>',
'<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:media="http://search.yahoo.com/mrss/">',
'<channel>',
'<title>Boone – speleo novinky do týždenného súhrnu</title>',
'<link>https://blog.sss.sk/</link>',
'<description>Informatívne speleologické novinky v slovenčine: súťaže, podujatia, kurzy, konferencie, publikácie a menšie výskumné správy. Veľké objavy, záchranné akcie a prelomové udalosti patria do samostatného hlavného článku, nie do tohto RSS.</description>',
'<language>sk</language>', f'<lastBuildDate>{now}</lastBuildDate>', '<ttl>1440</ttl>']
for it in items:
    dt = datetime.fromisoformat(it["pubDate"])
    body = ''
    if it.get("image_url"):
        body += f'<p><img src="{esc(it["image_url"])}" alt="{esc(it.get("image_credit") or it["title"])}" /></p>'
    body += f'<p>{esc(it["description"])}</p>'
    if it.get("image_credit"):
        body += f'<p><em>Obrázok: {esc(it["image_credit"])}</em></p>'
    body += f'<p><em>Zdroj: <a href="{esc(it["link"])}">{esc(it.get("source_name") or it["link"])}</a>'
    if it.get("translate_url"):
        body += f'; <a href="{esc(it["translate_url"])}">preklad pôvodnej stránky do slovenčiny cez Google Translate</a>'
    body += '.</em></p>'
    out += ['<item>', f'<title>{esc(it["title"])}</title>', f'<link>{esc(it["link"])}</link>',
            f'<guid isPermaLink="true">{esc(it.get("guid") or it["link"])}</guid>',
            f'<pubDate>{format_datetime(dt)}</pubDate>', f'<category>{esc(it.get("category","Speleo"))}</category>',
            f'<description>{esc(it["description"])}</description>']
    if it.get("image_url"):
        img = esc(it["image_url"]); typ = esc(it.get("image_type") or "image/jpeg"); length = int(it.get("image_length") or 0)
        out += [f'<enclosure url="{img}" length="{length}" type="{typ}" />',
                f'<media:thumbnail url="{img}" />',
                f'<media:content url="{img}" medium="image" type="{typ}" />']
    out += [f'<content:encoded><![CDATA[{body}]]></content:encoded>', '</item>']
out += ['</channel>','</rss>']
(base/"boone-speleo-novinky.xml").write_text("\n".join(out)+"\n", encoding="utf-8")
print(base/"boone-speleo-novinky.xml")

# Auto-update the small preview ("widget") in README.md between markers,
# so it never goes stale when new items are added to rss-items.json.
readme_path = base / "README.md"
if readme_path.exists():
    start, end = "<!-- SPELEO-NOVINKY:START -->", "<!-- SPELEO-NOVINKY:END -->"
    lines = []
    for it in items[:5]:
        dt = datetime.fromisoformat(it["pubDate"])
        title = str(it["title"]).replace("[", "(").replace("]", ")")
        thumb = f'<img src="{esc(it["image_url"])}" width="96" alt=""> ' if it.get("image_url") else ""
        lines.append(f'- {thumb}[{title}]({it["link"]}) — {dt:%d.%m.%Y}')
    block = start + "\n" + "\n".join(lines) + "\n" + end
    text = readme_path.read_text(encoding="utf-8")
    if start in text and end in text:
        text = text[:text.index(start)] + block + text[text.index(end) + len(end):]
    else:
        text = text.rstrip() + "\n\n## Ukážka najnovších noviniek\n\n" + block + "\n"
    readme_path.write_text(text, encoding="utf-8")
    print(readme_path)
