"""Lee los documentos del vault y hace Panel.html, Gestión.md, «Tareas de todos.md» y el Estado de cada proyecto.
También pone al día las fichas de los proveedores y la fase de cada proyecto en la tabla de su familia.

Uso, desde la carpeta del vault:
    python .claude/skills/panel/panel.py                     con la fecha de hoy
    python .claude/skills/panel/panel.py --fecha 2026-12-17  con otra fecha
"""
import collections
import datetime as dt
import json
import pathlib
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")
AQUI = pathlib.Path(__file__).resolve().parent
VAULT = AQUI.parents[2]
FASES = ["Idea", "Diseño", "Prototipo", "Validación", "Producción"]
DEPARTAMENTOS = ["Mecánica", "Electrónica", "Software", "Calidad", "Compras", "Fabricación", "Dirección"]
DOCUMENTOS = ["Diseño base", "Diagramas", "Requisitos", "Ensayos", "Piezas", "Hallazgos", "No conformidades", "Cambios de piezas", "Plan", "Tareas", "Riesgos"]
avisos = []


def leer(ruta):
    return ruta.read_text(encoding="utf-8") if ruta.exists() else ""


def cabecera(texto):
    m = re.match(r"---\n(.*?)\n---", texto, re.S)
    pares = re.findall(r"(?m)^([\w-]+):[ \t]*(.*)$", m[1]) if m else []
    return {k: v.strip().strip('"') for k, v in pares}


def limpio(celda):
    celda = re.sub(r"\[\[([^\]|\\]+)\\?\|([^\]]+)\]\]", r"\2", celda)
    return re.sub(r"\[\[([^\]]+)\]\]", r"\1", celda).strip()


def tabla(texto, columna):
    """La primera tabla que tenga esa columna, como lista de diccionarios."""
    for bloque in re.findall(r"(?:^\|.*\|[ \t]*$\n?)+", texto, re.M):
        filas = [[limpio(x) for x in re.split(r"(?<!\\)\|", f.strip())[1:-1]] for f in bloque.strip().splitlines()]
        if columna in filas[0]:
            return [dict(zip(filas[0], f)) for f in filas[2:]]
    return []


def numero(s):
    s = (s or "").replace("€", "").strip().replace(".", "").replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return 0.0


def fecha(s):
    m = re.fullmatch(r"(\d\d)-(\d\d)-(\d{4})", (s or "").strip())
    return f"{m[3]}-{m[2]}-{m[1]}" if m else ""  # sin fecha, o «a definir por»


def dia(iso):
    return "-".join(reversed(iso.split("-"))) if iso else "sin fecha"


def departamento(s):
    return s.replace("Diseño mecánico", "Mecánica")


def lo_que_falta(fase, p):
    """Lo que no se cumple para estar en esa fase. Es la tabla de la skill pasar-de-fase."""
    falta, sin_entregar = [], []
    if fase != "Idea":
        falta += [f"La ficha no tiene {n}" for n, v in (("fecha de entrega", p["entrega"]), ("coste objetivo", p["coste"])) if not v]
    piden = {"Diseño": ["Requisitos aprobados"], "Prototipo": ["Revisión de diseño", "Planos para prototipo"],
             "Validación": ["Prototipo montado"], "Producción": ["Informe de ensayos", "Expediente técnico"]}
    for i in range(1, FASES.index(fase) + 1 if fase in FASES else 0):
        for nombre in piden[FASES[i]]:
            e = next((x for x in p["plan"] if x["que"] == nombre), None)
            if e and e["estado"] != "Entregado":
                sin_entregar.append(nombre[0].lower() + nombre[1:])
    if sin_entregar:
        falta.append("Sin entregar: " + " y ".join([", ".join(sin_entregar[:-1])] * (len(sin_entregar) > 1) + sin_entregar[-1:]))
    if fase in ("Validación", "Producción") and p["criticas_sin_proveedor"]:
        falta.append(f"Piezas críticas sin proveedor: {p['criticas_sin_proveedor']}")
    if fase == "Producción":
        if p["ensayos"]["pendientes"]:
            falta.append(f"Ensayos pendientes: {p['ensayos']['pendientes']}")
        if p["ensayos"]["no"]:
            falta.append(f"Muestras que no cumplen: {p['ensayos']['no']}")
    if fase != "Idea" and p["bloquean"]:
        falta.append(f"Hallazgos que bloquean: {p['bloquean']}")
    return falta


def proyecto(carpeta):
    cod = carpeta.name[:5]
    doc = lambda n: leer(carpeta / f"{cod} {n}.md")
    ficha = cabecera(leer(carpeta / f"{carpeta.name}.md"))
    if not ficha:
        avisos.append(f"{carpeta.name}: no encuentro su ficha")
        return None
    p = {"cod": cod, "nombre": carpeta.name[6:], "carpeta": carpeta.name, "familia": ficha.get("familia", ""),
         "fase": ficha.get("fase", ""), "inicio": ficha.get("inicio", ""), "entrega": ficha.get("entrega", ""),
         "coste": numero(ficha.get("coste_objetivo", "").replace(".", ","))}
    foto = carpeta / "img" / f"{cod}-foto.jpg"
    p["foto"] = f"proyectos/{carpeta.name}/img/{foto.name}" if foto.exists() else ""
    p["plan"] = [{"que": x["Entrega"], "fecha": fecha(x["Fecha"]), "quien": departamento(x["Responsable"]), "estado": x["Estado"]}
                 for x in tabla(doc("Plan"), "Entrega")]
    p["tareas"] = [{"n": x["N.º"], "que": x["Qué hay que hacer"], "quien": departamento(x["Quién"]), "sale": x["De dónde sale"], "estado": x["Estado"]}
                   for x in tabla(doc("Tareas"), "Qué hay que hacer") if x["Qué hay que hacer"]]
    p["riesgos"] = [{"n": x["N.º"], "que": x["Qué puede pasar"], "prob": x["Probabilidad"], "imp": x["Impacto"], "hace": x["Qué se hace"],
                     "quien": x["Quién lo vigila"]} for x in tabla(doc("Riesgos"), "Qué puede pasar") if x.get("Estado") == "Abierto"]
    ens = collections.Counter(x["Resultado"] for x in tabla(doc("Ensayos"), "Resultado"))
    p["ensayos"] = {"si": ens["Cumple"], "no": ens["No cumple"], "pendientes": sum(ens.values()) - ens["Cumple"] - ens["No cumple"]}
    p["bloquean"] = sum(x["Gravedad"] == "Bloquea" and not x["Cerrado"] for x in tabla(doc("Hallazgos"), "Gravedad"))
    p["nc"] = [{"causa": x["Causa"], "coste": numero(x["Coste (€)"]), "abierta": x["Estado"] != "Cerrada"} for x in tabla(doc("No conformidades"), "Causa")]
    piezas = tabla(doc("Piezas"), "En almacén")
    criticas = [x for x in piezas if x["Crítica"] == "Sí"]
    p["_piezas"] = piezas
    p["criticas"] = len(criticas)
    p["sin_existencias"] = [x["Proveedor"] or "Sin proveedor" for x in criticas if numero(x["En almacén"]) == 0]
    p["criticas_sin_proveedor"] = sum(not x["Proveedor"] for x in criticas)
    p["propuestas"] = []
    for f in sorted((carpeta / "cambios").glob("*.md")) if (carpeta / "cambios").exists() else []:
        c = cabecera(leer(f))
        if c.get("tipo") == "propuesta":
            p["propuestas"].append({"nombre": f.stem, "propone": c.get("propone", ""), "fecha": c.get("fecha", ""), "estado": c.get("estado", ""), "decide": c.get("decide", "")})
    p["reuniones"] = [{"nombre": f.stem, "fecha": cabecera(leer(f)).get("fecha", ""), "tema": cabecera(leer(f)).get("tema", "")}
                      for f in sorted((carpeta / "reuniones").glob("*.md"))] if (carpeta / "reuniones").exists() else []
    p["versiones"] = [{"doc": f.stem, "version": x["Versión"], "fecha": x["Fecha"], "que": x["Qué cambia"]} for f in sorted(carpeta.glob("*.md"))
                      for x in tabla(leer(f), "Qué cambia") if x["Versión"] not in ("", "1")]
    p["documentos"] = [n for n in DOCUMENTOS if doc(n)]
    texto = doc("Fabricación")
    p["ordenes"], p["fab"] = [], None
    if texto:
        c = cabecera(texto)
        p["fab"] = {"orden": c.get("orden", ""), "unidades": int(numero(c.get("unidades", ""))), "faltan": int(numero(c.get("piezas_que_faltan", "")))}
        p["fab"]["condiciones"] = [{"que": x["Qué tiene que estar"], "como": x["Cómo está"], "vale": x["¿Vale?"] == "Sí"} for x in tabla(texto, "¿Vale?")]
        p["ordenes"] = [{"orden": x["Orden"], "que": x["Qué es"], "unidades": x["Unidades"], "empieza": fecha(x["Empieza"]), "acaba": fecha(x["Acaba"]), "estado": x["Estado"]}
                        for x in tabla(texto, "Orden")]
    orden = [x["quien"] for x in p["plan"] if x["estado"] != "Entregado"]
    p["responsable"] = departamento(ficha.get("responsable", "")) or (orden[0] if orden else "")
    if p["fase"] not in FASES:
        avisos.append(f"{cod}: la fase «{p['fase']}» no es ninguna de las cinco")
    p["no_cuadra"] = lo_que_falta(p["fase"], p)
    piden = ["Requisitos aprobados", "Revisión de diseño", "Planos para prototipo", "Prototipo montado", "Expediente técnico"]
    sin = [n for n in piden if p["plan"] and n not in [e["que"] for e in p["plan"]]]
    if sin:
        avisos.append(f"{cod}: el plan no tiene {' ni '.join('«' + n + '»' for n in sin)}, y al comprobar la fase no cuentan")
    sig = FASES.index(p["fase"]) + 1 if p["fase"] in FASES else 9
    p["siguiente"] = FASES[sig] if sig < len(FASES) else ""
    p["para_pasar"] = lo_que_falta(p["siguiente"], p) if p["siguiente"] else []
    for nombre in ("Plan", "Tareas", "Piezas", "Ensayos"):
        if not doc(nombre):
            avisos.append(f"{cod}: falta el documento {nombre}")
    return p


VACIOS = ("Ahora mismo, a ninguno.", "Ninguna.")


def apartado(texto, titulo, cuerpo):
    """Cambia lo que hay debajo de un título, hasta el título siguiente."""
    nuevo = f"## {titulo}\n\n{cuerpo.strip()}\n"
    patron = rf"(?ms)^## {re.escape(titulo)}\n.*?(?=^## |\Z)"
    if re.search(patron, texto):
        return re.sub(patron, lambda m: nuevo + ("\n" if m.end() < len(texto) else ""), texto, count=1)
    return texto if cuerpo in VACIOS else texto.rstrip() + "\n\n" + nuevo


def proveedores(ps):
    piezas = collections.defaultdict(list)
    for p in ps:
        for x in p["_piezas"]:
            if x["Proveedor"]:
                piezas[x["Proveedor"]].append((p, x))
    fichas = {f.stem: f for f in (VAULT / "proveedores").glob("*.md") if cabecera(leer(f)).get("tipo") == "proveedor"}
    for nombre in sorted(set(piezas) - set(fichas)):
        avisos.append(f"{nombre}: sale en las piezas y no tiene ficha de proveedor")
    cambiadas = []
    for nombre, f in sorted(fichas.items()):
        suyas = piezas[nombre]
        proyectos = list(dict.fromkeys(p["carpeta"] for p, _ in suyas))
        cero = sorted(((p, x) for p, x in suyas if x["Crítica"] == "Sí" and numero(x["En almacén"]) == 0), key=lambda y: -numero(y[1]["Plazo (días)"]))
        antes = texto = leer(f)
        for clave, valor in (("proyectos", len(proyectos)), ("piezas", len(suyas)), ("criticas_sin_existencias", len(cero))):
            texto = re.sub(rf"(?m)^{clave}:.*$", f"{clave}: {valor}", texto, count=1)
        texto = apartado(texto, "A qué proyectos sirve", " · ".join(f"[[{c}]]" for c in proyectos) or VACIOS[0])
        texto = apartado(texto, "Piezas críticas sin existencias", "| Proyecto | Pieza | Plazo (días) |\n|---|---|---|\n" + "".join(
            f"| [[{p['carpeta']}]] | {x['Referencia']} {x['Pieza']} | {x['Plazo (días)']} |\n" for p, x in cero) if cero else VACIOS[1])
        texto = apartado(texto, "Todas las piezas", "| Referencia | Pieza | Plazo (días) | En almacén | Crítica |\n|---|---|---|---|---|\n" + "".join(
            f"| {x['Referencia']} | {x['Pieza']} | {x['Plazo (días)']} | {x['En almacén']} | {x['Crítica']} |\n" for _, x in suyas) if suyas else VACIOS[1])
        if texto != antes:
            f.write_text(texto, encoding="utf-8", newline="\n")
            cambiadas.append(nombre)
    return cambiadas


def familias(ps):
    fichas = {f.stem: f for f in (VAULT / "familias").glob("*.md") if cabecera(leer(f)).get("tipo") == "familia"}
    for p in ps:
        if not p["familia"]:
            avisos.append(f"{p['cod']}: la ficha no dice de qué familia es")
        elif p["familia"] not in fichas:
            avisos.append(f"{p['cod']}: su familia, «{p['familia']}», no tiene ficha")
    for nombre, f in fichas.items():
        texto = leer(f)
        suyos = [p for p in ps if p["familia"] == nombre]
        for p in suyos:
            fila = re.search(rf"(?m)^(\|.*\| \[\[{re.escape(p['carpeta'])}\]\] \|) [^|]* (\|.*)$", texto)
            if fila:
                texto = texto.replace(fila[0], f"{fila[1]} {p['fase']} {fila[2]}")
            else:
                avisos.append(f"{p['cod']}: no está en la tabla de su familia, «{nombre}»")
        for c in re.findall(r"(?m)^\|.*\| \[\[(P-\d{3})[^\]]*\]\] \|", texto):
            if c not in [p["cod"] for p in suyos]:
                avisos.append(f"{c}: está en la tabla de «{nombre}», y su ficha dice otra familia")
        texto = re.sub(r"(?m)^proyectos:.*$", f"proyectos: {len(suyos)}", texto, count=1)
        if not suyos:
            avisos.append(f"{nombre}: es una familia sin ningún proyecto")
        if texto != leer(f):
            f.write_text(texto, encoding="utf-8", newline="\n")


def departamentos():
    """Los de siempre, en su orden, y después los que se hayan dado de alta."""
    llano = lambda s: "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c)).replace(" ", "-")
    con_ficha = sorted(f.stem for f in (VAULT / "departamentos").glob("*.md"))
    for d in con_ficha:
        if not (VAULT / ".claude/agents" / f"{llano(d)}.md").exists():
            avisos.append(f"{d}: es un departamento y no tiene agente")
    DEPARTAMENTOS[-1:-1] = [d for d in con_ficha if d not in DEPARTAMENTOS]


def sistema():
    sale = {"skills": [], "agentes": []}
    for f in sorted((VAULT / ".claude/skills").glob("*/SKILL.md")):
        if (f.parent / "LICENSE.txt").exists():  # las que vienen de fuera
            continue
        c = cabecera(leer(f))
        ficha = leer(VAULT / "sistema/skills" / f"Skill {c['name']}.md")
        pide = re.search(r"## Cómo se pide.*?```\n(.*?)\n```", ficha, re.S)
        sale["skills"].append({"nombre": c["name"], "que": re.split(r" Úsala ", c["description"])[0], "pide": pide[1] if pide else "", "ficha": f"sistema/skills/Skill {c['name']}" if ficha else ""})
    for f in sorted((VAULT / ".claude/agents").glob("*.md")):
        t = leer(f)
        c = cabecera(t)
        ficha = leer(VAULT / "sistema/agentes" / f"Agente {c['name']}.md")
        pide = re.search(r"## Cómo se le pide.*?```\n(.*?)\n```", ficha, re.S)
        usa = re.search(r"(?m)^skills:\n((?:  - .+\n)+)", t)
        sale["agentes"].append({"nombre": c["name"], "que": re.split(r" Úsalo ", c["description"])[0], "pide": pide[1] if pide else "",
                                "skills": re.findall(r"- (.+)", usa[1]) if usa else [], "ficha": f"sistema/agentes/Agente {c['name']}" if ficha else ""})
    return sale


def cuentas(ps, hoy):
    semana = (dt.date.fromisoformat(hoy) + dt.timedelta(days=7)).isoformat()
    plan = [(p, e) for p in ps for e in p["plan"] if e["estado"] != "Entregado"]
    return {"Proyectos": len(ps),
            "Entregas con la fecha pasada": sum(bool(e["fecha"]) and e["fecha"] < hoy for _, e in plan),
            "Entregas que vencen en siete días": sum(hoy <= e["fecha"] <= semana for _, e in plan),
            "Tareas sin hacer": sum(t["estado"] != "Hecha" for p in ps for t in p["tareas"]),
            "Propuestas por decidir": sum(x["estado"] in ("propuesta", "revisada") for p in ps for x in p["propuestas"]),
            "Órdenes sin terminar": sum(o["estado"] != "Terminada" for p in ps for o in p["ordenes"]),
            "Proyectos en una fase que no cuadra": sum(bool(p["no_cuadra"]) for p in ps)}


def como_va(e, hoy):
    if e["estado"] == "Entregado":
        return "Entregada"
    if not e["fecha"]:
        return "Sin fecha"
    if e["fecha"] < hoy:
        dias = (dt.date.fromisoformat(hoy) - dt.date.fromisoformat(e["fecha"])).days
        return f"**Tarde, {dias} {'día' if dias == 1 else 'días'}**"
    return "Pendiente"


def lo_siguiente(p, hoy):
    """Lo primero que hay que hacer, de lo más urgente a lo menos."""
    # Primero lo que va tarde. Si no hay nada tarde, la primera entrega que quede en el plan.
    pend = [e for e in p["plan"] if e["estado"] != "Entregado"]
    pend.sort(key=lambda e: e["fecha"] if e["fecha"] and e["fecha"] < hoy else "9999")
    sale = [] if p["plan"] else ["Dirección: poner las entregas en el plan, que está vacío."]
    if pend:
        e = pend[0]
        tarde = e["fecha"] and e["fecha"] < hoy
        sale.append(f"{e['quien']}: {'entregar ya' if tarde else 'entregar'} «{e['que']}»" + (f", {'que era para el' if tarde else 'para el'} {dia(e['fecha'])}." if e["fecha"] else ", que está sin fecha."))
    if p["bloquean"]:
        sale.append(f"Cerrar {'el hallazgo que bloquea' if p['bloquean'] == 1 else 'los ' + str(p['bloquean']) + ' hallazgos que bloquean'}.")
    decidir = [x for x in p["propuestas"] if x["estado"] in ("propuesta", "revisada")]
    if decidir:
        sale.append(f"Dirección: decidir {'la propuesta' if len(decidir) == 1 else 'las ' + str(len(decidir)) + ' propuestas'} de cambio.")
    for x in p["propuestas"]:
        if x["estado"] == "aprobada":
            sale.append(f"Aplicar a los documentos un cambio ya aprobado: {x['nombre'][6:]}.")
    if p["fase"] in ("Validación", "Producción") and p["ensayos"]["no"]:
        sale.append(f"Calidad: resolver {'el ensayo que no cumple' if p['ensayos']['no'] == 1 else 'los ' + str(p['ensayos']['no']) + ' ensayos que no cumplen'}.")
    if p["sin_existencias"]:
        k = len(p["sin_existencias"])
        sale.append(f"Compras: pedir {'la pieza crítica que está' if k == 1 else 'las ' + str(k) + ' piezas críticas que están'} a cero.")
    return sale


def estado(p, hoy):
    cod, en = p["cod"], p["ensayos"]
    hechas = [e for e in p["plan"] if e["estado"] == "Entregado"]
    faltan = sorted((e for e in p["plan"] if e["estado"] != "Entregado"), key=lambda e: e["fecha"] or "9999")
    vivas = [t for t in p["tareas"] if t["estado"] != "Hecha"]
    aplicadas = [x for x in p["propuestas"] if x["estado"] == "aplicada"]
    decidir = [x for x in p["propuestas"] if x["estado"] in ("propuesta", "revisada")]
    terminadas = [o for o in p["ordenes"] if o["estado"] == "Terminada"]
    sinhacer = [o for o in p["ordenes"] if o["estado"] != "Terminada"]
    graves = [r for r in p["riesgos"] if r["imp"] == "Alto" and r["prob"] != "Baja"]
    tarde = sum(bool(e["fecha"]) and e["fecha"] < hoy for e in faltan)
    if p["plan"]:
        frase = f"Está en **{p['fase']}** y lleva {len(hechas)} de {len(p['plan'])} entregas."
        frase += f" {'Una va tarde' if tarde == 1 else str(tarde) + ' van tarde'}." if tarde else " Ninguna va tarde."
    else:
        frase = f"Está en **{p['fase']}**. El plan no tiene entregas todavía."
    if p["no_cuadra"]:
        frase += f" A los documentos les falta algo para estar en {p['fase']}."
    s = f"""---
tipo: estado
proyecto: {cod}
fecha: {hoy}
fase: {p['fase']}
entregas_hechas: {len(hechas)}
entregas_totales: {len(p['plan'])}
tareas_sin_hacer: {len(vivas)}
---

# {cod} Estado

Proyecto: [[{p['carpeta']}]] · A {dia(hoy)}

{frase}

## Cómo va

| | Hecho | Falta |
|---|---|---|
| Entregas | {len(hechas)} | {len(faltan)}{f', {tarde} tarde' if tarde else ''} |
| Ensayos | {en['si']} que cumplen | {en['pendientes']} por hacer y {en['no']} que no cumplen |
| Tareas | {len(p['tareas']) - len(vivas)} | {len(vivas)} |
| Piezas críticas | {p['criticas'] - len(p['sin_existencias'])} en el almacén | {len(p['sin_existencias'])} a cero |
| Cambios | {len(aplicadas)} {'aplicado' if len(aplicadas) == 1 else 'aplicados'} | {len(decidir)} por decidir |
| Documentos | {len(p['documentos'])} de {len(DOCUMENTOS)} | {', '.join(n for n in DOCUMENTOS if n not in p['documentos']) or 'Ninguno'} |

## Lo siguiente

""" + "".join(f"{i}. {x}\n" for i, x in enumerate(lo_siguiente(p, hoy), 1)) + "\n## Lo que está hecho\n\n"
    hecho = [f"{e['que']}, para el {dia(e['fecha'])}. {e['quien']}." for e in hechas] + [f"Cambio aplicado: [[{x['nombre']}]]. Lo decidió {x['decide']}." for x in aplicadas]
    hecho += [f"[[{v['doc']}]], versión {v['version']}, del {v['fecha']}: {v['que']}." for v in p["versiones"]]
    hecho += [f"Orden {o['orden']}, {o['que'][0].lower() + o['que'][1:]}: terminada el {dia(o['acaba'])}." for o in terminadas]
    hecho += [f"Tarea {t['n']}: {t['que']}. {t['quien']}." for t in p["tareas"] if t["estado"] == "Hecha"]
    s += "".join(f"- {x}\n" for x in hecho) or "Todavía nada entregado.\n"
    s += "\n## Lo que falta\n\n| Entrega | Fecha | Responsable | Cómo va |\n|---|---|---|---|\n" + "".join(f"| {e['que']} | {dia(e['fecha'])} | {e['quien']} | {como_va(e, hoy)} |\n" for e in faltan)
    if sinhacer:
        s += "\n" + "".join(f"- Orden {o['orden']}, {o['que'][0].lower() + o['que'][1:]}: {o['estado'].lower()}.\n" for o in sinhacer)
    s += f"\nLas tareas, una a una, en [[{cod} Tareas]]."
    if p["no_cuadra"]:
        s += f" Para estar en {p['fase']}, como dice su ficha, le falta:\n\n" + "".join(f"- {x}.\n" for x in p["no_cuadra"]) + "\n"
    if p["siguiente"]:
        s += ("" if s.endswith("\n") else " ") + f"Para pasar a {p['siguiente']} " + ("no le falta nada." if not p["para_pasar"] else "le falta:\n\n" + "".join(f"- {x}.\n" for x in p["para_pasar"]))
    s = s.rstrip() + "\n"
    if decidir:
        s += "\n## Lo que hay que decidir\n\n" + "".join(f"- [[{x['nombre']}]], de {x['propone']}, del {dia(x['fecha'])}{', ya revisada' if x['estado'] == 'revisada' else ''}.\n" for x in decidir)
    if graves:
        s += "\n## Lo que puede salir mal\n\n" + "".join(f"- {r['que']}. Lo vigila {r['quien']}.\n" for r in graves)
    if p["reuniones"]:
        s += "\n## La última reunión\n\n" + f"[[{p['reuniones'][-1]['nombre']}]]: {p['reuniones'][-1]['tema'][0].lower() + p['reuniones'][-1]['tema'][1:]}.\n"
    s += "\n---\n\nEsta página la hace la skill [[Skill panel|panel]] con los documentos del proyecto. No se cambia a mano.\n"
    (VAULT / "proyectos" / p["carpeta"] / f"{cod} Estado.md").write_text(s, encoding="utf-8", newline="\n")


def gestion(ps, n, hoy):
    enlace = lambda p: f"[[{p['carpeta']}]]"
    vivas = [t for p in ps for t in p["tareas"] if t["estado"] != "Hecha"]
    por = collections.Counter((t["quien"], "En curso" if t["estado"] == "En curso" else "Espera" if t["estado"].startswith("Espera") else "Pendiente") for t in vivas)
    plan = [(p, e) for p in ps for e in p["plan"] if e["estado"] != "Entregado"]
    pasadas = collections.Counter(e["quien"] for _, e in plan if e["fecha"] and e["fecha"] < hoy)
    deps = [d for d in DEPARTAMENTOS if any(por[d, e] for e in ("En curso", "Pendiente", "Espera")) or pasadas[d]]
    nofase = [p for p in ps if p["no_cuadra"]]
    s = f"""---
tipo: gestion
fecha: {hoy}
---

# Gestión

Todos los proyectos juntos, a {dia(hoy)}. Para verlo con gráficos y filtros, abre `Panel.html` con doble clic desde el explorador.

| | |
|---|---|
""" + "".join(f"| {k} | {v} |\n" for k, v in n.items()) + """
## Dónde está cada cosa

| Qué buscas | Dónde está | Quién lo pone al día |
|---|---|---|
| Los proyectos | Su ficha, en `proyectos/` | [[Skill nuevo-proyecto]] |
| Lo hecho y lo que falta de un proyecto | `<código> Estado` | [[Skill panel]] |
| Las fases | La propiedad `fase` de la ficha | [[Skill pasar-de-fase]] |
| El plan y las entregas | `<código> Plan` | Quien lleva el proyecto |
| Las tareas | `<código> Tareas`, y juntas en [[Tareas de todos]] | [[Skill tareas]] |
| Los cambios | La carpeta `cambios` de cada proyecto | [[Skill proponer-cambio]] |
| Las reuniones | La carpeta `reuniones` de cada proyecto | [[Skill acta-reunion]] |
| La fabricación | `<código> Fabricación` | [[Skill preparar-fabricacion]] |
| Los riesgos | `<código> Riesgos` | [[Skill riesgos]] |
| Todo junto | Esta página y `Panel.html` | [[Skill panel]] |

## Las fases

```mermaid
flowchart LR
""" + "".join(f"    F{i}[{f}<br/>{sum(p['fase'] == f for p in ps)}]\n" for i, f in enumerate(FASES)) + "    " + " --> ".join(f"F{i}" for i in range(len(FASES))) + f"""
```

Qué hace falta para entrar en cada una, en [[Pasar de fase]].

![[Proyectos.base#Por fase]]

### Fases que no cuadran

En {len(nofase)} de {len(ps)} proyectos, la ficha dice una fase y a los documentos les falta algo para estar en ella. O se adelantó la fase, o nadie ha marcado las entregas.

| Proyecto | Su ficha dice | Lo que falta |
|---|---|---|
""" + "".join(f"| {enlace(p)} | {p['fase']} | {'. '.join(p['no_cuadra'])} |\n" for p in sorted(nofase, key=lambda p: -FASES.index(p["fase"]))) + """
## Las tareas y las entregas, por departamento

| Departamento | En curso | Pendientes | Esperan a otra | Entregas con la fecha pasada |
|---|---|---|---|---|
""" + "".join(f"| [[{d}]] | {por[d, 'En curso']} | {por[d, 'Pendiente']} | {por[d, 'Espera']} | {pasadas[d]} |\n" if (VAULT / "departamentos" / f"{d}.md").exists() else f"| {d} | {por[d, 'En curso']} | {por[d, 'Pendiente']} | {por[d, 'Espera']} | {pasadas[d]} |\n" for d in deps) + """
Una a una, en [[Tareas de todos]].

## Los cambios por decidir

![[Propuestas.base]]

## La fabricación

![[Fabricación.base]]

Cómo se trabaja una orden, en [[Fabricar]].

## Las reuniones

![[Reuniones.base]]

## Para ponerlo al día

```
Pon al día el panel.
```

Lo hace la skill [[Skill panel|panel]], leyendo los documentos. Esta página no se cambia a mano.
"""
    (VAULT / "Gestión.md").write_text(s, encoding="utf-8", newline="\n")
    orden = lambda t: (0 if t["estado"] == "En curso" else 2 if t["estado"].startswith("Espera") else 1)
    s = f"---\ntipo: gestion\nfecha: {hoy}\n---\n\n# Tareas de todos\n\n{len(vivas)} tareas sin hacer de {len(ps)} proyectos, a {dia(hoy)}. Primero, las que están en curso. Se apuntan y se cierran en el documento de cada proyecto, y esta lista la rehace la skill [[Skill panel|panel]].\n"
    for d in sorted({t["quien"] for t in vivas}, key=lambda d: DEPARTAMENTOS.index(d) if d in DEPARTAMENTOS else 99):
        filas = sorted(((p, t) for p in ps for t in p["tareas"] if t["quien"] == d and t["estado"] != "Hecha"), key=lambda x: orden(x[1]))
        s += f"\n## {d}\n\n{len(filas)} {'tarea' if len(filas) == 1 else 'tareas'}.\n\n| Proyecto | N.º | Qué hay que hacer | De dónde sale | Estado |\n|---|---|---|---|---|\n"
        s += "".join(f"| [[{p['cod']} Tareas\\|{p['cod']} {p['nombre']}]] | {t['n']} | {t['que']} | {t['sale']} | {t['estado']} |\n" for p, t in filas)
    (VAULT / "Tareas de todos.md").write_text(s, encoding="utf-8", newline="\n")


def main():
    hoy = sys.argv[sys.argv.index("--fecha") + 1] if "--fecha" in sys.argv else dt.date.today().isoformat()
    ps = [p for p in map(proyecto, sorted(x for x in (VAULT / "proyectos").iterdir() if x.is_dir())) if p]
    departamentos()
    tocados = proveedores(ps)
    familias(ps)
    for p in ps:
        del p["_piezas"]
    n = cuentas(ps, hoy)
    salida = VAULT / "Panel.html"
    antes = re.search(r'<script id="datos" type="application/json">(.*?)</script>', leer(salida), re.S)
    antes = json.loads(antes[1]) if antes else None
    for p in ps:
        p["sigue"] = lo_siguiente(p, hoy)
    datos = {"hoy": hoy, "hecho": dt.datetime.now().strftime("%d-%m-%Y %H:%M"), "vault": VAULT.name, "fases": FASES, "departamentos": DEPARTAMENTOS,
             "cuentas": n, "proyectos": ps, **sistema()}
    texto = json.dumps(datos, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    pagina = leer(AQUI / "plantilla.html").replace("/*ESTILO*/", leer(AQUI / "panel.css")).replace("/*PROGRAMA*/", leer(AQUI / "panel.js"))
    salida.write_text(pagina.replace("/*DATOS*/", texto), encoding="utf-8", newline="\n")
    gestion(ps, n, hoy)
    for p in ps:
        estado(p, hoy)
    print(f"Panel.html, Gestión.md, Tareas de todos.md y {len(ps)} documentos de Estado, a {dia(hoy)}")
    for k, v in n.items():
        cambio = f"  (antes, {antes['cuentas'][k]})" if antes and antes["cuentas"].get(k, v) != v else ""
        print(f"  {k}: {v}{cambio}")
    if antes and antes["cuentas"] == n:
        print("  Las cuentas son las mismas que la última vez.")
    if tocados:
        print(f"  Fichas de proveedor puestas al día: {len(tocados)}" + (f" ({', '.join(tocados)})" if len(tocados) < 6 else ""))
    print("Avisos: " + ("ninguno" if not avisos else ""))
    for a in avisos:
        print("  - " + a)


main()
