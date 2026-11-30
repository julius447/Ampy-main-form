#!/usr/bin/env python3
"""Bygger tre riktningar för intressevalet ur 1:1-klonen av ampy.se/kontakt.

clone/index.html = live-sektionen #mainform, oförändrad (mätt: kort 769 px, formulär 495 px
vid 1280 px, samma som live 2026-11-30). Varje riktning lägger BARA till ett fält + sin CSS.
Inget annat i formuläret ändras.

Fältets markup följer Bricks nativa formulär (radio/checkbox = ul.options-wrapper > li >
input + label, select = select), så CSS:en går att lägga på Bricks egna fält senare.
"""
import pathlib, re

ROOT = pathlib.Path(__file__).parent
CLONE = (ROOT / "clone/index.html").read_text(encoding="utf-8")

TJANSTER = [  # Julius ordning, LÅST 2026-11-30 (riktning C vald)
    ("elservice", "Elservice"),
    ("laddbox", "Laddbox"),
    ("elcentral", "Elcentral"),
    ("batterilagring", "Batterilagring"),
]

# Linjeikoner i samma stil som stegikonerna på sidan (24-ruta, stroke 1.6, runda ändar).
IKON = {
    "elservice": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
    "laddbox": '<rect x="5" y="2.5" width="10" height="19" rx="2.5"/><path d="M10.6 7.5 8.6 11h3l-2 3.5"/><path d="M15 9h2a2 2 0 0 1 2 2v5.5a1.5 1.5 0 0 0 3 0V8l-2-2"/>',
    "batterilagring": '<rect x="6" y="4.5" width="12" height="17" rx="2.5"/><path d="M10 2h4"/><path d="M12.8 9 10.5 13h3l-2.3 4"/>',
    "elcentral": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8v3M12 8v3M16 8v3"/><path d="M8 15h8"/>',
}

def svg(key, size=22):
    return (f'<svg class="mfi-ico" xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
            f'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IKON[key]}</svg>')

CHECK = ('<svg class="mfi-check" xmlns="http://www.w3.org/2000/svg" width="12" height="12" viewBox="0 0 24 24" '
         'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" '
         'aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>')

# Gemensamt: dölj själva radioknappen men behåll den fokuserbar (tangentbord + skärmläsare).
BAS_CSS = """
[data-mf="formpane"] .brxe-form .form-group.mfi{width:100%!important;flex:0 0 100%!important}
[data-mf="formpane"] .mfi .options-wrapper{width:100%;list-style:none!important;margin:0!important;padding:0!important}
[data-mf="formpane"] .mfi .options-wrapper li{display:block!important;width:100%;margin:0!important;padding:0!important;position:relative}
[data-mf="formpane"] .mfi .options-wrapper input{position:absolute!important;opacity:0!important;width:1px!important;height:1px!important;margin:0!important;padding:0!important;pointer-events:none}
[data-mf="formpane"] .mfi .mfi-hint{font-weight:300;color:#545454}
/* Mobil: stegen under formuläret i stället för över (Julius 2026-11-30). Fotodelen blir
   display:contents så att dess barn blir egna rader i kortets kolumn; fotot ligger på kortet. */
@media (max-width:768px){
  [data-mf="card"] [data-mf="photo"]{display:contents!important}
  [data-mf="card"] .main-contact__info{padding:44px 20px 0;margin-bottom:36px;order:0;width:auto!important;align-self:stretch;box-sizing:border-box}
  [data-mf="card"] [data-mf="formpane"]{order:1;width:auto!important;align-self:stretch}
  [data-mf="card"] [data-mf="steps"]{order:2;margin:32px 20px 36px!important;width:auto!important;align-self:stretch}
}
"""

# ---------- A: fyra knappar på en rad, flera val ----------
A_CSS = BAS_CSS + """
[data-mf="formpane"] .mfi-a .options-wrapper{display:grid!important;grid-template-columns:repeat(4,minmax(0,1fr));gap:.8rem}
[data-mf="formpane"] .brxe-form .mfi-a .options-wrapper label{
  display:flex!important;width:100%;align-items:center;justify-content:center;gap:.6rem;
  height:5.2rem;margin:0!important;padding:0 .8rem!important;cursor:pointer;
  background:#f7f7f7;border:2px solid transparent;border-radius:.8rem;
  font-size:1.5rem!important;font-weight:500!important;color:#171717!important;line-height:1.2!important;
  white-space:nowrap;transition:border-color .15s,background-color .15s,box-shadow .15s}
[data-mf="formpane"] .brxe-form .mfi-a .options-wrapper label:hover{border-color:#dcdcdc!important}
[data-mf="formpane"] .mfi-a .mfi-check{display:none;color:#fff;background:#00a991;border-radius:50%;padding:2px;width:16px;height:16px;flex:none}
[data-mf="formpane"] .brxe-form .mfi-a input:checked+label{background:#fff!important;border-color:#00a991!important}
[data-mf="formpane"] .mfi-a input:checked+label .mfi-check{display:block}
[data-mf="formpane"] .mfi-a input:focus-visible+label{box-shadow:0 0 0 3px rgb(0 169 145 / .30)}
@media (max-width:768px){[data-mf="formpane"] .mfi-a .options-wrapper{grid-template-columns:repeat(2,1fr)}}
"""

def falt_a():
    lis = "".join(
        f'<li><input type="checkbox" id="mfi-a-{k}" name="intresse[]" value="{n}">'
        f'<label for="mfi-a-{k}">{CHECK}{n}</label></li>' for k, n in TJANSTER)
    return ('<div class="form-group mfi mfi-a" role="group" aria-labelledby="mfi-a-lbl">'
            '<label id="mfi-a-lbl" class="required">Vad vill du ha hjälp med? <span class="mfi-hint">Välj en eller flera</span></label>'
            f'<ul class="options-wrapper">{lis}</ul></div>')

# ---------- B: ikonkort, ett val ----------
B_CSS = BAS_CSS + """
[data-mf="formpane"] .mfi-b .options-wrapper{display:grid!important;grid-template-columns:repeat(4,minmax(0,1fr));gap:.8rem}
[data-mf="formpane"] .brxe-form .mfi-b .options-wrapper label{
  display:flex!important;width:100%;flex-direction:column;align-items:center;justify-content:center;gap:.8rem;
  height:8.8rem;margin:0!important;padding:0 .6rem!important;cursor:pointer;position:relative;
  background:#f7f7f7;border:2px solid transparent;border-radius:.8rem;
  font-size:1.4rem!important;font-weight:500!important;color:#171717!important;line-height:1.2!important;
  text-align:center;transition:border-color .15s,background-color .15s,box-shadow .15s}
[data-mf="formpane"] .mfi-b .mfi-ico{color:#4d4d4d;transition:color .15s}
[data-mf="formpane"] .brxe-form .mfi-b .options-wrapper label:hover{border-color:#dcdcdc!important}
[data-mf="formpane"] .mfi-b .mfi-check{position:absolute;top:.7rem;right:.7rem;display:none;color:#fff;background:#00a991;border-radius:50%;padding:2px;width:16px;height:16px}
[data-mf="formpane"] .brxe-form .mfi-b input:checked+label{background:#fff!important;border-color:#00a991!important}
[data-mf="formpane"] .mfi-b input:checked+label .mfi-ico{color:#00a991}
[data-mf="formpane"] .mfi-b input:checked+label .mfi-check{display:block}
[data-mf="formpane"] .mfi-b input:focus-visible+label{box-shadow:0 0 0 3px rgb(0 169 145 / .30)}
@media (max-width:768px){
  [data-mf="formpane"] .mfi-b .options-wrapper{grid-template-columns:repeat(2,1fr)}
  [data-mf="formpane"] .brxe-form .mfi-b .options-wrapper label{flex-direction:row;justify-content:flex-start;height:5.6rem;padding:0 1.2rem!important;gap:1rem;text-align:left}
  [data-mf="formpane"] .mfi-b .mfi-check{top:.5rem;right:.5rem;width:14px;height:14px}
}
"""

def falt_b():
    lis = "".join(
        f'<li><input type="radio" id="mfi-b-{k}" name="intresse" value="{n}" required>'
        f'<label for="mfi-b-{k}">{CHECK}{svg(k)}<span>{n}</span></label></li>' for k, n in TJANSTER)
    return ('<div class="form-group mfi mfi-b" role="radiogroup" aria-labelledby="mfi-b-lbl">'
            '<label id="mfi-b-lbl" class="required">Vad vill du ha hjälp med?</label>'
            f'<ul class="options-wrapper">{lis}</ul></div>')

# ---------- C: flervalsrullgardin i Sveasolars mönster, flera val ----------
# Stängd: fältet visar valda tjänster som etiketter med ×. Öppen: vit lista med kryssrutor,
# "Välj alla" överst. Ett dolt <select multiple> bär värdet (det är det som skickas).
X_SVG = ('<svg xmlns="http://www.w3.org/2000/svg" width="12" height="12" viewBox="0 0 24 24" fill="none" '
         'stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg>')

C_CSS = BAS_CSS + """
[data-mf="formpane"] .mfi-c .mfi-ctl{position:relative}
[data-mf="formpane"] .mfi-c select{position:absolute!important;opacity:0!important;width:1px!important;height:1px!important;pointer-events:none;left:0;bottom:0}
[data-mf="formpane"] .mfi-c .mfi-field{display:flex;align-items:center;gap:.8rem;height:5.52rem;padding:0 4.4rem 0 1.2rem;
  background:#f7f7f7;border:2px solid transparent;border-radius:.8rem;cursor:pointer;position:relative;transition:border-color .15s,box-shadow .15s}
[data-mf="formpane"] .mfi-c .mfi-field:hover{border-color:#dcdcdc}
[data-mf="formpane"] .mfi-c.is-open .mfi-field,[data-mf="formpane"] .mfi-c .mfi-field:focus-within{border-color:#00a991;box-shadow:0 0 0 3px rgb(0 169 145 / .30)}
[data-mf="formpane"] .mfi-c .mfi-ph{padding-left:.6rem;font-size:1.6rem;color:#757575;white-space:nowrap}
[data-mf="formpane"] .mfi-c .mfi-tags{display:flex;align-items:center;gap:.6rem;flex:1;min-width:0;overflow:hidden}
[data-mf="formpane"] .mfi-c .mfi-tags:empty{display:none}
[data-mf="formpane"] .mfi-c .mfi-tag{display:inline-flex;align-items:center;gap:.4rem;flex:none;height:3.2rem;padding:0 .4rem 0 1rem;
  background:#fff;border-radius:.4rem;font-size:1.4rem;font-weight:400;color:#171717;line-height:1;white-space:nowrap}
[data-mf="formpane"] .mfi-c .mfi-tag[hidden]{display:none}
[data-mf="formpane"] .mfi-c .mfi-more{padding:0 1rem}
[data-mf="formpane"] .brxe-form .mfi-c .mfi-tag button{display:grid;place-items:center;width:2.4rem;height:2.4rem;margin:0;padding:0!important;
  border:0;border-radius:.4rem;background:transparent!important;color:#4d4d4d;cursor:pointer;min-height:0!important}
[data-mf="formpane"] .brxe-form .mfi-c .mfi-tag button:hover{background:#f0f0f0!important;color:#171717}
[data-mf="formpane"] .brxe-form .mfi-c .mfi-toggle{position:absolute;top:0;right:0;bottom:0;width:4.4rem;display:grid;place-items:center;
  margin:0;padding:0!important;border:0;background:transparent!important;color:#4d4d4d;cursor:pointer;outline:none;min-height:0!important}
[data-mf="formpane"] .mfi-c .mfi-toggle svg{transition:transform .2s}
[data-mf="formpane"] .mfi-c.is-open .mfi-toggle svg{transform:rotate(180deg)}
[data-mf="formpane"] .mfi-c .mfi-panel{position:absolute;top:calc(100% + .8rem);left:0;right:0;z-index:30;margin:0!important;padding:.4rem 0!important;
  list-style:none!important;background:#fff;border:1px solid #ececec;border-radius:.8rem;
  box-shadow:0 10px 15px -3px rgb(0 0 0 / .10),0 4px 6px -4px rgb(0 0 0 / .10)}
[data-mf="formpane"] .mfi-c .mfi-panel[hidden]{display:none!important}
[data-mf="formpane"] .mfi-c .mfi-panel li{margin:0!important;padding:0!important}
[data-mf="formpane"] .mfi-c .mfi-panel li.mfi-all{border-bottom:1px solid #ececec;margin-bottom:.4rem!important;padding-bottom:.4rem!important}
[data-mf="formpane"] .brxe-form .mfi-c .mfi-panel label{display:flex!important;align-items:center;gap:1.2rem;height:4.8rem;margin:0!important;padding:0 1.6rem!important;
  font-size:1.5rem!important;font-weight:400!important;color:#171717!important;line-height:1.2!important;cursor:pointer}
[data-mf="formpane"] .mfi-c .mfi-panel li:hover label,[data-mf="formpane"] .mfi-c .mfi-panel li.is-on label{background:#f7f7f7}
[data-mf="formpane"] .brxe-form .mfi-c .mfi-panel input[type=checkbox]{appearance:none;-webkit-appearance:none;flex:none;width:2.2rem!important;height:2.2rem!important;
  margin:0!important;padding:0!important;position:static!important;opacity:1!important;pointer-events:auto;
  border:1.5px solid #8b8b8b!important;border-radius:.4rem!important;background:#fff no-repeat center/1.6rem!important;box-shadow:none!important;cursor:pointer;transition:background-color .12s,border-color .12s}
[data-mf="formpane"] .brxe-form .mfi-c .mfi-panel li.mfi-all input[type=checkbox]{border-radius:50%!important}
[data-mf="formpane"] .brxe-form .mfi-c .mfi-panel input[type=checkbox]:checked{background-color:#00a991!important;border-color:#00a991!important;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12.5l4.5 4.5L19 7.5'/%3E%3C/svg%3E")!important}
[data-mf="formpane"] .brxe-form .mfi-c .mfi-panel input[type=checkbox]:focus-visible{outline:none;box-shadow:0 0 0 3px rgb(0 169 145 / .30)!important}
"""

C_JS = r"""
(()=>{const root=document.querySelector('.mfi-c');if(!root)return;
const sel=root.querySelector('select'),field=root.querySelector('.mfi-field'),tags=root.querySelector('.mfi-tags'),
ph=root.querySelector('.mfi-ph'),panel=root.querySelector('.mfi-panel'),tog=root.querySelector('.mfi-toggle'),
boxes=[...panel.querySelectorAll('input[data-v]')],all=panel.querySelector('input[data-all]'),X=root.dataset.x;
const setOpen=o=>{root.classList.toggle('is-open',o);tog.setAttribute('aria-expanded',o);panel.hidden=!o};
const render=()=>{const on=boxes.filter(b=>b.checked);
 [...sel.options].forEach(o=>o.selected=on.some(b=>b.dataset.v===o.value));
 all.checked=on.length===boxes.length;boxes.forEach(b=>b.closest('li').classList.toggle('is-on',b.checked));
 ph.hidden=on.length>0;tags.innerHTML='';
 on.forEach(b=>{const t=document.createElement('span');t.className='mfi-tag';
  t.innerHTML='<span></span><button type="button"></button>';t.firstChild.textContent=b.dataset.v;
  const x=t.lastChild;x.innerHTML=X;x.setAttribute('aria-label','Ta bort '+b.dataset.v);
  x.addEventListener('click',e=>{e.stopPropagation();b.checked=false;render()});tags.append(t)});
 if(!on.length)return;
 const more=document.createElement('span');more.className='mfi-tag mfi-more';more.hidden=true;tags.append(more);
 const list=[...tags.querySelectorAll('.mfi-tag:not(.mfi-more)')];let n=0;
 while(tags.scrollWidth>tags.clientWidth&&n<list.length-1){list[list.length-1-n].hidden=true;n++;more.hidden=false;more.textContent='+'+n}};
field.addEventListener('click',()=>setOpen(panel.hidden));
boxes.forEach(b=>b.addEventListener('change',render));
all.addEventListener('change',()=>{boxes.forEach(b=>b.checked=all.checked);render()});
document.addEventListener('click',e=>{if(!root.contains(e.target))setOpen(false)});
root.addEventListener('keydown',e=>{if(e.key==='Escape'&&!panel.hidden){setOpen(false);tog.focus()}});
root.addEventListener('focusout',e=>{if(e.relatedTarget&&!root.contains(e.relatedTarget))setOpen(false)});
addEventListener('resize',render);render();})();
"""

def falt_c():
    opts = "".join(f'<option value="{n}">{n}</option>' for _, n in TJANSTER)
    lis = "".join(f'<li><label><input type="checkbox" data-v="{n}">{n}</label></li>' for _, n in TJANSTER)
    x = X_SVG.replace('"', '&quot;')
    return (f'<div class="form-group mfi mfi-c" data-x="{x}">'
            '<label id="mfi-c-lbl" for="mfi-c-toggle" class="required">Vad vill du ha hjälp med?</label>'
            '<div class="mfi-ctl">'
            f'<select name="intresse[]" multiple required tabindex="-1" aria-hidden="true">{opts}</select>'
            '<div class="mfi-field"><span class="mfi-ph">Välj en eller flera</span><span class="mfi-tags"></span>'
            '<button type="button" id="mfi-c-toggle" class="mfi-toggle" aria-expanded="false" aria-controls="mfi-c-panel" aria-labelledby="mfi-c-lbl">'
            '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'
            '</button></div>'
            f'<ul class="mfi-panel" id="mfi-c-panel" hidden><li class="mfi-all"><label><input type="checkbox" data-all>Välj alla</label></li>{lis}</ul>'
            '</div></div>')

FORNAMN = '<div class="form-group" role="group">\n\t\t\t\t<label for="form-field-ab2be6"'
MEDDELANDE_LABEL = '<label for="form-field-c600d6"'

def bygg(slug, titel, css, falt, fore, js=""):
    s = CLONE
    if fore == "forst":
        i = s.index(FORNAMN)
    else:  # före meddelandefältets form-group
        j = s.index(MEDDELANDE_LABEL)
        i = s.rindex('<div class="form-group"', 0, j)
    s = s[:i] + falt + s[i:]
    s = s.replace("</head>", f"<style id=\"mfi-{slug}\">{css}</style>\n</head>", 1)
    if js:
        s = s.replace("</body>", f"<script id=\"mfi-{slug}-js\">{js}</script>\n</body>", 1)
    s = re.sub(r"<title>.*?</title>", f"<title>{titel}</title>", s, count=1)
    out = ROOT / slug / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(s, encoding="utf-8")
    print("skrev", out.relative_to(ROOT))

bygg("a", "A · Knapprad, flera val – kontaktformuläret", A_CSS, falt_a(), "meddelande")
bygg("b", "B · Ikonkort, ett val – kontaktformuläret", B_CSS, falt_b(), "meddelande")
bygg("c", "C · Rullgardin, flera val – kontaktformuläret", C_CSS, falt_c(), "meddelande", C_JS)

# ---------- Produktionskoden: förhandsvisning med Bricks nativa kryssrutefält ----------
# implementation/intresseval.css + .js gör om fältet till rullgardinen. Den här sidan visar
# att produktionskoden ger samma resultat som c/ (den låsta designen).
def bricks_kryssrutefalt():
    lis = "".join(
        f'<li><input type="checkbox" id="form-field-intrss-{i}" name="form-field-intrss[]" value="{n}" required>'
        f'<label for="form-field-intrss-{i}">{n}</label></li>' for i, (_, n) in enumerate(TJANSTER))
    return ('<div class="form-group" role="group" aria-labelledby="label-intrss">'
            '<label id="label-intrss" class="required">Vad vill du ha hjälp med?</label>'
            f'<ul class="options-wrapper">{lis}</ul></div>')

def bygg_forhandsvisning():
    s = CLONE
    j = s.index(MEDDELANDE_LABEL); i = s.rindex('<div class="form-group"', 0, j)
    s = s[:i] + bricks_kryssrutefalt() + s[i:]
    s = s.replace("</head>", '<link rel="stylesheet" href="../intresseval.css">\n</head>', 1)
    s = s.replace("</body>", '<script src="../intresseval.js"></script>\n</body>', 1)
    s = re.sub(r"<title>.*?</title>", "<title>Production code preview · service selection (Bricks checkbox field)</title>", s, count=1)
    out = ROOT / "implementation/preview/index.html"
    out.parent.mkdir(parents=True, exist_ok=True); out.write_text(s, encoding="utf-8")
    print("skrev", out.relative_to(ROOT))

bygg_forhandsvisning()
