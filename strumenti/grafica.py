"""Pezzi grafici del sito semplice: il marchio (file WebP, passero e scritta insieme, mai staccati) e le bandiere.

Marchio dell'identità v1 (D-IO, 4/12): marchio-v1-*, ricavati dai PNG di note-code\\identita-v1.

Dalla v6 restano solo questi: via il passero rifatto in chat, la scritta, l'omino, le illustrazioni e le icone.
"""


def logo(classe="logo", piccolo=False, alt="", misure=None):
    """Il marchio come <picture>: chiaro e scuro secondo il telefono. Misure dei file: 360, 900, 1500 px di larghezza.
    `misure` = attributo sizes (di partenza: 180px il piccolo, la colonna il grande)."""
    w = 360 if piccolo else 900
    insieme = lambda modo: ", ".join(f"/immagini/marchio-v1-{modo}-{x}.webp {x}w" for x in (360, 900, 1500))
    misure = misure or ("180px" if piccolo else "(max-width: 40rem) 80vw, 34rem")
    return (f'<picture class="{classe}"><source media="(prefers-color-scheme: dark)" srcset="{insieme("scuro")}" '
            f'sizes="{misure}"><img src="/immagini/marchio-v1-chiaro-{w}.webp" srcset="{insieme("chiaro")}" sizes="{misure}" '
            f'width="{w}" height="{round(w * 873 / 1763)}" alt="{alt}" decoding="async"></picture>')


def marchio(href, etichetta):
    return f'<a class="marchio" href="{href}" aria-label="{etichetta}">{logo(piccolo=True)}</a>'


_N_BANDIERE = [0]


def bandiera(codice):
    """Bandiere tonde, 20 px. it: tricolore; en: Union Jack semplificata (bandiera del Regno Unito)."""
    if codice == "it":
        disegno = ('<rect width="7" height="21" fill="#009246"/><rect x="7" width="7" height="21" fill="#fff"/>'
                   '<rect x="14" width="7" height="21" fill="#ce2b37"/>')
    else:
        disegno = ('<rect width="21" height="21" fill="#012169"/>'
                   '<path d="M0 0L21 21M21 0L0 21" stroke="#fff" stroke-width="4.2"/>'
                   '<path d="M0 0L21 21M21 0L0 21" stroke="#c8102e" stroke-width="1.6"/>'
                   '<path d="M10.5 0V21M0 10.5H21" stroke="#fff" stroke-width="6"/>'
                   '<path d="M10.5 0V21M0 10.5H21" stroke="#c8102e" stroke-width="3.4"/>')
    _N_BANDIERE[0] += 1
    ident = f"band-{codice}-{_N_BANDIERE[0]}"
    return (f'<svg class="bandiera" viewBox="0 0 21 21" width="20" height="20" aria-hidden="true" focusable="false">'
            f'<defs><clipPath id="{ident}"><circle cx="10.5" cy="10.5" r="10.5"/></clipPath></defs>'
            f'<g clip-path="url(#{ident})">{disegno}</g>'
            f'<circle cx="10.5" cy="10.5" r="10" fill="none" stroke="currentColor" stroke-opacity=".18"/></svg>')
