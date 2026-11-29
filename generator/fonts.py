import base64, io, sys, os
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),"fonts")
from fontTools import subset
from fontTools.ttLib import TTFont
SRC={"zD":os.path.join(FD,"InterDisplay-Black.otf"),
     "zS":os.path.join(FD,"Inter-Medium.otf"),
     "zR":os.path.join(FD,"Inter-Regular.otf"),
     "zM":os.path.join(FD,"JetBrainsMono-Medium.ttf"),
     "zI":os.path.join(FD,"InstrumentSerif-Italic.ttf")}
CACHE={}
def face(fam, text):
    chars="".join(sorted(set(text)))
    key=(fam,chars)
    if key in CACHE: return CACHE[key]
    f=TTFont(SRC[fam])
    opt=subset.Options(); opt.flavor="woff2"; opt.layout_features=["kern","liga","calt"]; opt.name_IDs=[]; opt.notdef_outline=True
    s=subset.Subsetter(opt); s.populate(text=chars); s.subset(f)
    b=io.BytesIO(); f.flavor="woff2"; f.save(b)
    css=f'@font-face{{font-family:"{fam}";src:url(data:font/woff2;base64,{base64.b64encode(b.getvalue()).decode()}) format("woff2");}}'
    CACHE[key]=css; return css
_M={}
def measure(fam,text,size,ls=0):
    if fam not in _M:
        f=TTFont(SRC[fam]); _M[fam]=(f.getBestCmap(),f["hmtx"],f["head"].unitsPerEm)
    cmap,hm,upm=_M[fam]
    w=sum(hm[cmap[ord(c)]][0] for c in text if ord(c) in cmap)
    return w*size/upm+ls*len(text)
