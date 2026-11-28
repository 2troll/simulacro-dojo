"""Español de España para francófonos (curso de Iheb): 12 mundos A1→B1 + lecturas.
Junta datos/es_data_a.py (mundos 1-6) y datos/es_data_b.py (mundos 7-12 y lecturas) y los
escribe en www/kana.json como conjuntos es1…es12, «esinfo» (títulos) y lecturas["es"].

Uso: python3 datos/es_gen.py   (después de kana_gen/vocab_gen/pt_gen/ru_gen/lecturas_gen)
"""
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "datos"))

from es_data_a import ES_A, validar_a  # noqa: E402
from es_data_b import ES_B, LECT_ES, validar_b  # noqa: E402


def main():
    a, b = validar_a(), validar_b()
    choques = a & b
    if choques:
        sys.exit(f"Palabras repetidas entre las dos partes: {sorted(choques)}")
    ruta = os.path.join(RAIZ, "www", "kana.json")
    datos = json.load(open(ruta, encoding="utf-8"))
    mundos = {**ES_A, **ES_B}
    info = {}
    for k, (tit, w, desc, grupos) in mundos.items():
        datos[k] = [{"c": c, "m": m, "f": f, "fe": fe, "t": t, "g": g}
                    for g, lista in grupos.items() for (c, m, f, fe, t) in lista]
        info[k] = [tit, w, desc]
    datos["esinfo"] = info
    datos.setdefault("lecturas", {})["es"] = [
        {"id": i, "t": tit, "n": niv, "f": [{"o": o, "e": e} for o, e in frases],
         "q": [{"p": p, "o": ops, "ok": ok} for p, ops, ok in preg]}
        for (i, tit, niv, frases, preg) in LECT_ES]
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, separators=(",", ":"))
    print("español:", {k: len(datos[k]) for k in mundos}, "· lecturas:", len(LECT_ES))


if __name__ == "__main__":
    main()
