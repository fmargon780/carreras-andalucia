#!/usr/bin/env python3
"""Lee DorsalChip entero: plazo con hora, tope, inscritos y si está llena. Escribe dorsalchip.json en la carpeta que se le diga.
Uso: python3 programas/dorsalchip.py /tmp/ronda
Probado el 30-dic-2026. Solo lee; no decide nada."""
import html, json, re, subprocess, sys, time, urllib.parse, pathlib, datetime

LISTA = 'https://publicapi.dorsalchip.es/api/ProximosEventos'
NO_SON = re.compile(r'Renovaci|Federados|Entradas', re.I)  # altas de socios y entradas, no carreras


def bajar(u):
    r = subprocess.run(['curl', '-fsS', '-m', '30', urllib.parse.quote(u, safe=':/%?=&')], capture_output=True)
    return r.stdout.decode('utf8', 'ignore') if r.returncode == 0 else None


def numero(x):
    return int(x[1].replace('.', '')) if x else None


def main(carpeta):
    crudo = bajar(LISTA)
    if not crudo:
        sys.exit('DorsalChip no contesta: apuntar sus carreras en sinMirar.')
    hoy = datetime.date.today().isoformat()
    salida = []
    lista = json.loads(crudo)
    for e in (lista if isinstance(lista, list) else next(iter(lista.values()))):
        if e['fecha'][:10] < hoy or NO_SON.search(e['nombre']):
            continue
        pagina = bajar(e['URL_CARRERA'])
        t = re.sub(r'<(script|style).*?</\1>', '', pagina or '', flags=re.S)
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
        tope, hay = numero(re.search(r'LIMITADA A ([\d.]+)', t)), numero(re.search(r'hay ([\d.]+) participantes? inscrit', t))
        salida.append({
            'dia': e['fecha'][:10], 'nombre': e['nombre'].strip(), 'lugar': e['POBLACION_Y_PROVINCIA'], 'web': e['URL_CARRERA'],
            'desde': (e['inscripcionDesde'] or '')[:16] or None, 'hasta': (e['inscripcionHasta'] or '')[:16] or None,
            'dice': e['estadoInscripcion'], 'plazas': tope, 'inscritos': hay,
            'llena': 'CUBIERTO EL CUPO' in t.upper() or bool(tope and hay and hay >= tope),
            'cartel': e.get('opcion_url_cartel'), 'leida': pagina is not None, 'texto': t[:1500],
        })
        time.sleep(0.3)
    destino = pathlib.Path(carpeta); destino.mkdir(parents=True, exist_ok=True)
    (destino / 'dorsalchip.json').write_text(json.dumps(salida, ensure_ascii=False, indent=1))
    for s in salida:
        print(s['dia'], '|', s['nombre'], '|', s['desde'], s['hasta'], '|', s['inscritos'], 'de', s['plazas'], '| LLENA' if s['llena'] else '')


main(sys.argv[1] if len(sys.argv) > 1 else '/tmp/ronda')
