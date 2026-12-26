"""Génère les pages sources, les descriptions et le plan des vidéos du 1er au 4 janvier 2027.
Usage : python3 outils/janvier/generer.py   (depuis la racine du dépôt)"""
import json, pathlib, re
from contenus import TIPS, CAS

R = pathlib.Path(__file__).resolve().parents[2]
NB, FIN = "\u00a0", "\u202f"
POS = [(0, 0), (300, 110), (40, 230), (330, 350), (10, 470)]

def fr(s):
    """Typographie française dans le texte (hors balises)."""
    out = []
    for p in re.split(r"(<[^>]+>)", s):
        if not p.startswith("<"):
            p = re.sub(r" ([?!:;»])", FIN + r"\1", p).replace("« ", "«" + FIN)
            p = re.sub(r"(\d) (h|points|jardins|dates|endroits)\b", r"\1" + NB + r"\2", p)
        out.append(p)
    return "".join(out)

TETE = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><link rel="stylesheet" href="../outils/seeclick.css"><style>
.etape,.titre,.moyen,.texte{text-wrap:balance}
.app{padding:0;overflow:hidden}.app .haut{display:flex;align-items:center;gap:20px;padding:30px 40px;border-bottom:1px solid #2A2E35;font:800 44px "Inter Display"}
.app .haut i{width:22px;height:22px;border-radius:50%;background:var(--cyan)}
.app .corps{padding:12px 40px 40px}.app .ligne{justify-content:space-between;padding:26px 0}
.app small{display:block;font:500 32px/1.3 "Inter";color:var(--gris)}
.etat{position:relative;flex:none;height:58px;width:330px}.etat .tag{position:absolute;right:0;top:0;font-size:26px;white-space:nowrap}
.zone{position:relative;height:210px;margin-top:26px}.zone>div{position:absolute;inset:0}
.alerte{font:600 36px/1.3 "Inter";color:#FDE68A;margin-bottom:24px}
.clic{display:block;text-align:center;padding:26px;border-radius:24px;background:var(--cyan);color:var(--nuit);font:800 42px "Inter Display"}
.ok{display:flex;align-items:center;justify-content:center;gap:22px;height:100%;border:2px solid var(--cyan);border-radius:24px;font:800 44px "Inter Display"}
</style></head>
<body><div class="reel"><div class="grille"></div>
<div class="marque"><img src="../outils/seeclick.svg" alt="SEECLICK" style="height:46px"></div>
"""
PIED = """
</div>
<script src="../outils/base.js"></script></body></html>
"""

def tip(v):
    bulles = "\n".join(f'    <div class="bulle" style="position:absolute;left:{l}px;top:{t}px" data-in="{.4+.4*i:.1f}" data-anim="drop">{fr(b)}</div>'
                       for i, ((l, t), b) in enumerate(zip(POS, v["bulles"])))
    lignes = "\n".join(f'    <div class="ligne" data-in="{10.4+.5*i:.1f}" data-anim="left">{fr(t)}<span class="tag {c}">{fr(g)}</span></div>'
                       for i, (t, c, g) in enumerate(v["lignes"]))
    return TETE + f"""
<!-- 1. Accroche -->
<div class="scene" data-in="-1" data-dur="0.01" data-out="3.9" data-anim="fade">
  <div class="sur">{fr(v["sur"])}</div>
  <div class="titre">{fr(v["titre"])}</div>
  <div style="position:relative;margin-top:90px;height:600px;white-space:nowrap">
{bulles}
  </div>
</div>
<!-- 2. Bascule -->
<div class="scene" data-in="4.4" data-out="7.6" data-anim="blur">
  <div class="moyen" data-in="4.4" data-anim="words" data-dur="1">{fr(v["b_moyen"])}</div>
  <div class="titre" style="margin-top:20px" data-in="5.1" data-anim="blur">{fr(v["b_titre"])}</div>
  <div class="filet" data-in="5.8" data-anim="wipe"></div>
  <div class="texte" data-in="5.9">{fr(v["b_texte"])}</div>
</div>
<!-- 3. Méthode -->
<div class="scene" data-in="8.1" data-out="16.4" data-anim="fade">
  <div class="etape" data-in="8.1" data-anim="left"><b>1</b>{fr(v["e1"])}</div>
  <div class="etape" data-in="9" data-anim="left"><b>2</b>{fr(v["e2"])}</div>
  <div class="carte on" style="margin:0 0 44px" data-in="9.8" data-anim="scale">
    <div class="lab">{fr(v["lab"])}</div>
{lignes}
  </div>
  <div class="etape" data-in="13.2" data-anim="left"><b>3</b>{fr(v["e3"])}</div>
</div>
<!-- 4. Vigilance -->
<div class="scene" data-in="16.9" data-out="20" data-anim="blur">
  <div class="titre" data-in="16.9" data-anim="words" data-dur=".8">{fr(v["v1"])}</div>
  <div class="titre c" data-in="17.6" data-anim="blur">{fr(v["v2"])}</div>
  <div class="texte" style="margin-top:44px" data-in="18.1">{fr(v["v_texte"])}</div>
</div>
<!-- 5. Question -->
<div class="scene fin" data-in="20.5" data-anim="fade">
  <div class="titre" data-in="20.5" data-anim="blur">{fr(v["question"])}</div>
  <div style="margin-top:60px" data-in="21.2" data-anim="scale"><span class="bouton">Réponds en commentaire</span></div>
  <div class="par" style="margin-top:70px" data-in="21.5">avec <img src="../outils/seeclick.svg" alt="SEECLICK"></div>
</div>""" + PIED

def cas(v):
    clic = 12.6
    fin_etats = clic + (1.7 if sum(l[2] != l[4] for l in v["lignes"]) > 1 else .9)
    lignes = []
    for i, (nom, det, a, ca, b, cb) in enumerate(v["lignes"]):
        if a == b:
            etat = f'<span class="tag {ca}">{fr(a)}</span>'
        else:
            t = clic + .5 + .35 * i * (len([1 for l in v["lignes"] if l[2] != l[4]]) > 1)
            etat = (f'<span class="tag {ca}" data-in="-1" data-dur=".01" data-anim="fade" data-out="{t-.5:.2f}">{fr(a)}</span>'
                    f'<span class="tag {cb}" data-in="{t:.2f}" data-anim="scale" data-dur=".4">{fr(b)}</span>')
        lignes.append(f'    <div class="ligne" data-in="{8.8+.5*i:.1f}" data-anim="left"><div>{fr(nom)}<small>{fr(det)}</small></div><div class="etat">{etat}</div></div>')
    return TETE + f"""
<!-- 1. Accroche -->
<div class="scene" data-in="-1" data-dur="0.01" data-out="3.6" data-anim="fade">
  <div class="sur">{fr(v["sur"])}</div>
  <div class="titre">{fr(v["hook"])}</div>
  <div class="texte" style="margin-top:56px" data-in="1">{fr(v["hook2"])}</div>
</div>
<!-- 2. La demande -->
<div class="scene" data-in="4.1" data-out="7.6" data-anim="blur">
  <div class="moyen" data-in="4.1" data-anim="words" data-dur=".7">{fr(v["qui"])}</div>
  <div class="moyen" style="margin-top:16px" data-in="4.7" data-anim="blur">a demandé à <span class="c">SEECLICK</span>{FIN}:</div>
  <div class="filet" data-in="5.3" data-anim="wipe"></div>
  <div class="texte" data-in="5.4" style="font-size:54px">{fr(v["demande"])}</div>
</div>
<!-- 3. L'outil -->
<div class="scene" data-in="8.1" data-out="15.6" data-anim="fade">
  <div class="sur">L'outil · Exemple fictif</div>
  <div class="carte on app" data-in="8.1" data-anim="scale">
    <div class="haut"><i></i>{fr(v["app"])}</div>
    <div class="corps">
{chr(10).join(lignes)}
      <div class="zone">
        <div data-in="10.7" data-out="{clic}" data-anim="fade"><div class="alerte">{fr(v["alerte"])}</div><span class="clic" id="clic">{fr(v["bouton"])}</span></div>
        <div data-in="{fin_etats:.2f}" data-anim="scale"><div class="ok"><span class="coche">✓</span>{fr(v["ok"])}</div></div>
      </div>
    </div>
  </div>
</div>
<!-- 4. La main -->
<div class="scene" data-in="16.1" data-out="18.9" data-anim="blur">
  <div class="titre" data-in="16.1" data-anim="blur">{fr(v["main"])}</div>
  <div class="texte" style="margin-top:44px;font-size:54px" data-in="16.8">{fr(v["main_t"])}</div>
</div>
<!-- 5. Fin -->
<div class="scene fin" data-in="19.4" data-anim="fade">
  <div class="titre" data-in="19.4" data-anim="blur">Et toi, <span class="c">quel outil te manque{FIN}?</span></div>
  <div style="margin-top:60px" data-in="20.2" data-anim="scale"><span class="bouton">Diagnostic IA · lien en bio</span></div>
  <div class="texte" style="margin-top:34px" data-in="20.5">Sans engagement<br>Réponse sous 48{NB}h</div>
  <div class="par" style="margin-top:60px" data-in="20.8">avec <img src="../outils/seeclick.svg" alt="SEECLICK"></div>
</div>
<script>window.onRender=function(t){{const c=document.getElementById("clic");const k=Math.max(0,1-Math.abs(t-{clic-.15})/.15);c.style.transform="scale("+(1-.06*k)+")";}};</script>""" + PIED

plan = []
for h, liste, gab in (("12:30", TIPS, tip), ("18:30", CAS, cas)):
    for v in liste:
        nom = f'{v["date"]}-{v["nom"]}'
        (R / "sources" / f"{nom}.html").write_text(gab(v))
        texte = f'{v["desc"]}\n\n{v["tags"]}'
        suf = "" if gab is tip else "-cas"
        (R / "descriptions" / f'{v["date"]}{suf}.md').write_text(texte + "\n")
        heure = "10:00" if v["date"] == "2027-01-03" and gab is tip else h
        plan.append(dict(date=v["date"], heure=heure, nom=nom, son=v["son"], titre=v["tt"], texte=texte, metier=v["metier"], outil=v["outil"]))
plan.sort(key=lambda p: (p["date"], p["heure"]))
(R / "outils/janvier/plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1))
print(len(plan), "vidéos")
