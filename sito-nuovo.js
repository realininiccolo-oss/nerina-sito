/* Nerina, sito nuovo. Nessuna richiesta fuori dal sito, niente cookie, niente memoria nel browser. */
(function () {
  'use strict';
  document.documentElement.classList.add('js');
  var uno = function (s, e) { return (e || document).querySelector(s); };
  var tutti = function (s, e) { return Array.prototype.slice.call((e || document).querySelectorAll(s)); };
  var premi = function (lista, scelto) { lista.forEach(function (b) { b.setAttribute('aria-pressed', b === scelto ? 'true' : 'false'); }); };

  /* incisioni e passero: partono fermi, si muovono quando si vedono; mai per chi ha chiesto meno movimento */
  var calma = window.matchMedia('(prefers-reduced-motion: reduce)');
  var muovi = function (img) {
    var a = new Image();
    a.onload = function () { if (!calma.matches) { img.dataset.fermo = img.src; img.src = a.src; } };
    a.src = img.dataset.viva;
  };
  if ('IntersectionObserver' in window) {
    var occhio = new IntersectionObserver(function (voci) {
      if (calma.matches) return;
      voci.forEach(function (v) { if (v.isIntersecting) { occhio.unobserve(v.target); muovi(v.target); } });
    }, { rootMargin: '60px' });
    var guarda = function () { tutti('img[data-viva]').forEach(function (i) { if (!i.dataset.fermo) occhio.observe(i); }); };
    var cambia = function () {
      if (calma.matches) tutti('img[data-fermo]').forEach(function (i) { i.src = i.dataset.fermo; delete i.dataset.fermo; });
      else guarda();
    };
    if (calma.addEventListener) calma.addEventListener('change', cambia);
    if (document.readyState === 'complete') guarda(); else window.addEventListener('load', guarda);
  }

  /* Accedi è chiuso: si scuote, il telefono vibra se può, e per quattro secondi dice perché */
  tutti('[data-chiuso]').forEach(function (b) {
    var dice = b.nextElementSibling, via;
    b.addEventListener('click', function () {
      b.classList.remove('scuoti'); void b.offsetWidth; b.classList.add('scuoti');
      if (navigator.vibrate) navigator.vibrate([30, 40, 30]);
      dice.textContent = 'Per ora si entra solo su invito.';
      clearTimeout(via);
      via = setTimeout(function () { dice.textContent = ''; }, 4000);
    });
    b.addEventListener('animationend', function () { b.classList.remove('scuoti'); });
  });

  /* casa: fin dove lo mandi, e dove sei */
  var zona = uno('.zona');
  if (zona) {
    var distanze = tutti('.distanze button', zona), posti = tutti('.posti button', zona);
    distanze.forEach(function (b) {
      b.addEventListener('click', function () {
        zona.dataset.km = b.dataset.km;
        uno('.km', zona).textContent = b.textContent;
        uno('.dice', zona).textContent = b.dataset.dice;
        premi(distanze, b);
      });
    });
    posti.forEach(function (b) {
      b.addEventListener('click', function () {
        var paese = uno('.paese img', zona), posa = uno('.posa img', zona), nuovo = new Image();
        premi(posti, b);
        nuovo.onload = function () {
          if (b.getAttribute('aria-pressed') !== 'true') return;
          paese.src = nuovo.src;
          posa.src = '/immagini/paesaggi/posatoio-' + b.dataset.posa + '.webp';
          zona.dataset.paese = b.dataset.paese;
        };
        nuovo.src = '/immagini/paesaggi/' + b.dataset.paese + '.webp';
      });
    });
  }

  /* il tuo mestiere: si scrive, o si tocca */
  var elenco = uno('#elenco');
  if (elenco) {
    var dati = JSON.parse(elenco.textContent), M = dati.mestieri, scelto = 'Falegname';
    var cerca = uno('#cerca'), muro = uno('#muro'), vuoto = uno('#vuoto');
    var piano = function (s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/\u2019/g, "'"); };
    var per = function (n) { return M.filter(function (m) { return m[0] === n; })[0]; };
    var trova = function (q) {
      var k = piano(q).trim();
      if (!k) return dati.prese.map(per);
      return M.map(function (m) {
        var n = piano(m[0]), p = piano(m[6]);
        var v = n.indexOf(k) === 0 ? 0 : n.indexOf(k) > 0 ? 1 : p.split(',').some(function (w) { return w && (w.indexOf(k) === 0 || k.indexOf(w) === 0); }) ? 2 : p.indexOf(k) >= 0 ? 3 : 9;
        return [v, m];
      }).filter(function (x) { return x[0] < 9; }).sort(function (a, b) { return a[0] - b[0]; }).slice(0, 8).map(function (x) { return x[1]; });
    };
    var figura = function (m) {
      var i = new Image(260, 200);
      i.alt = ''; i.src = '/immagini/mestieri/' + m[5] + '.webp';
      return i;
    };
    var righe = function (ul, voci) {
      ul.textContent = '';
      voci.forEach(function (v) {
        var li = document.createElement('li');
        if (typeof v === 'string') li.textContent = v;
        else v.forEach(function (t) { var s = document.createElement('span'); s.textContent = t; li.appendChild(s); });
        ul.appendChild(li);
      });
    };
    var mostra = function (nome) {
      var m = per(nome), cura = m[1] === 'R', ente = m[1] === 'grande', r = dati.risposte[m[1]];
      scelto = nome;
      uno('#m-nome').textContent = m[0];
      uno('#m-frase').textContent = cura ? '«' + m[0] + ', vicino a casa»' : '«' + m[2] + '»';
      uno('#m-figura').replaceChildren(figura(m));
      uno('#m-normale').hidden = cura || ente;
      uno('#m-spiega').hidden = !(cura || ente);
      if (r) {
        righe(uno('#m-arrivi'), m[3]);
        uno('#m-si').textContent = r[0]; uno('#m-no').textContent = r[1];
        uno('#m-dici').textContent = 'Dici: ' + r[2].charAt(0).toLowerCase() + r[2].slice(1) + '.';
      } else {
        uno('#m-spiega').textContent = cura
          ? 'Il passero mostra la tua pagina: titoli, servizi, orari, prezzi. Il motivo per cui ti cercano resta alla persona, e a te non arriva niente finché non ti scrive lei.'
          : 'Scrivete l’avviso una volta sola. A chi lo chiede il passero risponde con le vostre parole, senza cambiarle, e porta alla vostra pagina.';
      }
      uno('#m-listino').hidden = !m[4].length;
      righe(uno('#m-prezzi'), m[4]);
      tutti('button', muro).forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.nome === nome ? 'true' : 'false'); });
    };
    var disegna = function (lista) {
      muro.textContent = '';
      lista.forEach(function (m) {
        var b = document.createElement('button'), s = document.createElement('span');
        b.type = 'button'; b.dataset.nome = m[0]; s.textContent = m[0];
        b.setAttribute('aria-pressed', m[0] === scelto ? 'true' : 'false');
        b.append(figura(m), s); muro.appendChild(b);
      });
    };
    muro.addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) mostra(b.dataset.nome); });
    cerca.addEventListener('input', function () {
      var l = trova(cerca.value);
      vuoto.hidden = !!l.length;
      if (cerca.value.trim() && l.length && l[0][0] !== scelto) mostra(l[0][0]);
      disegna(l);
    });
  }
})();
