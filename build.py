"""Valida los bancos generados (datos/*.json) y los empaqueta en www/bank-<examen>.json.

Falla en alto: cualquier set roto se descarta con un aviso, y si una tarea
queda vacía el script sale con error para no publicar un examen cojo.
"""
import glob
import json
import os
import re
import sys
from collections import Counter

RAIZ = os.path.dirname(os.path.abspath(__file__))
SECS = {"reading", "listening", "vocab", "grammar", "writing", "speaking",
        "secure", "resilient", "performance", "cost",
        "azcloud", "azarch", "azgov", "theory", "team", "events", "artifacts",
        # Olimpiadas de Rusia 2027: matemáticas en inglés y números del ruso A1
        "algebra", "funcs", "logs", "seqs", "trig", "geom", "prob", "words", "numbers"}
EXAMENES = ("aws", "toefl", "ielts", "n5", "det", "az900", "psm", "mat", "ingb2", "rusa1", "esa2")


def cargar(ruta):
    texto = open(ruta, encoding="utf-8").read().strip()
    # Gemini a veces envuelve en ```json … ```
    texto = re.sub(r"^```(?:json)?\s*|\s*```$", "", texto)
    return json.loads(texto, strict=False)


def problema_q(q):
    t = q.get("t")
    if not q.get("q") and t != "order":
        return "sin enunciado"
    if t == "mcq":
        o = q.get("o")
        if not isinstance(o, list) or not 2 <= len(o) <= 4:
            return "opciones"
        if not isinstance(q.get("a"), int) or not 0 <= q["a"] < len(o):
            return "índice de respuesta"
        if len(set(map(str, o))) != len(o):
            return "opciones repetidas"
    elif t == "multi":
        o, a = q.get("o"), q.get("a")
        if not isinstance(o, list) or not isinstance(a, list) or len(a) < 2:
            return "respuesta múltiple"
        if any(not isinstance(i, int) or not 0 <= i < len(o) for i in a):
            return "índices de respuesta múltiple"
    elif t == "fill":
        a = q.get("a")
        if isinstance(a, str):
            q["a"] = [a]
        if not q.get("a") or "___" not in q["q"]:
            return "hueco"
    elif t == "order":
        w, a = q.get("w"), q.get("a")
        if not isinstance(w, list) or not isinstance(a, str):
            return "orden"
        if sorted(w) != sorted(a.split(" ")):
            return "las piezas no forman la respuesta"
    else:
        return f"tipo {t}"
    return None


def main():
    os.makedirs(os.path.join(RAIZ, "www"), exist_ok=True)
    error = False
    # python3 build.py det → valida solo ese examen
    for examen in (sys.argv[1:] or EXAMENES):
        rutas = sorted(glob.glob(os.path.join(RAIZ, "datos", f"{examen}_*.json")))
        sets, descartes = [], 0
        for ruta in rutas:
            for s in cargar(ruta):
                if s.get("sec") not in SECS or not s.get("task"):
                    descartes += 1
                    continue
                s["lvl"] = s.get("lvl") if s.get("lvl") in (1, 2, 3) else 2
                qs = s.get("qs") or []
                buenos = []
                for q in qs:
                    p = problema_q(q)
                    if p:
                        print(f"  [{examen}] descarto pregunta ({p}): {str(q.get('q'))[:60]}")
                        descartes += 1
                    else:
                        buenos.append(q)
                abierto = s["sec"] in ("writing", "speaking") and s.get("model")
                if not buenos and not abierto:
                    descartes += 1
                    continue
                s["qs"] = buenos
                s["id"] = len(sets)
                sets.append(s)
        tareas = Counter(s["task"] for s in sets)
        nq = sum(max(1, len(s["qs"])) for s in sets)
        print(f"{examen}: {len(sets)} sets, {nq} preguntas, {descartes} descartes, archivos {len(rutas)}")
        for t, n in sorted(tareas.items()):
            print(f"    {n:4d}  {t}")
        if not sets:
            print(f"ERROR: {examen} sin preguntas", file=sys.stderr)
            error = True
            continue
        with open(os.path.join(RAIZ, "www", f"bank-{examen}.json"), "w", encoding="utf-8") as f:
            json.dump(sets, f, ensure_ascii=False, separators=(",", ":"))
    if not sys.argv[1:] and not temario():
        error = True
    sys.exit(1 if error else 0)


def temario():
    """Copia datos/temario.json a www/ tras comprobar su forma (técnicas de cada tema, para la pestaña Temario)."""
    ruta = os.path.join(RAIZ, "datos", "temario.json")
    if not os.path.exists(ruta):
        print("temario: no hay datos/temario.json (la pestaña dirá «en preparación»)")
        return True
    datos = cargar(ruta)
    malos = 0
    for examen, temas in datos.items():
        for t in temas:
            if not t.get("titulo") or not isinstance(t.get("tecnicas"), list) or not t["tecnicas"]:
                print(f"  [temario/{examen}] tema sin título o sin técnicas: {t.get('id')}")
                malos += 1
        print(f"temario {examen}: {len(temas)} temas, {sum(len(t.get('tecnicas') or []) for t in temas)} técnicas")
    if malos:
        print("ERROR: temario con temas rotos", file=sys.stderr)
        return False
    with open(os.path.join(RAIZ, "www", "temario.json"), "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, separators=(",", ":"))
    return True


if __name__ == "__main__":
    main()
