"""Génère les pages, les descriptions et le plan de la série « dirigeants » de 18 h 30.
Usage : python3 outils/serie-dirigeants/generer.py   (depuis la racine du dépôt)"""
import json, pathlib, re
from contenus import VIDEOS, FIN_DESC

R = pathlib.Path(__file__).resolve().parents[2]
NB, FIN = "\u00a0", "\u202f"
DUREE = 27.6

def fr(s):
    """Typographie française dans le texte (hors balises)."""
    out = []
    for p in re.split(r"(<[^>]+>)", s):
        if not p.startswith("<"):
            p = re.sub(r" ([?!:;»])", FIN + r"\1", p).replace("« ", "«" + FIN)
            p = re.sub(r"(\d) (h|personnes|relances|tâches|réponses)\b", r"\1" + NB + r"\2", p)
            p = re.sub(r"\ble (\d+)\b", "le" + NB + r"\1", p)
        out.append(p)
    return "".join(out)

TETE = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><link rel="stylesheet" href="../outils/seeclick.css"><style>
.titre,.moyen,.texte{text-wrap:balance}
.moyen{font-size:76px;margin-bottom:46px}
.note{font:600 42px/1.35 "Inter";color:#D5D8DD;margin-top:44px;text-wrap:balance}
.rep p{font:500 44px/1.35 "Inter";padding:12px 0;text-wrap:balance}
.app{padding:0;overflow:hidden}.app .haut{display:flex;align-items:center;gap:20px;padding:28px 40px;border-bottom:1px solid #2A2E35;font:800 44px "Inter Display"}
.app .haut i{width:22px;height:22px;border-radius:50%;background:var(--cyan)}
.app .corps{padding:8px 40px 36px}.app .ligne{justify-content:space-between;padding:22px 0}
.app small{display:block;font:500 32px/1.3 "Inter";color:var(--gris)}
.etat{position:relative;flex:none;height:50px;width:300px}.etat .tag{position:absolute;right:0;top:0;font-size:26px;white-space:nowrap}
.zone{position:relative;height:104px;margin-top:26px}.zone>div{position:absolute;inset:0}
.clic,.ok{display:flex;align-items:center;justify-content:center;gap:22px;height:100%;border-radius:24px;font:800 42px "Inter Display"}
.clic{background:var(--cyan);color:var(--nuit)}.ok{border:2px solid var(--cyan)}
</style></head>
<body><div class="reel"><div class="grille"></div>
<div class="marque"><img src="../outils/seeclick.svg" alt="SEECLICK" style="height:46px"></div>
"""

def corps(v, s, t):
    """Contenu d'une carte : une demande (mots un par un) ou des lignes."""
    if f"{s}_prompt" in v:
        return f'    <div class="prompt" data-in="{t}" data-anim="words" data-dur="1.6">{fr(v[s + "_prompt"])}</div>'
    return "\n".join(f'    <p data-in="{t+.45*i:.2f}" data-anim="left">{fr(x)}</p>' for i, x in enumerate(v[f"{s}_lignes"]))

def page(v):
    a_corps, b_corps = corps(v, "a", 4.6), corps(v, "b", 9.7)
    lignes = []
    for i, (nom, det, a, ca, b, cb) in enumerate(v["lignes"]):
        if a == b:
            etat = f'<span class="tag {ca}">{fr(a)}</span>'
        else:
            t = 19.6 + .35 * i
            etat = (f'<span class="tag {ca}" data-in="-1" data-dur=".01" data-anim="fade" data-out="{t-.5:.2f}">{fr(a)}</span>'
                    f'<span class="tag {cb}" data-in="{t:.2f}" data-anim="scale" data-dur=".4">{fr(b)}</span>')
        lignes.append(f'      <div class="ligne"><div>{fr(nom)}<small>{fr(det)}</small></div><div class="etat">{etat}</div></div>')
    lignes = "\n".join(lignes)
    return TETE + f"""
<!-- 1. Accroche -->
<div class="scene" data-in="-1" data-dur="0.01" data-out="3.4" data-anim="fade">
  <div class="sur">{fr(v["sur"])}</div>
  <div class="titre" style="font-size:{v["titre_px"]}px">{fr(v["titre"])}</div>
  <div class="texte" style="margin-top:50px">{fr(v["hook2"])}</div>
</div>
<!-- 2. L'astuce : la demande -->
<div class="scene" data-in="3.9" data-out="8.6" data-anim="fade">
  <div class="moyen" data-in="3.9" data-anim="blur">{fr(v["a_titre"])}</div>
  <div class="carte on rep" data-in="4.3" data-anim="scale">
    <div class="lab">{fr(v["a_lab"])}</div>
{a_corps}
  </div>
  <div class="note" data-in="6.4">{fr(v["a_note"])}</div>
</div>
<!-- 3. L'astuce : le résultat -->
<div class="scene" data-in="9.1" data-out="13.4" data-anim="fade">
  <div class="moyen" data-in="9.1" data-anim="blur">{fr(v["b_titre"])}</div>
  <div class="carte rep" data-in="9.4" data-anim="scale">
    <div class="lab">{fr(v["b_lab"])}</div>
{b_corps}
  </div>
  <div class="note c" data-in="11.6">{fr(v["b_note"])}</div>
</div>
<!-- 4. La limite -->
<div class="scene" data-in="13.9" data-out="16.9" data-anim="blur">
  <div class="titre" data-in="13.9" data-anim="blur">{fr(v["l1"])}</div>
  <div class="titre c" style="margin-top:20px" data-in="14.5" data-anim="blur">{fr(v["l2"])}</div>
  <div class="texte" style="margin-top:44px" data-in="15.1">{fr(v["l_texte"])}</div>
</div>
<!-- 5. L'outil sur mesure -->
<div class="scene" data-in="17.4" data-out="23.3" data-anim="fade">
  <div class="sur" style="margin-bottom:22px">Exemple fictif</div>
  <div class="moyen" data-in="17.4" data-anim="blur">{fr(v["o_titre"])}</div>
  <div class="carte on app" data-in="17.7" data-anim="scale">
    <div class="haut"><i></i>{fr(v["app"])}</div>
    <div class="corps">
{lignes}
      <div class="zone">
        <div data-in="20.6" data-out="21.7" data-anim="fade" data-dur=".4"><div class="clic" id="clic">{fr(v["bouton"])}</div></div>
        <div data-in="22" data-anim="scale" data-dur=".4"><div class="ok"><span class="coche">✓</span>{fr(v["ok"])}</div></div>
      </div>
    </div>
  </div>
</div>
<!-- 6. Fin -->
<div class="scene fin" data-in="23.8" data-anim="fade">
  <div class="titre" data-in="23.8" data-anim="blur">Et toi, <span class="c">quel outil te manque{FIN}?</span></div>
  <div style="margin-top:60px" data-in="24.4" data-anim="scale"><span class="bouton">Fais ton diagnostic IA</span></div>
  <div class="texte" style="margin-top:34px" data-in="24.7">Sans engagement<br>Lien en bio</div>
  <div class="par" style="margin-top:60px" data-in="25">avec <img src="../outils/seeclick.svg" alt="SEECLICK"></div>
</div>
</div>
<script src="../outils/base.js"></script>
<script>window.onRender=function(t){{const c=document.getElementById("clic");const k=Math.max(0,1-Math.abs(t-21.5)/.15);c.style.transform="scale("+(1-.06*k)+")";}};</script></body></html>
"""

plan = []
for v in VIDEOS:
    nom = f'{v["date"]}-{v["nom"]}'
    (R / "sources" / f"{nom}.html").write_text(page(v))
    texte = f'{v["desc"]}\n{FIN_DESC}\n\n{v["tags"]}'
    (R / "descriptions" / f'{v["date"]}-serie.md').write_text(texte + "\n")
    plan.append(dict(date=v["date"], heure="18:30", nom=nom, duree=DUREE, son=v["son"], titre=v["tt"], texte=texte, metier="Dirigeants", outil=v["outil"]))
(R / "outils/serie-dirigeants/plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1) + "\n")
print(len(plan), "vidéos")
