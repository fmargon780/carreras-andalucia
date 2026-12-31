#!/usr/bin/env bash
# Pasa novedades.json por el validador de la aplicación. Solo lee.
# Uso: programas/validar.sh <carpeta de club-tolox-corre>     Sale con error si alguna ficha se queda fuera.
set -euo pipefail
aqui="$(cd "$(dirname "$0")/.." && pwd)"; club="$(cd "$1" && pwd)"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
# Copia del servidor sin la conexión a la base de datos: así no hay que instalar nada ni se toca nada real.
cp -r "$club/server" "$tmp/server"; echo '{"type":"module"}' > "$tmp/package.json"
echo 'export const estaEnDemo = () => false;' > "$tmp/server/demo/modo.ts"
cat > "$tmp/validar.mts" <<TS
import { readFileSync } from 'node:fs';
import { validarNovedades } from './server/carreras/busquedaFichero.ts';
const texto = readFileSync('$aqui/novedades.json', 'utf8');
const hoy = new Intl.DateTimeFormat('sv-SE', { timeZone: 'Europe/Madrid' }).format(new Date());
const n = validarNovedades(texto, hoy);
const pasan = new Set(n.carreras.map((c: { id: string }) => c.id));
const fuera = JSON.parse(texto).carreras.filter((c: { id: string; dia: string; hasta?: string }) => (c.hasta || c.dia) >= hoy && !pasan.has(c.id)).map((c: { id: string }) => c.id);
console.log(\`Hecha \${n.hecha}: \${n.carreras.length} carreras y \${n.dudas.length} dudas pasan; \${n.fuera} fuera.\`, fuera.join(', '));
process.exit(n.fuera ? 1 : 0);
TS
cd "$tmp" && npx -y tsx validar.mts
