/* nerina.eu · il passero della home si muove (lavoro 01 del 5/12/2026). File scritto da strumenti/costruisci.py:
   si cambiano strumenti/passero-motore.js (questo codice) e strumenti/moto-attesa.json (i valori di Design), non /passero.js.
   Stato «attesa» del LEGGIMI di Design (giro 20, d-animazioni-2026-12-02): respiro e mosse a caso, con le formule
   «Dalla posa alle trasformazioni». Livelli (D-IW): piena = tutto; semplice = posa ferma (se più del 15 % dei
   fotogrammi arriva in ritardo, come nell'app); ferma = posa ferma, con prefers-reduced-motion. Fermo anche con la
   pagina nascosta, fuori vista, mentre si scorre o col dito sulla pagina: torna alla posa ferma in 200 ms.
   Nessuna richiesta di rete, nessun cookie, niente memoria nel browser. */
(function () {
  "use strict";
  var D = /*DATI*/null;
  var svg = document.getElementById("passero");
  if (!svg || !window.requestAnimationFrame) return;
  var ridotto = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : null;

  function bezier(p) {
    var x1 = p[0], y1 = p[1], x2 = p[2], y2 = p[3];
    function c(t, a, b) { return 3 * a * t * (1 - t) * (1 - t) + 3 * b * t * t * (1 - t) + t * t * t; }
    return function (x) {
      if (x <= 0) return 0;
      if (x >= 1) return 1;
      var lo = 0, hi = 1, t = x;
      for (var i = 0; i < 24; i++) { t = (lo + hi) / 2; if (c(t, x1, x2) < x) lo = t; else hi = t; }
      return c(t, y1, y2);
    };
  }
  var CURVE = {};
  for (var n in D.curve) CURVE[n] = bezier(D.curve[n]);
  var morbido = CURVE.morbido;

  var G = {};
  ["volo", "assetto", "corpo", "piumaggio", "corpo-contorno", "coda", "coda-sopra", "coda-sotto", "testa", "pupilla",
   "palpebra", "palpebra-inf", "becco-sup", "becco-inf", "bocca", "gola", "ala-vicina-chiusa", "ala-lontana-chiusa",
   "ala-vicina-aperta", "ala-lontana-aperta", "scapolari"].forEach(function (k) { G[k] = document.getElementById("p-" + k); });

  function base() {
    var P = {}, k;
    for (k in D.posa_zero) P[k] = D.posa_zero[k];
    for (k in D.posa) P[k] = D.posa[k];
    return P;
  }
  var RIPOSO = base();

  function f(x) { return Math.round(x * 1000) / 1000; }
  function rot(a, x, y) { return "rotate(" + f(a) + " " + x + " " + y + ")"; }
  function metti(g, tr, op) {
    if (!g) return;
    if (tr !== null) g.setAttribute("transform", tr);
    if (op !== undefined) g.setAttribute("opacity", f(op));
  }

  // «Dalla posa alle trasformazioni»: le stesse formule del motore (zampe e ombre restano ferme: nell'attesa non cambiano).
  function disegna(P) {
    metti(G.volo, "translate(" + f(P.tx) + " " + f(P.ty) + ") translate(4 -30) scale(" + f(P.face * P.sc) + " " + f(P.sc) +
      ") translate(-4 30)", P.op);
    metti(G.assetto, "translate(" + f(P.sway) + " " + f(P.crouch) + ") " + rot(P.pitch, 4, -14));
    var sx, sy;
    if (P.fluff < 0) { sx = 1 + 0.6 * P.br; sy = 1 + 0.07 * P.fluff + P.br; }
    else { sx = 1 + 0.06 * P.fluff + 0.6 * P.br; sy = 1 + 0.1 * P.fluff + P.br; }
    var gonfia = "translate(2 -26) scale(" + f(sx) + " " + f(sy) + ") translate(-2 26)";
    var u = morbido(Math.max(0, Math.min(1, (P.fluff - 0.9) / 0.1)));
    metti(G.corpo, gonfia);
    metti(G.piumaggio, gonfia, u);
    metti(G["corpo-contorno"], null, 1 - u);
    metti(G.coda, rot(P.tail, -33, -31));
    metti(G["coda-sopra"], rot(-5 * P.fan, -33, -31));
    metti(G["coda-sotto"], rot(4.5 * P.fan, -33, -31));
    metti(G.testa, "translate(" + f(P.hx + (P.hs < 0 ? 20 : 0)) + " " + f(P.hy) + ") " + rot(P.hr - P.stab * P.pitch, 20, -44) +
      " translate(20 -44) scale(" + P.hs + " 1) translate(-20 44)");
    metti(G.pupilla, "translate(" + f(0.3 * P.gx) + " " + f(0.3 * P.gy) + ")");
    metti(G.palpebra, "translate(34 -57.2) scale(1 " + f(Math.max(0.01, P.lid)) + ") translate(-34 57.2)", P.lid > 0.03 ? 1 : 0);
    metti(G["palpebra-inf"], "translate(34 -50.8) scale(1 " + f(Math.max(0.01, P.li)) + ") translate(-34 50.8)", P.li > 0.03 ? 1 : 0);
    metti(G["becco-sup"], rot(-5 * P.beak, 39.5, -51.5));
    metti(G["becco-inf"], rot(18 * P.beak, 39.5, -51));
    metti(G.bocca, null, Math.min(1, 1.5 * P.beak));
    metti(G.gola, "translate(33 -41) scale(" + f(1 + 0.14 * P.throat) + ") translate(-33 41)");
    metti(G["ala-vicina-chiusa"], rot(-P.wLift, 14, -42), 1 - P.wO);
    metti(G["ala-lontana-chiusa"], rot(-0.8 * P.wLift, 14, -42), 1 - P.wO);
    metti(G["ala-vicina-aperta"], null, P.wO);
    metti(G["ala-lontana-aperta"], null, P.wO);
    metti(G.scapolari, null, P.scap);
  }

  // Le mosse dello stato «attesa»: catena continua, scelte a caso col loro peso, mai la stessa due volte di fila.
  var A = D.attesa, AMP = D.ampiezza, mossa = null, ultima = null;
  function caso(a, b) { return a + Math.random() * (b - a); }
  function scegli(t) {
    var scelte = A.mosse.filter(function (m) { return m.id !== ultima; });
    var tot = 0, i, r;
    for (i = 0; i < scelte.length; i++) tot += scelte[i].peso;
    r = Math.random() * tot;
    for (i = 0; i < scelte.length; i++) { r -= scelte[i].peso; if (r <= 0) break; }
    var m = scelte[Math.min(i, scelte.length - 1)];
    ultima = m.id;
    var tenuta = caso(0.8, 1.3), segno = m.verso_a_caso && Math.random() < 0.5 ? -1 : 1, k = caso(0.75, 1.15);
    var tracce = (m.tracce || []).map(function (tr) {
      var o = {}, c;
      for (c in tr) o[c] = tr[c];
      o.tenuta_ms = tr.tenuta_ms * tenuta;
      o.v = tr.assoluto ? tr.valore : tr.valore * k * (AMP[tr.parametro] || 1) *
        ((tr.parametro === "hr" || tr.parametro === "gx") ? segno : 1);
      return o;
    });
    var dur = Array.isArray(m.durata_ms) ? caso(m.durata_ms[0], m.durata_ms[1]) : m.durata_ms;
    tracce.forEach(function (o) { dur = Math.max(dur, o.inizio_ms + o.salita_ms + o.tenuta_ms + o.ritorno_ms); });
    return { t0: t, dur: dur, tracce: tracce };
  }
  function applica(P, m, t) {
    var tau = t - m.t0;
    m.tracce.forEach(function (o) {
      var x = tau - o.inizio_ms, e;
      if (x <= 0) return;
      if (x < o.salita_ms) e = CURVE[o.curva_salita](x / o.salita_ms);
      else if (x < o.salita_ms + o.tenuta_ms) e = 1;
      else if (x < o.salita_ms + o.tenuta_ms + o.ritorno_ms)
        e = 1 - CURVE[o.curva_ritorno]((x - o.salita_ms - o.tenuta_ms) / o.ritorno_ms);
      else return;
      if (o.parametro === "hs") { if (e > 0.5) P.hs = o.v; }          // solo ±1: il verso cambia in un fotogramma
      else if (o.assoluto) P[o.parametro] += (o.v - P[o.parametro]) * e;
      else P[o.parametro] += o.v * e;
    });
  }

  var R = A.respiro, accesa = 0, avvio = 0, corre = false, ultimoT = 0, posaOra = base(), spegni = null, livello = "piena";
  var misura = { da: 0, n: 0, tardi: 0 };
  function fermo() { return document.hidden || fuori || scorre || dito; }
  var fuori = false, scorre = false, dito = false, timerScorre = 0;

  function passo(t) {
    if (!corre) return;
    var dt = ultimoT ? t - ultimoT : 0;
    ultimoT = t;
    // livello: dopo 1,5 s di riscaldamento, 3 s di misura; oltre il 15 % di fotogrammi in ritardo → semplice
    if (livello === "piena" && t - avvio > 1500 && misura.n < 1e6) {
      if (!misura.da) misura.da = t;
      if (t - misura.da < 3000) { misura.n++; if (dt > Math.max(20, 1.5 * 16.7)) misura.tardi++; }
      else if (misura.n > 0) {
        if (misura.tardi / misura.n > 0.15) { livello = "semplice"; svg.setAttribute("data-livello", "semplice"); ferma(true); return; }
        misura.n = 1e6;
      }
    }
    var P = base();
    if (spegni) {                                               // torna alla posa ferma in 200 ms (morbido)
      var e = morbido((t - spegni.t0) / 200);
      for (var c in P) if (typeof P[c] === "number") P[c] = spegni.da[c] + (P[c] - spegni.da[c]) * e;
      P.hs = e < 0.5 ? spegni.da.hs : 1;
      disegna(P);
      if (e >= 1) { corre = false; spegni = null; }
      else requestAnimationFrame(passo);
      return;
    }
    accesa = Math.min(1, accesa + dt / 400);                    // accensione del respiro in 400 ms
    var s = (t - avvio) / 1000, rs = 0.5 - 0.5 * Math.cos(2 * Math.PI * s / R.fluff_periodo_s);
    P.pitch += accesa * R.pitch_ampiezza * Math.sin(2 * Math.PI * s / R.pitch_periodo_s);
    P.fluff += accesa * R.fluff_ampiezza * rs;
    P.br += accesa * R.br_ampiezza * rs;
    if (t - avvio > 1500) {                                     // le mosse partono 1,5 s dopo
      if (!mossa || t - mossa.t0 > mossa.dur) mossa = scegli(t);
      applica(P, mossa, t);
    }
    P.gx = Math.max(-1, Math.min(1, P.gx));
    P.gy = Math.max(-1, Math.min(1, P.gy));
    posaOra = P;
    disegna(P);
    requestAnimationFrame(passo);
  }
  function parti() {
    if (corre || livello !== "piena" || (ridotto && ridotto.matches) || fermo()) return;
    corre = true; spegni = null; accesa = 0; mossa = null; ultimoT = 0;
    requestAnimationFrame(function (t) { avvio = t; passo(t); });
  }
  function ferma(subito) {
    if (!corre) { if (subito) disegna(base()); return; }
    if (subito) { corre = false; spegni = null; disegna(base()); return; }
    if (!spegni) spegni = { t0: performance.now(), da: posaOra };
  }
  function aggiorna() { if (fermo()) ferma(false); else parti(); }

  document.addEventListener("visibilitychange", aggiorna);
  window.addEventListener("scroll", function () {
    scorre = true; aggiorna();
    clearTimeout(timerScorre);
    timerScorre = setTimeout(function () { scorre = false; aggiorna(); }, 300);
  }, { passive: true });
  window.addEventListener("pointerdown", function () { dito = true; aggiorna(); }, { passive: true });
  window.addEventListener("pointerup", function () { dito = false; aggiorna(); }, { passive: true });
  window.addEventListener("pointercancel", function () { dito = false; aggiorna(); }, { passive: true });
  if (window.IntersectionObserver) {
    new IntersectionObserver(function (voci) { fuori = !voci[0].isIntersecting; aggiorna(); }).observe(svg);
  }
  if (ridotto) {
    var cambia = function () { if (ridotto.matches) ferma(true); else parti(); };
    if (ridotto.addEventListener) ridotto.addEventListener("change", cambia); else if (ridotto.addListener) ridotto.addListener(cambia);
  }
  disegna(base());
  parti();
})();
