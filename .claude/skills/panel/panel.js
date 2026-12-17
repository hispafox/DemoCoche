const D = JSON.parse(document.getElementById('datos').textContent);
const HOY = D.hoy, SEMANA = new Date(Date.parse(HOY) + 7 * 864e5).toISOString().slice(0, 10);
const $ = id => document.getElementById(id);
const es = (n, d = 0) => n.toLocaleString('es-ES', {minimumFractionDigits: d, maximumFractionDigits: d, useGrouping: 'always'});
// La fecha lleva guiones que no se parten al final de la línea.
const dia = s => s ? s.split('-').reverse().join('\u2011') : '';
const entera = t => t.replace(/(\d\d)-(\d\d)-(\d{4})/g, '$1\u2011$2\u2011$3');
const MESES = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic'];
const suma = (l, f = x => x) => l.reduce((a, x) => a + f(x), 0);
const cuenta = (l, f = x => x) => { const m = new Map(); l.forEach(x => m.set(f(x), (m.get(f(x)) || 0) + 1)); return [...m].sort((a, b) => b[1] - a[1]); };
const nota = f => `obsidian://open?vault=${encodeURIComponent(D.vault)}&file=${encodeURIComponent(f)}`;

// Crea un elemento. El texto entra siempre como texto, nunca como HTML.
function h(et, at = {}, ...hijos) {
  const e = document.createElement(et);
  for (const [k, v] of Object.entries(at)) {
    if (k.startsWith('on')) e.addEventListener(k.slice(2), v);
    else if (k === 'style') e.style.cssText = v;
    else if (v !== false && v != null) e.setAttribute(k, v === true ? '' : v);
  }
  hijos.flat(9).forEach(x => { if (x != null && x !== false) e.append(x); });
  return e;
}

// El recuadro que sale al pasar por encima de un dato, o al llegar con el tabulador.
const globo = $('globo');
function conGlobo(e, valor, texto) {
  const pon = ev => {
    globo.replaceChildren(h('b', {}, valor), h('span', {}, texto));
    globo.style.display = 'block';
    const r = e.getBoundingClientRect(), x = ev.clientX || r.left + r.width / 2, y = ev.clientY || r.top;
    globo.style.left = Math.max(8, Math.min(x + 14, innerWidth - globo.offsetWidth - 8)) + 'px';
    globo.style.top = (y + globo.offsetHeight + 24 > innerHeight ? y - globo.offsetHeight - 12 : y + 16) + 'px';
  };
  e.tabIndex = 0;
  e.setAttribute('role', 'img');
  e.setAttribute('aria-label', `${texto}: ${valor}`);
  e.addEventListener('pointermove', pon);
  e.addEventListener('focus', pon);
  ['pointerleave', 'blur'].forEach(n => e.addEventListener(n, () => { globo.style.display = 'none'; }));
  return e;
}

const FECHA = /^\d\d\u2011\d\d\u2011\d{4}$/;
function tabla(cab, filas, num = []) {
  const celda = (c, i) => h('td', {class: num.includes(i) ? 'n' : typeof c === 'string' && FECHA.test(c) && 'f'}, c);
  return h('div', {class: 'rueda'}, h('table', {},
    h('thead', {}, h('tr', {}, cab.map((c, i) => h('th', {class: num.includes(i) && 'n'}, c)))),
    h('tbody', {}, filas.map(f => h('tr', {}, f.map(celda))))));
}
const vacio = t => h('p', {class: 'vacio'}, t);
const caja = (titulo, sub, cuerpo, datos, ancha) => h('section', {class: 'caja' + (ancha ? ' ancha' : '')},
  h('h2', {}, titulo), h('p', {class: 'sub'}, sub), cuerpo,
  datos && h('details', {class: 'datos'}, h('summary', {}, 'Ver los números'), datos));
const leyenda = s => h('div', {class: 'ley'}, s.map(([n, c]) => h('span', {}, h('i', {style: `background:${c}`}), n)));

// Barras. Cada fila es [nombre, [un valor por serie]].
function barras(filas, series, uni = '') {
  if (!filas.length) return vacio('Nada con estos filtros.');
  const max = Math.max(1, ...filas.map(f => suma(f[1])));
  return h('div', {}, series.length > 1 && leyenda(series), filas.map(([n, v]) => {
    const ultimo = v.findLastIndex(x => x > 0);
    return h('div', {class: 'barra'}, h('span', {}, n), h('div', {class: 'pista'},
      v.map((x, i) => x > 0 && conGlobo(h('div', {class: 'trozo' + (i === ultimo ? ' fin' : ''), style: `width:${x / max * 78}%;background:${series[i][1]}`}),
        es(x) + uni, series.length > 1 ? `${n}, ${series[i][0].toLowerCase()}` : n)),
      h('em', {}, es(suma(v)) + uni)));
  }));
}
const numeros = (cab, filas, dec = 0) => tabla(cab, filas.map(([n, v]) => [n, ...v.map(x => es(x, dec))]), cab.map((_, i) => i).slice(1));

// Estados: siempre con su signo y su nombre, nunca solo con el color.
const SIGNO = {bien: '✓', mal: '!', ojo: '…', va: '›', nada: '·'};
const marca = (tipo, texto) => h('span', {class: 'marca ' + tipo, 'data-i': SIGNO[tipo]}, texto);
const tarde = e => e.estado !== 'Entregado' && e.fecha !== '' && e.fecha < HOY;
const porFecha = (a, b) => (a.fecha || '9999').localeCompare(b.fecha || '9999');
const comoVa = e => e.estado === 'Entregado' ? ['bien', 'Entregada'] : !e.fecha ? ['nada', 'Sin fecha'] : tarde(e) ? ['mal', 'Fecha pasada'] : e.fecha <= SEMANA ? ['ojo', 'Vence en siete días'] : ['nada', 'Más adelante'];
const deTarea = t => t.estado === 'En curso' ? 'va' : t.estado === 'Hecha' ? 'bien' : t.estado.startsWith('Espera') ? 'ojo' : 'nada';
const dePropuesta = s => ({propuesta: ['ojo', 'Sin revisar'], revisada: ['ojo', 'Revisada, sin decidir'], aprobada: ['va', 'Aprobada, sin aplicar'], aplicada: ['bien', 'Aplicada'], rechazada: ['nada', 'Rechazada']}[s] || ['nada', s]);
const deOrden = s => ({Terminada: 'bien', 'En marcha': 'va', Parada: 'mal', 'Sin poder empezar': 'mal'}[s] || 'nada');
const boton = p => h('button', {class: 'enlace', onclick: () => abrir(p)}, `${p.cod} ${p.nombre}`);
const porDecidir = x => ['propuesta', 'revisada'].includes(x.estado);

// Filtros: mandan sobre todas las partes del panel.
const F = {texto: '', familia: '', fase: '', dep: ''};
const llano = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
const elegidos = () => D.proyectos.filter(p => (!F.familia || p.familia === F.familia) && (!F.fase || p.fase === F.fase)
  && (!F.texto || llano(`${p.cod} ${p.nombre} ${p.familia}`).includes(llano(F.texto))));
const suyo = quien => !F.dep || quien === F.dep;

const VISTAS = {
  Resumen(ps) {
    const pend = ps.flatMap(p => p.plan).filter(e => suyo(e.quien) && e.estado !== 'Entregado');
    const tareas = ps.flatMap(p => p.tareas).filter(t => suyo(t.quien) && t.estado !== 'Hecha');
    const cifras = [
      ['Proyectos', ps.length, 'Proyectos'],
      ['Entregas con la fecha pasada', pend.filter(tarde).length, 'Plan'],
      ['Entregas que vencen en siete días', pend.filter(e => e.fecha >= HOY && e.fecha <= SEMANA).length, 'Plan'],
      ['Tareas sin hacer', tareas.length, 'Tareas'],
      ['Propuestas por decidir', ps.flatMap(p => p.propuestas).filter(x => porDecidir(x) && suyo(x.propone)).length, 'Cambios'],
      ['Órdenes sin terminar', ps.flatMap(p => p.ordenes).filter(o => o.estado !== 'Terminada').length, 'Fabricación'],
      ['Fases que no cuadran', ps.filter(p => p.no_cuadra.length).length, 'Fases']];
    const uno = n => [[n, 'var(--s1)']];
    const deps = D.departamentos.filter(suyo);

    const fases = D.fases.map(f => [f, [ps.filter(p => p.fase === f).length]]);
    const SERIES = [['Pendientes', 'var(--s1)'], ['En curso', 'var(--s2)'], ['Esperan a otra', 'var(--s3)']];
    const porDep = deps.map(d => {
      const t = tareas.filter(x => x.quien === d), c = t.filter(x => x.estado === 'En curso').length, e = t.filter(x => x.estado.startsWith('Espera')).length;
      return [d, [t.length - c - e, c, e]];
    }).filter(f => suma(f[1]));
    const pasadas = cuenta(pend.filter(tarde), e => e.quien).map(([n, v]) => [n, [v]]);

    const ens = ['si', 'no', 'pendientes'].map(k => suma(ps, p => p.ensayos[k])), total = suma(ens) || 1;
    const RES = [['Cumplen', 'var(--bien)', '✓'], ['No cumplen', 'var(--mal)', '!'], ['Pendientes', 'var(--nada)', '·']];
    const ensayos = h('div', {}, leyenda(RES.map(r => [`${r[2]} ${r[0]}`, r[1]])), h('div', {class: 'seg'}, ens.map((v, i) => v > 0
      && conGlobo(h('div', {style: `flex:${v};background:${RES[i][1]}${i === 2 ? ';color:#0b0b0b' : ''}`}, v / total > .08 && `${Math.round(v / total * 100)} %`), es(v), RES[i][0]))));

    const nc = ps.flatMap(p => p.nc);
    const causas = cuenta(nc, x => x.causa).map(([c]) => [c, [suma(nc.filter(x => x.causa === c), x => x.coste)]]).sort((a, b) => b[1][0] - a[1][0]);
    const prov = cuenta(ps.flatMap(p => p.sin_existencias)).slice(0, 8).map(([n, v]) => [n, [v]]);

    const riesgos = ps.flatMap(p => p.riesgos.map(r => ({...r, p}))).filter(r => suyo(r.quien));
    const N = ['Alta', 'Media', 'Baja'], I = ['Bajo', 'Medio', 'Alto'];
    const cuantos = (a, b) => riesgos.filter(r => r.prob === a && r.imp === b).length, mx = Math.max(1, ...N.flatMap(a => I.map(b => cuantos(a, b))));
    const tono = v => !v ? 'background:var(--plano);color:var(--tinta2)' : v / mx <= .34 ? 'background:var(--r1)' : v / mx <= .67 ? 'background:var(--r2)' : 'background:var(--r3);color:var(--rt3)';
    const matriz = h('div', {class: 'matriz'}, h('span', {}), I.map(i => h('span', {}, `Impacto ${i.toLowerCase()}`)), N.map(a => [h('span', {}, `Probabilidad ${a.toLowerCase()}`),
      I.map(b => conGlobo(h('div', {class: 'celda', style: tono(cuantos(a, b))}, es(cuantos(a, b))), `${es(cuantos(a, b))} riesgos`, `Probabilidad ${a.toLowerCase()} e impacto ${b.toLowerCase()}`))]));

    return [
      h('div', {class: 'cifras'}, cifras.map(([n, v, ir]) => h('button', {class: 'cifra', onclick: () => ve(ir)}, h('b', {}, es(v)), h('span', {}, n)))),
      h('div', {class: 'rejilla libre'},
        caja('Proyectos por fase', 'Lo que dice la ficha de cada uno', barras(fases, uno('Proyectos')), numeros(['Fase', 'Proyectos'], fases)),
        caja('Tareas por departamento', 'Las que están sin hacer', barras(porDep, SERIES), numeros(['Departamento', ...SERIES.map(s => s[0])], porDep)),
        vienen(pend),
        caja('Entregas con la fecha pasada', 'Por el departamento que responde de ellas', barras(pasadas, uno('Entregas')), numeros(['Departamento', 'Entregas'], pasadas)),
        caja('Ensayos', `${es(suma(ens))} ensayos de los requisitos`, ensayos, tabla(['Resultado', 'Ensayos'], ens.map((v, i) => [RES[i][0], es(v)]), [1])),
        caja('Lo que cuestan las no conformidades', `${es(nc.length)} no conformidades y ${es(suma(nc, x => x.coste))} €, según su causa`, barras(causas, uno('Coste'), ' €'), numeros(['Causa', 'Coste (€)'], causas, 2)),
        caja('Proveedores que nos paran', 'Piezas críticas de cada uno que están a cero en el almacén. Los ocho con más', barras(prov, uno('Piezas')), numeros(['Proveedor', 'Piezas críticas a cero'], prov)),
        caja('Riesgos abiertos', `${es(riesgos.length)} riesgos, por probabilidad e impacto`, matriz,
          tabla(['Los de probabilidad e impacto altos', 'Proyecto', 'Lo vigila'], riesgos.filter(r => r.imp === 'Alto' && r.prob === 'Alta').map(r => [r.que, boton(r.p), r.quien]))))];
  },

  Proyectos(ps) {
    return h('div', {class: 'fases'}, D.fases.map(f => {
      const l = ps.filter(p => p.fase === f);
      return h('section', {}, h('h2', {}, f + ' ', h('small', {}, es(l.length))), l.map(tarjeta));
    }));
  },

  Estado(ps) {
    const medidor = (v, t, n) => conGlobo(h('div', {class: 'medidor'}, h('i', {style: `width:${t ? v / t * 100 : 0}%`})), `${es(v)} de ${es(t)}`, n);
    return caja('Cómo está cada proyecto', 'Lo hecho, lo que falta y lo primero que hay que hacer. El nombre abre el detalle', tabla(['Proyecto', 'Fase', 'Entregas hechas', 'Ensayos que cumplen', 'Tareas sin hacer', 'Lo siguiente'], ps.map(p => {
      const e = p.plan.filter(x => x.estado === 'Entregado').length, t = p.ensayos.si + p.ensayos.no + p.ensayos.pendientes;
      return [boton(p), p.fase, h('div', {class: 'con'}, medidor(e, p.plan.length, 'Entregas hechas'), `${e} de ${p.plan.length}`), h('div', {class: 'con'}, medidor(p.ensayos.si, t, 'Ensayos que cumplen'), `${es(p.ensayos.si)} de ${es(t)}`),
        es(p.tareas.filter(x => x.estado !== 'Hecha').length), entera(p.sigue[0] || '')];
    }), [4]), null, true);
  },

  Fases(ps) {
    const no = ps.filter(p => p.no_cuadra.length).sort((a, b) => D.fases.indexOf(b.fase) - D.fases.indexOf(a.fase));
    const si = ps.filter(p => p.siguiente && !p.no_cuadra.length);
    return h('div', {class: 'rejilla'},
      caja('Fases que no cuadran', `En ${no.length} de ${ps.length} proyectos, a los documentos les falta algo para la fase que dice la ficha`,
        no.length ? tabla(['Proyecto', 'La ficha dice', 'Le falta'], no.map(p => [boton(p), p.fase, p.no_cuadra.join('. ')])) : vacio('Todas cuadran.'), null, true),
      caja('Qué les falta a los demás para pasar', 'Los que sí tienen lo de su fase',
        si.length ? tabla(['Proyecto', 'Está en', 'Pasaría a', 'Le falta'], si.map(p => [boton(p), p.fase, p.siguiente, p.para_pasar.length ? p.para_pasar.join('. ') : marca('bien', 'Nada: puede pasar')])) : vacio('Ninguno con estos filtros.'), null, true));
  },

  Plan(ps) {
    const l = ps.map(p => [p, p.plan.filter(e => suyo(e.quien) && e.fecha)]).filter(x => x[1].length);
    if (!l.length) return vacio('Ninguna entrega con estos filtros.');
    const f = l.flatMap(x => x[1].map(e => e.fecha)).concat(HOY).sort(), u = new Date(f.at(-1));
    const a = Date.parse(f[0].slice(0, 8) + '01'), b = Date.UTC(u.getUTCFullYear(), u.getUTCMonth() + 1, 1), x = s => (Date.parse(s) - a) / (b - a) * 100;
    const ms = [];
    for (const d = new Date(a); d < b; d.setUTCMonth(d.getUTCMonth() + 1)) ms.push(d.toISOString().slice(0, 10));
    const cada = Math.ceil(ms.length / 14), C = {bien: 'var(--bien)', mal: 'var(--mal)', ojo: 'var(--ojo)', nada: 'var(--s1)'};
    const punto = (p, e) => {
      const [t, n] = comoVa(e);
      return conGlobo(h('div', {class: 'punto' + (t === 'mal' ? ' hueco' : ''), style: `left:${x(e.fecha)}%;--c:${C[t]}`}), e.que, `${p.cod}, ${dia(e.fecha)}. ${e.quien}. ${n}`);
    };
    return caja('Las entregas en el tiempo', 'Un punto por entrega, y la raya discontinua es hoy. El nombre abre el proyecto', h('div', {},
      leyenda([['Entregada', C.bien], ['Fecha pasada (hueco)', C.mal], ['Vence en siete días', C.ojo], ['Más adelante', C.nada]]),
      h('div', {class: 'rueda'}, h('div', {class: 'linea'},
        h('div', {class: 'fila'}, h('span', {}), h('div', {class: 'eje'}, ms.map((m, i) => i % cada === 0 && h('span', {class: 'mes', style: `left:${x(m)}%`}, `${MESES[+m.slice(5, 7) - 1]} ${m.slice(2, 4)}`)))),
        l.map(([p, en]) => h('div', {class: 'fila'}, h('button', {onclick: () => abrir(p), title: p.nombre}, `${p.cod} ${p.nombre}`),
          h('div', {class: 'eje'}, h('div', {class: 'hoy', style: `left:${x(HOY)}%`}), en.map(e => punto(p, e)))))))),
      tabla(['Proyecto', 'Entrega', 'Fecha', 'Responsable', 'Cómo va'], l.flatMap(([p, en]) => en.filter(e => e.estado !== 'Entregado').map(e => [p, e]))
        .sort((m, n) => m[1].fecha.localeCompare(n[1].fecha)).map(([p, e]) => [boton(p), e.que, dia(e.fecha), e.quien, marca(...comoVa(e))])), true);
  },

  Tareas(ps) {
    const orden = t => t.estado === 'En curso' ? 0 : t.estado.startsWith('Espera') ? 2 : 1;
    const l = ps.flatMap(p => p.tareas.filter(t => suyo(t.quien) && t.estado !== 'Hecha').map(t => [p, t])).sort((a, b) => orden(a[1]) - orden(b[1]));
    return caja('Tareas sin hacer', `${es(l.length)} tareas. Primero, las que están en curso`,
      tabla(['Proyecto', 'N.º', 'Qué hay que hacer', 'Quién', 'De dónde sale', 'Estado'], l.map(([p, t]) => [boton(p), t.n, t.que, t.quien, t.sale, marca(deTarea(t), t.estado)])), null, true);
  },

  Cambios(ps) {
    const orden = ['propuesta', 'revisada', 'aprobada', 'aplicada', 'rechazada'];
    const l = ps.flatMap(p => p.propuestas.filter(x => suyo(x.propone)).map(x => [p, x]))
      .sort((a, b) => orden.indexOf(a[1].estado) - orden.indexOf(b[1].estado) || b[1].fecha.localeCompare(a[1].fecha));
    return caja('Propuestas de cambio', 'Primero, las que esperan una decisión', l.length
      ? tabla(['Propuesta', 'Proyecto', 'Propone', 'Fecha', 'Cómo está', 'Decidió'], l.map(([p, x]) => [enlaceCambio(p, x), boton(p), x.propone, dia(x.fecha), marca(...dePropuesta(x.estado)), x.decide]))
      : vacio('Ninguna con estos filtros.'), null, true);
  },

  'Fabricación'(ps) {
    const l = ps.filter(p => p.fab);
    if (!l.length) return vacio('Ningún proyecto con orden de fabricación con estos filtros.');
    const ordenes = l.flatMap(p => p.ordenes.map(o => [p, o])).sort((a, b) => a[1].empieza.localeCompare(b[1].empieza));
    const faltan = l.map(p => [`${p.cod} ${p.nombre}`, [p.fab.faltan]]).sort((a, b) => b[1][0] - a[1][0]);
    const impide = cuenta(l.flatMap(p => p.fab.condiciones.filter(c => !c.vale)), c => c.que.replace(/para (\d+ unidades|una unidad)/, 'de la orden')).map(([n, v]) => [n, [v]]);
    return h('div', {class: 'rejilla'},
      caja('Órdenes', 'Por la fecha en que empiezan', tabla(['Orden', 'Proyecto', 'Qué es', 'Unidades', 'Empieza', 'Acaba', 'Estado'],
        ordenes.map(([p, o]) => [o.orden, boton(p), o.que, o.unidades, dia(o.empieza), dia(o.acaba), marca(deOrden(o.estado), o.estado)])), null, true),
      caja('Referencias que faltan', 'Las que no llegan en el almacén para la orden de cada proyecto', barras(faltan, [['Referencias', 'var(--s1)']]), numeros(['Proyecto', 'Referencias'], faltan)),
      caja('Qué impide empezar', 'En cuántos proyectos falla cada condición', barras(impide, [['Proyectos', 'var(--s1)']]), numeros(['Condición', 'Proyectos'], impide)));
  },

  'Skills y agentes'() {
    const una = x => h('section', {class: 'caja'}, h('h2', {}, x.nombre), h('p', {}, x.que), x.pide && h('code', {}, x.pide),
      x.skills && x.skills.length > 0 && h('p', {class: 'sub'}, 'Se apoya en: ' + x.skills.join(', ')),
      x.ficha && h('a', {class: 'acc', href: nota(x.ficha)}, 'Abrir su documentación en Obsidian'));
    return [h('h2', {}, `${D.skills.length} skills`), h('p', {class: 'sub'}, 'Cómo se hace cada tarea. Claude elige la que toca por lo que le pides'), h('div', {class: 'tarj'}, D.skills.map(una)),
      h('h2', {}, `${D.agentes.length} agentes`), h('p', {class: 'sub'}, 'Quién la hace. Cada uno tiene su encargo y sus skills'), h('div', {class: 'tarj'}, D.agentes.map(una))];
  }
};

const enlaceCambio = (p, x) => h('a', {href: nota(`proyectos/${p.carpeta}/cambios/${x.nombre}`)}, x.nombre.slice(6));

function vienen(pend) {
  const ms = [];
  for (let i = 0, d = new Date(HOY.slice(0, 8) + '01'); i < 12; i++, d.setUTCMonth(d.getUTCMonth() + 1)) ms.push(d.toISOString().slice(0, 7));
  const v = ms.map(k => pend.filter(e => e.fecha >= HOY && e.fecha.startsWith(k)).length), mx = Math.max(1, ...v);
  const mes = k => MESES[+k.slice(5) - 1];
  return caja('Entregas que vienen', 'Las que quedan por entregar, mes a mes', h('div', {},
    h('div', {class: 'cols'}, v.map((x, i) => h('div', {class: 'col'}, x === mx && h('span', {}, es(x)), x > 0 && conGlobo(h('i', {style: `height:${x / mx * 86}%;background:var(--s1)`}), es(x), `${mes(ms[i])} de ${ms[i].slice(0, 4)}`)))),
    h('div', {class: 'ejex'}, ms.map(k => h('span', {}, mes(k))))), tabla(['Mes', 'Entregas'], ms.map((k, i) => [`${mes(k)} de ${k.slice(0, 4)}`, es(v[i])]), [1]));
}

function tarjeta(p) {
  const quedan = p.plan.filter(e => e.estado !== 'Entregado'), s = quedan.filter(tarde).sort(porFecha)[0] || quedan[0], n = p.propuestas.filter(porDecidir).length;
  return h('button', {class: 'ficha', onclick: () => abrir(p)}, p.foto ? h('img', {src: encodeURI(p.foto), alt: '', loading: 'lazy'}) : h('span', {}),
    h('div', {}, h('b', {}, p.nombre), h('span', {}, `${p.cod}, ${p.familia}`), s && h('span', {}, s.fecha ? `${s.que}, ${dia(s.fecha)}` : s.que),
      s && comoVa(s)[0] !== 'nada' && marca(...comoVa(s)), n > 0 && h('span', {}, n === 1 ? '1 cambio por decidir' : `${n} cambios por decidir`)));
}

function abrir(p) {
  const d = $('detalle'), doc = (f, n) => h('a', {href: nota(`proyectos/${p.carpeta}/${f}`)}, n), vivas = p.tareas.filter(t => t.estado !== 'Hecha');
  const docs = ['Diseño base', 'Diagramas', 'Requisitos', 'Ensayos', 'Piezas', 'Plan', 'Tareas', 'Riesgos'].concat(p.fab ? ['Fabricación'] : []);
  d.replaceChildren(h('div', {class: 'dent'},
    h('div', {class: 'cab'}, p.foto && h('img', {src: encodeURI(p.foto), alt: `${p.nombre}. Imagen hecha con IA`}),
      h('div', {}, h('h2', {}, `${p.cod} ${p.nombre}`), h('p', {class: 'sub'}, `${p.familia}. Fase: ${p.fase}. Entrega: ${dia(p.entrega) || 'sin fecha'}. Coste objetivo: ${p.coste ? es(p.coste) + ' €' : 'sin definir'}`), p.no_cuadra.length > 0 && marca('ojo', `Le falta algo para estar en ${p.fase}`)),
      h('button', {class: 'cerrar', onclick: () => d.close()}, 'Cerrar')),
    h('h3', {}, 'Abrir en Obsidian'), h('p', {class: 'docs'}, doc(p.carpeta, 'Ficha'), doc(`${p.cod} Estado`, 'Estado'), docs.map(n => doc(`${p.cod} ${n}`, n))),
    h('h3', {}, 'Lo siguiente'), h('ol', {}, p.sigue.map(x => h('li', {}, entera(x)))),
    h('h3', {}, 'Hecho y por hacer'), tabla(['', 'Hecho', 'Falta'], [
      ['Entregas', es(p.plan.filter(e => e.estado === 'Entregado').length), es(p.plan.filter(e => e.estado !== 'Entregado').length)],
      ['Ensayos', `${es(p.ensayos.si)} que cumplen`, `${es(p.ensayos.pendientes)} por hacer y ${es(p.ensayos.no)} que no cumplen`],
      ['Tareas', es(p.tareas.length - vivas.length), es(vivas.length)],
      ['Piezas críticas', `${es(p.criticas - p.sin_existencias.length)} en el almacén`, `${es(p.sin_existencias.length)} a cero`],
      ['Cambios', `Aplicados: ${es(p.propuestas.filter(x => x.estado === 'aplicada').length)}`, `Por decidir: ${es(p.propuestas.filter(porDecidir).length)}`]]),
    h('h3', {}, 'Plan'), tabla(['Entrega', 'Fecha', 'Responsable', 'Cómo va'], p.plan.map(e => [e.que, dia(e.fecha), e.quien, marca(...comoVa(e))])),
    p.no_cuadra.length > 0 && [h('h3', {}, `Para estar en ${p.fase}, como dice su ficha`), h('ul', {}, p.no_cuadra.map(x => h('li', {}, x)))],
    p.siguiente && [h('h3', {}, `Para pasar a ${p.siguiente}`), p.para_pasar.length ? h('ul', {}, p.para_pasar.map(x => h('li', {}, x))) : marca('bien', 'No le falta nada')],
    p.propuestas.length > 0 && [h('h3', {}, 'Cambios'), tabla(['Propuesta', 'Propone', 'Cómo está'], p.propuestas.map(x => [enlaceCambio(p, x), x.propone, marca(...dePropuesta(x.estado))]))],
    p.reuniones.length > 0 && [h('h3', {}, 'Reuniones'), tabla(['Fecha', 'Tema'], p.reuniones.map(r => [dia(r.fecha), h('a', {href: nota(`proyectos/${p.carpeta}/reuniones/${r.nombre}`)}, r.tema)]))],
    p.fab && [h('h3', {}, `Fabricación, orden ${p.fab.orden}`), tabla(['Qué tiene que estar', 'Cómo está', '¿Vale?'], p.fab.condiciones.map(c => [c.que, c.como, marca(c.vale ? 'bien' : 'mal', c.vale ? 'Sí' : 'No')]))],
    h('h3', {}, `Tareas sin hacer: ${vivas.length}`), tabla(['N.º', 'Qué hay que hacer', 'Quién', 'Estado'], vivas.map(t => [t.n, t.que, t.quien, marca(deTarea(t), t.estado)])),
    p.riesgos.length > 0 && [h('h3', {}, 'Riesgos abiertos'), tabla(['Qué puede pasar', 'Probabilidad', 'Impacto', 'Qué se hace'], p.riesgos.map(r => [r.que, r.prob, r.imp, r.hace]))]));
  d.showModal();
  d.scrollTop = 0;
}
$('detalle').addEventListener('click', e => { if (e.target === $('detalle')) $('detalle').close(); });

let actual = decodeURIComponent(location.hash.slice(1));
if (!VISTAS[actual]) actual = 'Resumen';
function pinta() {
  const ps = elegidos();
  globo.style.display = 'none';
  [...$('pestanas').children].forEach(b => b.setAttribute('aria-selected', b.dataset.v === actual));
  $('filtros').hidden = actual === 'Skills y agentes';
  $('cuantos').textContent = `${ps.length} de ${D.proyectos.length} proyectos` + (F.dep ? '. El departamento filtra entregas, tareas, cambios y riesgos' : '');
  $('quitar').hidden = !Object.values(F).some(Boolean);
  $('vista').replaceChildren(...[VISTAS[actual](ps)].flat(9));
}
function ve(v) { actual = v; history.replaceState(null, '', '#' + encodeURIComponent(v)); pinta(); scrollTo(0, 0); }

Object.keys(VISTAS).forEach(v => $('pestanas').append(h('button', {role: 'tab', 'data-v': v, onclick: () => ve(v)}, v)));
const elige = (k, n, l) => h('select', {'aria-label': n, id: 'f-' + k, onchange: e => { F[k] = e.target.value; pinta(); }}, h('option', {value: ''}, n), l.map(x => h('option', {value: x}, x)));
$('filtros').append(
  h('input', {type: 'search', placeholder: 'Buscar un proyecto', 'aria-label': 'Buscar un proyecto', id: 'f-texto', oninput: e => { F.texto = e.target.value; pinta(); }}),
  elige('familia', 'Todas las familias', [...new Set(D.proyectos.map(p => p.familia))].sort((a, b) => a.localeCompare(b, 'es'))),
  elige('fase', 'Todas las fases', D.fases), elige('dep', 'Todos los departamentos', D.departamentos),
  h('span', {class: 'cuantos', id: 'cuantos'}),
  h('button', {class: 'tema', id: 'quitar', hidden: true, onclick: () => { Object.keys(F).forEach(k => { F[k] = ''; $('f-' + k).value = ''; }); pinta(); }}, 'Quitar filtros'));
$('cuando').textContent = `Datos a ${dia(HOY)}. Hecho el ${D.hecho}`;
$('pie').textContent = 'Para ponerlo al día, pide en Claude Code «Pon al día el panel» y recarga esta página. Los números salen de los documentos del vault. Todo es inventado, y las fotos están hechas con IA.';
$('tema').onclick = () => {
  const o = document.documentElement, oscuro = o.dataset.theme ? o.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme:dark)').matches;
  o.dataset.theme = oscuro ? 'light' : 'dark';
};
pinta();
