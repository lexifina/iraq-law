import pypdfium2 as p, json, re, collections
d=p.PdfDocument('ku20220706062412.pdf')
M={'ó':'ە','ò':'ە','è':'ه','é':'ه','b':'ا','ì':'و','Š':'ر','ä':'ن','î':'ی','†':'د','a':'ا','ï':'ی','i':'ب','ô':'ی','Ø':'ک','í':'و','õ':'ی','':'س','à':'م','‹':'ر','Ü':'ل','m':'ت','ç':'ن','÷':'ئ','q':'پ','‡':'د','n':'ت','å':'ن','Ù':'ک','ü':'ۆ','o':'ت','ã':'م','Œ':'ز','p':'ت','û':'ۆ','‚':'خ','’':'ش','“':'ش','Ð':'ف','j':'ب','u':'ج','Û':'ک','á':'م','š':'چ','':'ز','ˆ':'ژ','È':'ع','ý':'ل','Ú':'ک','•':'ش','Ô':'ق','‰':'ژ','y':'ح','æ':'ن','ß':'ل','×':'ق','':'چ','':'گ','‘':'س','Ý':'ل','”':'ش','Ì':'غ','â':'م','ð':'ی','Õ':'ق','Ó':'ف','ñ':'ی','Ä':'و','ƒ':'خ','':'ز','Â':'گ','Ñ':'ف','Ã':'گ','':'ش','':'ر','':'س','Þ':'ل','ø':'ئ','É':'ع','k':'ب','e':'ی','f':'ی','−':'ج','x':'ج','w':'ج','v':'ج','¸':'ق','r':'پ','ł':'ا','':'ی','¶':'ی','£':'ب','þ':'ک',
 '.':'.','N':'.','\u017d':'','\uf2f8':'','\uf2f2':'','¹':'نم','º':'یم','ª':'مج','Ê':'ع','Í':'غ','\uf218':'سم','¾':'ڵ','²':'یخ','z':'ح','¡':'بج','¿':'م','›':'چ','đ':'ڕ','À':'ف','—':'ص','–':'–','ÿ':'ڵ','d':'أ','g':'ا','\uf21e':'تی','B':'"','¯':'نخ','»':'جم','s':'پ','©':'خ','ë':'ه','Å':'ظ','¤':'ج','Ò':'ف','\uf21f':'نی','\uf27e':'چ','Ş':'','c':'أ','O':'/','\\':'\\',':':':','{':'﴿','}':'﴾','[':'','t':'','µ':'ین','ý':'لا','ł':'ڵا','\uf217':'یر','¶':'لی','´':'تن','þ':'لا','⁄':'لا','\uf216':'تر','£':'بخ','−':'نج',**{c:'٠١٢٣٤٥٦٧٨٩'[i] for i,c in enumerate('PQRSTUVWXY')},'M':'–','l':'ب','\uf26e':'س','L':'،','Z':':','H':')','I':'(','':'','@':' ',' ':' ','\xa0':'گ','\r':'','\n':'\n'}
for k,v in zip('١٢٣٤٥٦٧٨٩٠','١٢٣٤٥٦٧٨٩٠'): M[k]=v
MP=collections.Counter()
MK=('\u017d','\uf2f8','\uf2f2','\uf25f')
def decode_page(i):
    tp=d[i].get_textpage(); t=tp.get_text_range()
    keep=[]
    for k,ch in enumerate(t):
        if ch=='@':
            j=k-1
            while j>=0 and (t[j]==' ' or t[j] in MK): j-=1
            m=k+1
            while m<len(t) and (t[m]==' ' or t[m] in MK): m+=1
            if j>=0 and m<len(t) and t[j] not in '\r\n@' and t[m] not in '\r\n@':
                a=tp.get_charbox(j);b=tp.get_charbox(m)
                if b[0]-a[2]<1.0 and M.get(t[j],'.') not in '.:،()-–/' and M.get(t[m],'.') not in '.:،()-–/':
                    continue
        keep.append(ch)
    t=''.join(keep)
    out=[];unk=collections.Counter()
    for ln in t.split('\r\n'):
        s=[];j=0
        chars=[x for x in ln if x!=' ']
        while j<len(chars):
            c=chars[j]
            if c in ('Ž','\uf2f8','\uf2f2') and j+1<len(chars):
                if chars[j+1] in ('Ž','\uf2f8','\uf2f2'): j+=1; continue
                base=M.get(chars[j+1],'?')
                if base in (' ','?'): j+=1; continue
                comp={'ی':'ێ','ل':'ڵ','ر':'ڕ','و':'ۆ','لا':'ڵا','لی':'لێ'}
                MP[(c,base)]+=1
                s.append(comp.get(base,'<MARK%s%s>'%(c.encode('unicode_escape').decode(),base)));j+=2;continue
            if c in M: s.append(M[c])
            else: s.append('<%s>'%c.encode('unicode_escape').decode()); unk[c]+=1
            j+=1
        r=''.join(reversed(s))
        r=re.sub(r'[٠-٩0-9](?:[٠-٩0-9/\\.]*[٠-٩0-9])?',lambda m:m.group(0)[::-1],r)
        out.append(r)
    return out,unk
if __name__=='__main__':
    import sys
    i=int(sys.argv[1])
    o,u=decode_page(i)
    print('\n'.join(o[:40])); print(u)
