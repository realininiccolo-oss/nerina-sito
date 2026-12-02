"""Configurazione del sito semplice di nerina.eu (spec «sito semplice» §3, con le decisioni del 1/12 del §A).

Lettura: costruisci.py e controlla.py. Cambiare un valore qui cambia le pagine e i controlli 11 e 12.
"""

# Indirizzo del pulsante «Iscriviti» / «Accedi» sulla home. Vuoto = i pulsanti non vengono scritti (§A.2: senza codice
# d'invito non si entra, quindi il sito non porta all'app).
APP_WEB = ""

# True = badge e collegamento a Google Play; False = solo la riga di testo (§A.3).
PLAY_PUBBLICA = False
# Identificativo del pacchetto Android. Serve solo con PLAY_PUBBLICA = True. [V lavoro 09, main 0ba316cc]
# mobile/app.config.ts:69 (non mobile/app.json, che non esiste); la riga 3 dello stesso file dice che va ancora
# confrontato con Play Console [?].
PLAY_ID = "eu.nerina.app"

# «personalizzato» = nessuna tabella di piani e prezzi: la sezione «Prezzi» ha solo l'avviso B9 e la frase del §A.4.
PREZZI_AZIENDE = "personalizzato"

# True = la pagina «Per le aziende» (it, en) ha <meta name="robots" content="noindex">.
AZIENDE_NOINDEX = True

# Variante della riga «Il passero torna» (A3a con le persone, A3b senza). [I lavoro 09] False: in staging
# PASSERO_SENSALE è false, come voleva la regia. Ma A3a è vera anche così (affermazioni.json): il volo «persone nuove»
# propone persone con il deterministico di oggi, il sensale spento cambia solo chi sceglie. Deciso il 2/12 (D-HL): A3b,
# la più prudente. Il controllo 10 pretende `vera` per la variante scelta.
SENSALE = False
