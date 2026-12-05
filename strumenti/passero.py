"""Il passero della home (lavoro 01 del 5/12/2026): scena, passero a parti, colori e movimento.

Da note-code\\identita-v1\\esportazioni\\_esporta\\d-animazioni-2026-12-02 (Design, giro 20) con
note-code\\sito-2026-12-05\\01-colori.py e 01-scena.py, che scrivono:
- immagini/scena/recanati-{chiaro,scuro}.svg (livelli fermi della pagina Passero e piedistallo, colori già calcolati);
- strumenti/passero.svg (le parti annidate, colori var(--p-…)), passero-colori.json, moto-attesa.json.
Qui: il passero dentro la pagina con la posa ferma dello stato «attesa» già scritta (senza JavaScript, o con il
movimento ridotto, si vede quella), /passero.css (i colori, chiaro e scuro) e /passero.js (il movimento).
"""
import json
import pathlib
import re

QUI = pathlib.Path(__file__).resolve().parent
RADICE = QUI.parent
# Il riquadro della scena in unità del passero (piedi in 0,0): lo stesso di immagini/scena/recanati-*.svg.
VISTA = "-296 -234.44 592 349"


def moto():
    return json.loads((QUI / "moto-attesa.json").read_text(encoding="utf-8"))


def _morbido(x):
    """La curva «morbido» (cubic-bezier 0.45, 0, 0.25, 1), come in passero-motore.js."""
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    c = lambda t, a, b: 3 * a * t * (1 - t) ** 2 + 3 * b * t * t * (1 - t) + t ** 3
    lo, hi, t = 0.0, 1.0, x
    for _ in range(24):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if c(t, 0.45, 0.25) < x else (lo, t)
    return c(t, 0, 1)


def _f(x):
    x = round(x, 3)
    return str(int(x)) if x == int(x) else repr(x)


def posa_ferma():
    m = moto()
    p = dict(m["posa_zero"])
    p.update(m["posa"])
    return p


def attributi(p):
    """{id del gruppo: (transform o None, opacità o None)}: le formule del LEGGIMI, come disegna() di passero-motore.js."""
    rot = lambda a, x, y: f"rotate({_f(a)} {_f(x)} {_f(y)})"
    if p["fluff"] < 0:
        sx, sy = 1 + 0.6 * p["br"], 1 + 0.07 * p["fluff"] + p["br"]
    else:
        sx, sy = 1 + 0.06 * p["fluff"] + 0.6 * p["br"], 1 + 0.1 * p["fluff"] + p["br"]
    gonfia = f"translate(2 -26) scale({_f(sx)} {_f(sy)}) translate(-2 26)"
    u = _morbido(max(0.0, min(1.0, (p["fluff"] - 0.9) / 0.1)))
    t_dita = 10   # dita piegate sul colmo del tetto (Recanati)
    return {
        "volo": (f"translate({_f(p['tx'])} {_f(p['ty'])}) translate(4 -30) scale({_f(p['face'] * p['sc'])} {_f(p['sc'])}) "
                 "translate(-4 30)", p["op"]),
        "assetto": (f"translate({_f(p['sway'])} {_f(p['crouch'])}) {rot(p['pitch'], 4, -14)}", None),
        "corpo": (gonfia, None), "piumaggio": (gonfia, u), "corpo-contorno": (None, 1 - u),
        "coda": (rot(p["tail"], -33, -31), None),
        "coda-sopra": (rot(-5 * p["fan"], -33, -31), None), "coda-sotto": (rot(4.5 * p["fan"], -33, -31), None),
        "testa": (f"translate({_f(p['hx'] + (20 if p['hs'] < 0 else 0))} {_f(p['hy'])}) "
                  f"{rot(p['hr'] - p['stab'] * p['pitch'], 20, -44)} translate(20 -44) scale({_f(p['hs'])} 1) "
                  "translate(-20 44)", None),
        "pupilla": (f"translate({_f(0.3 * p['gx'])} {_f(0.3 * p['gy'])})", None),
        "palpebra": (f"translate(34 -57.2) scale(1 {_f(max(0.01, p['lid']))}) translate(-34 57.2)",
                     1 if p["lid"] > 0.03 else 0),
        "palpebra-inf": (f"translate(34 -50.8) scale(1 {_f(max(0.01, p['li']))}) translate(-34 50.8)",
                         1 if p["li"] > 0.03 else 0),
        "becco-sup": (rot(-5 * p["beak"], 39.5, -51.5), None), "becco-inf": (rot(18 * p["beak"], 39.5, -51), None),
        "bocca": (None, min(1, 1.5 * p["beak"])),
        "gola": (f"translate(33 -41) scale({_f(1 + 0.14 * p['throat'])}) translate(-33 41)", None),
        "ala-vicina-chiusa": (rot(-p["wLift"], 14, -42), 1 - p["wO"]),
        "ala-lontana-chiusa": (rot(-0.8 * p["wLift"], 14, -42), 1 - p["wO"]),
        "ala-vicina-aperta": (None, p["wO"]), "ala-lontana-aperta": (None, p["wO"]),
        "scapolari": (None, p["scap"]),
        "foglia-1": (None, 1 if p["leaves"] >= 1 else 0), "foglia-2": (None, 1 if p["leaves"] >= 2 else 0),
        "foglia-3": (None, 1 if p["leaves"] >= 3 else 0),
        "dita-vicine-avanti": (rot(t_dita, 5, 0.4), None), "dita-vicine-dietro": (rot(-0.7 * t_dita, 5, 0.4), None),
        "dita-lontane-avanti": (rot(t_dita, -0.5, 0.4), None), "dita-lontane-dietro": (rot(-0.7 * t_dita, -0.5, 0.4), None),
    }


def html(etichetta=""):
    """L'<svg> del passero sopra la scena: stesso riquadro e stesso taglio (xMidYMid slice) dell'immagine di sfondo."""
    corpo = (QUI / "passero.svg").read_text(encoding="utf-8").strip()
    for nome, (tr, op) in attributi(posa_ferma()).items():
        extra = (f' transform="{tr}"' if tr else "") + (f' opacity="{_f(op)}"' if op is not None and op != 1 else "")
        corpo, n = re.subn(rf'<g id="p-{re.escape(nome)}">', f'<g id="p-{nome}"{extra}>', corpo, count=1)
        if n != 1:
            raise SystemExit(f"strumenti/passero.svg: manca il gruppo p-{nome}")
    return (f'<svg id="passero" class="passero" viewBox="{VISTA}" preserveAspectRatio="xMidYMid slice" '
            f'aria-hidden="true" focusable="false">{corpo}</svg>')


def css():
    """passero.css: i colori del passero (formule di Design sui gettoni Recanati, calcolati da 01-colori.py)."""
    c = json.loads((QUI / "passero-colori.json").read_text(encoding="utf-8"))
    blocco = lambda modo: "".join(f"{k}:{v};" for k, v in sorted(c[modo].items()))
    return ("/* nerina.eu, colori del passero della home (lavoro 01 del 5/12/2026). File scritto da strumenti/costruisci.py\n"
            "   da strumenti/passero-colori.json: le formule di Design (passero-v12.css) sui gettoni Recanati, già calcolate. */\n"
            f".passero{{{blocco('chiaro')}}}\n"
            f"@media (prefers-color-scheme: dark){{.passero{{{blocco('scuro')}}}}}\n")


def js():
    dati = moto()
    dati = {k: dati[k] for k in ("fonte", "curve", "posa_zero", "posa", "ampiezza", "attesa")}
    testo = (QUI / "passero-motore.js").read_text(encoding="utf-8")
    if testo.count("/*DATI*/null") != 1:
        raise SystemExit("strumenti/passero-motore.js: manca /*DATI*/null")
    return testo.replace("/*DATI*/null", json.dumps(dati, ensure_ascii=False, separators=(",", ":")))


def scrivi():
    (RADICE / "passero.css").write_text(css(), encoding="utf-8", newline="\n")
    (RADICE / "passero.js").write_text(js(), encoding="utf-8", newline="\n")

