"""Shared drawing helpers."""
import os, html
from fonts import face, measure
OUT_DIR=[None]
INK="#0B0B0C"; CARD="#131315"; LINE="#232327"; BONE="#F2EDE4"; MUTED="#8C8A85"; OR="#FF5A1F"; DIM="#55534F"
def esc(s): return html.escape(s,quote=False)
class Svg:
    def __init__(s,W,H): s.W,s.H=W,H; s.b=[]; s.defs=[]; s.used={}
    def use(s,fam,txt): s.used[fam]=s.used.get(fam,"")+txt
    def t(s,x,y,txt,fam="zR",size=16,fill=BONE,anchor="start",ls=None,extra="",inner=""):
        s.use(fam,txt); a=f' letter-spacing="{ls}"' if ls is not None else ""
        s.b.append(f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{a} {extra}>{inner}{esc(txt)}</text>')
    def raw(s,x): s.b.append(x)
    def save(s,name): s.save_to(os.path.join(OUT_DIR[0],f"{name}.svg"))
    def save_to(s,path):
        css="".join(face(f,t+" ") for f,t in s.used.items())
        out=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.W}" height="{s.H}" viewBox="0 0 {s.W} {s.H}">'
             f'<style>{css}text{{font-kerning:normal;}}</style><defs>{"".join(s.defs)}'
             f'<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 0.9 0"/></filter>'
             f'</defs>{"".join(s.b)}</svg>')
        open(path,"w").write(out)
def base(s,fill=INK,r=18,grain=0.05):
    s.raw(f'<rect width="{s.W}" height="{s.H}" rx="{r}" fill="{fill}"/>')
    if grain: s.raw(f'<rect width="{s.W}" height="{s.H}" rx="{r}" filter="url(#grain)" opacity="{grain}"/>')
EASE='calcMode="spline" keySplines="0 0 1 1;0.7 0 0.2 1;0 0 1 1;0.7 0 0.2 1"'

