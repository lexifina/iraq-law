"""Adds the Kurdish (Sorani) text of the Constitution of Iraq of 2005 to الدستور/ku/, next to the Arabic text in الدستور/.

The source is the Kurdish edition of the Constitution published on the website of the Council of Representatives of
Iraq (a PDF of 85 pages, "DastorKur", file date 2008-03-03), read from the Internet Archive copy of
https://iq.parliament.iq/ku/wp-content/uploads/sites/2/2022/01/%D9%83%D9%88%D9%85%D8%A7%D8%B1%D9%8A-%D8%B9%D9%8A%D8%B1%D8%A7%D9%82.pdf
(capture of 2022-07-06, sha256 in the folder README). The PDF has a text layer in a legacy font encoding (visual order,
one code per glyph form), so it cannot be copied as text: tools/constitution/ku/decode.py reads the glyph codes with
pypdfium2 and turns them into Unicode with a table of glyph code to letter (checked against an independent Persian-model
OCR of every page and against the page images), and tools/constitution/ku/assemble.py cuts the result into the preamble
and the 144 articles. The result is kept as tools/constitution/ku_text.txt ("@@ preamble" / "@@ N" then one paragraph
per line); this script builds the folder from that file, with the standard library only.

Run from the repository root with Python 3.9 or later:

    python tools/constitution/append_ku.py            # write الدستور/ku/
    python tools/constitution/append_ku.py --check    # compare the folder with the rebuilt text
"""
import argparse, os, re, sys

OUT = 'الدستور/ku'
TXT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ku_text.txt')
HEAD = 'پێشدەستی'  # the title of the preface in the source
PRE = ['بسم الله الرحمن الرحيم', '﴿ولقد كرمنا بني آدم﴾']
D = '٠١٢٣٤٥٦٧٨٩'


def parse():
    secs, cur = {}, None
    for l in open(TXT, encoding='utf-8').read().split('\n'):
        if l.startswith('@@ '):
            cur = l[3:]; secs[cur] = []
        elif l.strip() and cur is not None:
            secs[cur].append(l)
    files = {}
    for k, ps in secs.items():
        if k == 'preamble':
            files['preamble.md'] = '# %s\n%s\n' % (HEAD, '\n'.join(PRE + ps))
        else:
            n = int(k)
            files['art-%03d.md' % n] = '# مادەی (%s)\n%s\n' % (''.join(D[int(c)] for c in k), '\n'.join(ps))
    return files


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    files = parse()
    if a.check:
        ok = 0
        for k, v in files.items():
            p = os.path.join(OUT, k)
            if os.path.exists(p) and open(p, encoding='utf-8', newline='').read() == v: ok += 1
            else: print('MISMATCH', k)
        held = {f for f in os.listdir('الدستور') if f.startswith('art-') or f == 'preamble.md'}
        print('%d/%d files match; Arabic-only: %s; Kurdish-only: %s' % (ok, len(files), sorted(held - set(files)), sorted(set(files) - held)))
        return
    os.makedirs(OUT, exist_ok=True)
    for k, v in files.items():
        open(os.path.join(OUT, k), 'w', encoding='utf-8', newline='\n').write(v)
    print(len(files), 'files')


if __name__ == '__main__':
    main()
