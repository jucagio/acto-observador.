"""Pasa la edición del día (data.json del widget) a la versión pública, sin las notas de venta.
Uso: python3 publicar.py <ruta de data.json>"""
import json, os, sys

TEXTOS = ["at", "trm", "metodo", "industriaHoy", "economiaHoy", "negociosHoy"]
LISTAS = ["industria", "economia", "negocios", "decIndustria", "decEconomia"]
CAMPOS = ["titulo", "estado", "nota", "beneficia", "perjudica", "igual", "fuente", "url"]  # "accion" nunca sale

d = json.load(open(sys.argv[1], encoding="utf-8"))
if not isinstance(d.get("at"), str) or not all(isinstance(d.get(k), list) for k in LISTAS):
    sys.exit("El archivo no tiene la forma esperada: no se publica nada.")
s = {k: d[k] for k in TEXTOS if isinstance(d.get(k), str)}
s["trmSerie"] = [{"dia": str(x.get("dia", "")), "valor": x.get("valor")} for x in d.get("trmSerie", []) if isinstance(x, dict)]
for k in LISTAS:
    s[k] = [{c: r[c] for c in CAMPOS if isinstance(r.get(c), str)} for r in d[k] if isinstance(r, dict)]
out = json.dumps(s, ensure_ascii=False, indent=1)
if '"accion"' in out:
    sys.exit("Quedó una nota de venta: no se publica nada.")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json"), "w", encoding="utf-8").write(out + "\n")
print("Lista la edición de", s["at"])
