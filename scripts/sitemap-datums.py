#!/usr/bin/env python3
"""Zet lastmod in sitemap.xml en dateModified in de JSON-LD op de datum van de laatste
echte inhoudswijziging. Menu, footer, scripts, links en structured data tellen niet mee.
Gebruik: python3 scripts/sitemap-datums.py          (alleen tonen)
         python3 scripts/sitemap-datums.py --schrijf (aanpassen)
Niet-gecommitte wijzigingen krijgen de datum van vandaag. Draai dit vlak voor het live zetten."""
import datetime, html, re, subprocess, sys

BASIS = 'https://www.funkiness.ai'

def git(*a):
    return subprocess.run(['git', *a], capture_output=True, text=True).stdout

def bestand(url):
    p = url.replace(BASIS, '').strip('/')
    return {'': 'index.html', 'nl': 'nl/index.html'}.get(p, p + '.html')

def kern(h):
    """Zichtbare tekst van de pagina zelf, plus titel en omschrijving."""
    kop = ' '.join(re.findall(r'<title>.*?</title>|<meta name="description"[^>]*>', h, re.S))
    b = h[h.find('<body'):]
    b = re.sub(r'<header class="navbar".*?</header>', '', b, flags=re.S)
    b = re.sub(r'<div class="mobile-menu".*?</div>\s*(?=<(?!a|button|div class="lang))', '', b, count=1, flags=re.S)
    b = re.sub(r'<footer.*', '', b, flags=re.S)
    b = re.sub(r'<(script|style|svg)\b.*?</\1>', '', b, flags=re.S)
    b = b.replace(' (EN)', '')
    return re.sub(r'\s+', '', html.unescape(kop + re.sub(r'<[^>]+>', ' ', b)))

def datum(p):
    nu = kern(open(p, encoding='utf-8').read())
    commits = [r.split() for r in git('log', '--first-parent', '--format=%h %as', '--', p).splitlines()]
    if not commits or kern(git('show', f'HEAD:{p}')) != nu:
        return datetime.date.today().isoformat()
    for i, (c, d) in enumerate(commits):
        if i + 1 == len(commits) or kern(git('show', f'{commits[i + 1][0]}:{p}')) != nu:
            return d

def main():
    schrijf = '--schrijf' in sys.argv
    sm = open('sitemap.xml', encoding='utf-8').read()
    for url, oud in re.findall(r'<loc>(.*?)</loc>\s*<lastmod>(.*?)</lastmod>', sm):
        p = bestand(url); d = datum(p)
        h = open(p, encoding='utf-8').read()
        schema = sorted(set(re.findall(r'"dateModified":\s*"([^"]*)"', h)))
        if oud != d or any(s != d for s in schema):
            print(f'{p}: sitemap {oud}, schema {schema or "geen"} -> {d}')
        if schrijf:
            sm = re.sub(rf'(<loc>{re.escape(url)}</loc>\s*<lastmod>).*?(</lastmod>)', rf'\g<1>{d}\g<2>', sm)
            n = re.sub(r'("dateModified":\s*")[^"]*"', rf'\g<1>{d}"', h)
            if n != h:
                open(p, 'w', encoding='utf-8').write(n)
    if schrijf:
        open('sitemap.xml', 'w', encoding='utf-8').write(sm)

if __name__ == '__main__':
    main()
