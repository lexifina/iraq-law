import decode, re, json, collections
D='٠١٢٣٤٥٦٧٨٩'
ORD='یەکەم|دووەم|سێیەم|چوارەم|پێنجەم|شەشەم|حەوتەم|هەشتەم|نۆیەم|دەیەم|یازدەیەم|دوازدەیەم|سیازدەیەم|چواردەیەم|پازدەیەم|شازدەیەم|حەڤدەیەم|هەژدەیەم|نۆزدەیەم|بیستەم'
LABEL=re.compile(r'^(?:(?:%s)\s*:|[أ-ی]\s*[–-]|[٠-٩]+\s*[–-])'%ORD)
HEAD=re.compile(r'^(?:بەندی|بەشی|لقی)\s+(?:%s)\b'%ORD)
ART=re.compile(r'^ماددەی\s*\(([٠-٩]+)\)\s*$|^مادەی\s*\(([٠-٩]+)\)\s*$')
def lines_of(pages):
    out=[]
    for i in pages:
        o,_=decode.decode_page(i)
        out+= [l.strip() for l in o[2:]]
    return out
def build():
    L=lines_of(range(1,len(decode.d)))
    o1,_=decode.decode_page(0)
    k=[j for j,l in enumerate(o1) if l.startswith('ئێمە')][0]
    L=[l.strip() for l in o1[k:]]+L
    # drop headings
    res=[];i=0
    while i<len(L):
        l=L[i]
        if '﴿' in l or '﴾' in l: i+=1; continue
        if HEAD.match(l) and len(l)<70 and not ART.match(l):
            i+=1
            while i<len(L) and L[i] and len(L[i])<40 and not ART.match(L[i]) and not LABEL.match(L[i]): i+=1
            continue
        res.append(l); i+=1
    # split articles
    blocks=[];cur=('P',[]);
    for l in res:
        m=ART.match(l)
        if m:
            n=int(''.join(str(D.index(c)) for c in (m.group(1) or m.group(2))))
            blocks.append(cur);cur=(n,[]);continue
        cur[1].append(l)
    blocks.append(cur)
    return blocks
def paragraphs(lines):
    paras=[];buf=[]
    def flush():
        if buf: paras.append(re.sub(r'\s+',' ',' '.join(buf)).strip()); buf.clear()
    for l in lines:
        if not l: 
            flush(); continue
        if LABEL.match(l): flush()
        buf.append(l)
        if l.rstrip().endswith(('.','؟')): flush()
    flush()
    paras=[p for p in paras if p]
    if len(paras)>=2 and len(paras[-1])<50 and not paras[-1].endswith(('.','؟',':')): paras.pop()
    return paras
if __name__=='__main__':
    B=build()
    nums=[b[0] for b in B]
    print(nums[:3],len(B))
    exp=['P']+list(range(1,145))
    print('seq ok',nums==exp)
    if nums!=exp:
        print([ (a,b) for a,b in zip(nums,exp) if a!=b][:10])
