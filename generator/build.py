"""Builds every SVG in ../assets and the project section of ../README.md.
Run:  python generator/build.py      (needs: pip install fonttools brotli)
To add a project, edit projects.json. You never need to touch this file."""
import sys, os, random, math, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_core import *
from build_core import OUT_DIR
from fonts import measure
from cards import build_cards
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,"assets"); os.makedirs(OUT,exist_ok=True); OUT_DIR[0]=OUT
# ================= HERO =================
def hero():
    W,H=1000,540; s=Svg(W,H); base(s)
    for x in (40,960): s.raw(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{LINE}"/>')
    for y in (72,452): s.raw(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{LINE}"/>')
    s.t(56,44,"SMOOKY DEV ©2026","zM",12.5,MUTED,ls=1.5)
    s.t(W/2,44,"PORTFOLIO — VOL. 01","zM",12.5,MUTED,"middle",ls=1.5)
    s.t(944,44,"AVAILABLE FOR WORK","zM",12.5,BONE,"end",ls=1.5)
    s.raw(f'<circle cx="{944-176}" cy="40" r="4" fill="{OR}"><animate attributeName="opacity" values="1;0.25;1" dur="1.8s" repeatCount="indefinite"/></circle>')
    s.t(56,118,"( AI ENGINEER · DIFFUSION MODELS · FULL-STACK )","zM",13,OR,ls=1.2)
    s.t(50,262,"Smooky","zD",148,BONE,ls=-6)
    s.t(50,416,"Dev.","zD",148,BONE,ls=-6)
    s.t(380,368,"noise in,","zI",58,OR)
    s.t(380,416,"art out.","zI",58,BONE)
    # diffusion disc
    cx,cy,R=838,256,100; random.seed(4); N=170; ga=math.pi*(3-math.sqrt(5))
    s.raw(f'<circle cx="{cx}" cy="{cy}" r="{R+34}" fill="none" stroke="{LINE}" stroke-dasharray="2 6"><animateTransform attributeName="transform" type="rotate" values="0 {cx} {cy};360 {cx} {cy}" dur="60s" repeatCount="indefinite"/></circle>')
    s.raw(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{OR}" opacity="0"><animate attributeName="opacity" values="0;0;0.95;0.95;0" keyTimes="0;0.45;0.6;0.88;1" dur="10s" repeatCount="indefinite"/></circle>')
    for i in range(N):
        r=R*math.sqrt((i+0.5)/N); a=i*ga
        tx,ty=cx+r*math.cos(a),cy+r*math.sin(a)
        sx,sy=random.uniform(700,950),random.uniform(100,420)
        rad=random.uniform(1.6,3.4); op=0.45+0.55*(1-r/R)
        kt="0;0.1;0.55;0.9;1"
        s.raw(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{rad:.1f}" fill="{OR}" opacity="{op:.2f}">'
              f'<animate attributeName="cx" values="{sx:.1f};{sx:.1f};{tx:.1f};{tx:.1f};{sx:.1f}" keyTimes="{kt}" {EASE} dur="10s" repeatCount="indefinite"/>'
              f'<animate attributeName="cy" values="{sy:.1f};{sy:.1f};{ty:.1f};{ty:.1f};{sy:.1f}" keyTimes="{kt}" {EASE} dur="10s" repeatCount="indefinite"/></circle>')
    s.t(cx-R-34,cy-R-46,"FIG. 00 — DDIM","zM",11.5,MUTED,ls=1.5)
    s.t(944,cy-R-46,"x_T → x_0","zM",11.5,MUTED,"end",ls=1)
    steps=[1000,800,600,400,200,0]
    for i,v in enumerate(steps):
        a=0 if i==0 else 0.1+0.45*i/(len(steps)-1); e=0.1+0.45*(i+1)/(len(steps)-1) if i<len(steps)-1 else 0.9
        vals,kt=("1;1;0;0",f"0;{e:.3f};{e+0.001:.3f};1") if i==0 else ("0;1;1;0",f"0;{a:.3f};{e:.3f};{e+0.001:.3f}")
        lab="SAMPLE READY" if v==0 else f"DENOISING  t={v}"
        s.t(944,cy+R+56,lab,"zM",11.5,OR if v==0 else MUTED,"end",ls=1.5,extra=f'opacity="{1 if i==0 else 0}"',inner=f'<animate attributeName="opacity" values="{vals}" keyTimes="{kt}" calcMode="discrete" dur="10s" repeatCount="indefinite"/>')
    cols=[("01 / FOCUS","Diffusion models & generative AI"),("02 / CRAFT","AI engineering, LLM apps, agents"),("03 / SHIP","Full-stack products that sell")]
    cw=(960-40)/3
    for i,(k,v) in enumerate(cols):
        x=40+i*cw
        if i: s.raw(f'<line x1="{x}" y1="452" x2="{x}" y2="{H}" stroke="{LINE}"/>')
        s.t(x+16,484,k,"zM",11.5,OR,ls=1.5); s.t(x+16,512,v,"zS",16.5,BONE,ls=-0.2)
    s.save("hero")

# ================= SECTION TITLE =================
def title(name,num,label,sub):
    W,H=1000,92; s=Svg(W,H); base(s,r=14,grain=0.04)
    s.t(28,54,num,"zM",13,OR,ls=1.5)
    s.t(72,60,label,"zD",36,BONE,ls=-1)
    s.use("zD",label)
    s.t(72+measure("zD",label,36,-1)+16,60,sub,"zI",26,MUTED)
    s.t(W-28,54,"SMOOKY DEV","zM",11.5,DIM,"end",ls=1.5)
    s.save(name)

# ================= TERMINAL =================
def terminal():
    W,H=1000,510; D=16; s=Svg(W,H); base(s,r=16)
    s.raw(f'<path d="M0 16a16 16 0 0 1 16-16h{W-32}a16 16 0 0 1 16 16v28H0z" fill="{CARD}"/><line x1="0" y1="44" x2="{W}" y2="44" stroke="{LINE}"/>')
    for i in range(3): s.raw(f'<circle cx="{24+i*18}" cy="22" r="5" fill="#3A3A3E"/>')
    s.t(W/2,27,"smooky — zsh — 120×32","zM",12.5,MUTED,"middle")
    def vis(t): return f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{t/D:.4f};{(t+0.01)/D:.4f};{(D-0.6)/D:.4f};1" dur="{D}s" repeatCount="indefinite"/>'
    PR=[("smooky",OR),(" ~ ",MUTED),("$ ",BONE)]
    def prompt_ts():
        for txt,_ in PR: s.use("zM",txt)
        return "".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for t,c in PR)
    def out(parts):
        r=""
        for txt,c,fam in parts:
            s.use(fam,txt); r+=f'<tspan fill="{c}" font-family="{fam}">{esc(txt)}</tspan>'
        return r
    y=90; LH=34; cid=0; CW=9.6; x0=32+11*CW
    seq=[("cmd","whoami",0.4),
         ("out",[("Smooky Dev",BONE,"zM"),(" — AI engineer, diffusion nerd, full-stack builder",MUTED,"zM")],1.5),
         ("cmd","cat stack.yaml",2.3),
         ("out",[("generative ",OR,"zM"),("Stable Diffusion · SDXL · Flux · ControlNet · LoRA",BONE,"zM")],3.4),
         ("out",[("llm        ",OR,"zM"),("prompt engineering · RAG · agents · local models",BONE,"zM")],3.7),
         ("out",[("web        ",OR,"zM"),("PHP · MySQL · JavaScript · Docker",BONE,"zM")],4.0),
         ("cmd","python train_lora.py --rank 32 --steps 2000",4.8),
         ("bar",None,6.9),
         ("out",[("✓ ",OR,"zM"),("saved ",MUTED,"zM"),("smooky_style_v3.safetensors",BONE,"zM")],9.7),
         ("cmd","echo $MOTTO",10.5)]
    for kind,val,t in seq:
        if kind=="cmd":
            cid+=1; L=len(val); tw=L*CW
            s.defs.append(f'<clipPath id="c{cid}"><rect x="{x0}" y="{y-20}" width="0" height="28"><animate attributeName="width" values="0;0;{tw+4};{tw+4};0" keyTimes="0;{(t+0.15)/D:.4f};{(t+0.15+L*0.045)/D:.4f};{(D-0.6)/D:.4f};1" dur="{D}s" repeatCount="indefinite"/></rect></clipPath>')
            s.use("zM",val)
            s.raw(f'<g opacity="0">{vis(t)}<text x="32" y="{y}" font-family="zM" font-size="16" xml:space="preserve">{prompt_ts()}</text><text x="{x0}" y="{y}" font-family="zM" font-size="16" fill="{BONE}" clip-path="url(#c{cid})" xml:space="preserve">{esc(val)}</text></g>')
        elif kind=="out":
            s.raw(f'<text x="32" y="{y}" font-size="16" xml:space="preserve" opacity="0">{vis(t)}{out(val)}</text>')
        else:
            bw=380; s.use("zM","training step0123456789/ loss.")
            g=f'<g opacity="0">{vis(t)}<text x="32" y="{y}" font-family="zM" font-size="16" fill="{MUTED}">training</text><rect x="130" y="{y-11}" width="{bw}" height="10" rx="1" fill="#1F1F22"/><rect x="130" y="{y-11}" width="0" height="10" rx="1" fill="{OR}"><animate attributeName="width" values="0;0;{bw};{bw};0" keyTimes="0;{t/D:.4f};{(t+2.6)/D:.4f};{(D-0.6)/D:.4f};1" dur="{D}s" repeatCount="indefinite"/></rect>'
            for k,(st,lo) in enumerate([("0000","0.1840"),("0500","0.1213"),("1000","0.0947"),("1500","0.0815"),("2000","0.0712")]):
                a=t+k*0.65; e=t+(k+1)*0.65 if k<4 else D-0.6
                g+=f'<text x="530" y="{y}" font-family="zM" font-size="16" fill="{BONE}" opacity="0" xml:space="preserve"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;{a/D:.4f};{e/D:.4f};{min(e/D+0.0005,1):.4f}" calcMode="discrete" dur="{D}s" repeatCount="indefinite"/>step {st}/2000  <tspan fill="{OR}">loss {lo}</tspan></text>'
            s.raw(g+'</g>')
        y+=LH
    t=11.6; m="“If it can be imagined, it can be generated.”"; s.use("zI",m)
    s.raw(f'<text x="32" y="{y+6}" font-family="zI" font-size="30" fill="{BONE}" opacity="0">{vis(t)}<tspan fill="{OR}">“</tspan>{esc(m[1:-1])}<tspan fill="{OR}">”</tspan></text>')
    y+=LH+12; t=12.6
    s.raw(f'<g opacity="0">{vis(t)}<text x="32" y="{y}" font-family="zM" font-size="16" xml:space="preserve">{prompt_ts()}</text><rect x="{x0}" y="{y-15}" width="10" height="19" fill="{OR}"><animate attributeName="opacity" values="1;0;1" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect></g>')
    s.save("terminal")

# ================= PIPELINE =================
def pipeline():
    W,H=1000,270; s=Svg(W,H); base(s,r=16)
    s.t(32,42,"FIG. 01 — LATENT DIFFUSION, SIMPLIFIED","zM",12,MUTED,ls=1.5)
    s.t(W-32,42,"text → latent → image","zI",22,OR,"end")
    boxes=[("Prompt","TEXT IN"),("Encoder","CLIP / T5"),("U-Net · DiT","DENOISE"),("Scheduler","DDIM · EULER"),("VAE","DECODE"),("Image","SHIP IT")]
    n=6; bw=136; gap=(W-64-n*bw)/(n-1); y=82; bh=100
    xs=[32+i*(bw+gap) for i in range(n)]; ym=y+bh/2
    s.raw(f'<line x1="{xs[0]+bw}" y1="{ym}" x2="{xs[-1]}" y2="{ym}" stroke="{LINE}" stroke-width="1.5"/>')
    path=f"M{xs[0]+bw} {ym} L{xs[-1]} {ym}"
    s.raw(f'<circle r="4.5" fill="{OR}"><animateMotion path="{path}" dur="3.2s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines="0.6 0 0.4 1"/></circle>')
    for i,(a,b) in enumerate(boxes):
        x=xs[i]; hot=(i==2)
        s.raw(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="10" fill="{OR if hot else CARD}" stroke="{OR if hot else LINE}"/>')
        s.t(x+16,y+28,f"0{i+1}","zM",11.5,INK if hot else MUTED,ls=1)
        s.t(x+16,y+66,a,"zS",18,INK if hot else BONE,ls=-0.3)
        s.t(x+16,y+86,b,"zM",11,INK if hot else MUTED,ls=1.2)
    ux=xs[2]+bw/2; sx=xs[3]+bw/2; yb=y+bh
    s.raw(f'<path d="M{sx} {yb} C{sx} {yb+46} {ux} {yb+46} {ux} {yb}" fill="none" stroke="{OR}" stroke-width="1.5" stroke-dasharray="4 5"><animate attributeName="stroke-dashoffset" from="18" to="0" dur="0.9s" repeatCount="indefinite"/></path>')
    s.t((ux+sx)/2,yb+64,"× 50 steps","zI",20,BONE,"middle")
    s.save("pipeline")

# ================= TOOLKIT =================
def toolkit():
    groups=[("Generative",["Stable Diffusion","SDXL · Flux","ComfyUI","ControlNet","LoRA · DreamBooth","Diffusers"]),
            ("Deep learning",["Python","PyTorch","Hugging Face","Transformers","CUDA","Jupyter · Colab"]),
            ("LLM & agents",["OpenAI API","Claude API","LangChain","Ollama","RAG pipelines","Gradio"]),
            ("Product & web",["PHP","MySQL","JavaScript","Bootstrap","Docker","Apache · Linux"])]
    W=1000; gap=16; cw=(W-3*gap)/4; RH=46; top=104; H=top+6*RH+22
    s=Svg(W,H)
    for gi,(name,items) in enumerate(groups):
        x=gi*(cw+gap); light=(gi==0)
        bg,fg,mu,ln=(BONE,INK,"#6B6760","#D9D3C7") if light else (CARD,BONE,MUTED,LINE)
        s.raw(f'<rect x="{x}" y="0" width="{cw}" height="{H}" rx="14" fill="{bg}" stroke="{ln if not light else bg}"/>')
        s.t(x+22,40,f"/0{gi+1}","zM",12,OR,ls=1.5)
        s.t(x+22,76,name,"zD",25,fg,ls=-0.6)
        for i,it in enumerate(items):
            y=top+i*RH
            s.raw(f'<line x1="{x+22}" y1="{y}" x2="{x+cw-22}" y2="{y}" stroke="{ln}"/>')
            s.t(x+22,y+29,f"{i+1:02d}","zM",11.5,mu)
            s.t(x+54,y+30,it,"zS",15.5,fg,ls=-0.2)
        # sliding highlight marker
        vals=";".join(str(top+i*RH+8) for i in list(range(6))+[0])
        s.raw(f'<rect x="{x+cw-30}" y="{top+8}" width="4" height="30" rx="2" fill="{OR}"><animate attributeName="y" values="{vals}" dur="7s" begin="{gi*0.6}s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    s.save("toolkit")

# ================= FOOTER =================
def footer():
    W,H=1000,330; s=Svg(W,H); base(s,fill=BONE,grain=0.05)
    s.t(40,54,"( 06 — CONTACT )","zM",12,"#6B6760",ls=1.5)
    s.t(W-40,54,"OPEN TO AI & FULL-STACK WORK","zM",12,INK,"end",ls=1.5)
    s.raw(f'<circle cx="{W-40-262}" cy="50" r="4" fill="{OR}"><animate attributeName="opacity" values="1;0.25;1" dur="1.8s" repeatCount="indefinite"/></circle>')
    s.t(34,160,"Let's build","zD",88,INK,ls=-3.5)
    s.t(34,248,"something","zD",88,INK,ls=-3.5)
    s.t(478,248,"remarkable.","zI",96,OR)
    s.raw(f'<line x1="40" y1="282" x2="{W-40}" y2="282" stroke="#D2CBBE"/>')
    s.t(40,310,"GITHUB / SMKY-TB9-BEEP","zM",11.5,INK,ls=1.5)
    s.t(W/2,310,"AI · DIFFUSION · FULL-STACK","zM",11.5,"#6B6760","middle",ls=1.5)
    s.t(W-40,310,"©2026 SMOOKY DEV","zM",11.5,INK,"end",ls=1.5)
    s.save("footer")


def main():
    hero(); terminal(); pipeline(); toolkit(); footer()
    title("t-about","01","About","the human behind the commits")
    title("t-process","02","Process","how an image is born")
    title("t-toolkit","03","Toolkit","what I build with, daily")
    title("t-work","04","Selected work","products and playgrounds")
    title("t-activity","05","Activity","a year of commits, eaten by a snake")
    md=build_cards(ROOT,OUT)
    rp=os.path.join(ROOT,"README.md"); r=open(rp,encoding="utf-8").read()
    r=re.sub(r"<!-- PROJECTS:START -->.*?<!-- PROJECTS:END -->", lambda m: "<!-- PROJECTS:START -->\n"+md+"\n<!-- PROJECTS:END -->", r, flags=re.S)
    open(rp,"w",encoding="utf-8").write(r)
    print("built", len(os.listdir(os.path.join(OUT,"cards"))), "project cards")

if __name__=="__main__": main()
