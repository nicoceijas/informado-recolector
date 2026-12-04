"""Sombra del recolector: ¿captura lo mismo que el recolector de Informado?

Las dos recolecciones arrancan en el mismo minuto (el aviso sale al empezar «Recolectar» de Informado).
Se compara nota por nota (por día y por id) todo lo guardado, salvo la hora en que se vio cada nota
(`visto_primero`, `visto_ultimo`), que cambia por segundos. Puede haber diferencias chicas por esos
segundos de diferencia: una nota publicada justo en el medio, o una posición en la portada que cambió.

Estados:
  - idéntico: no hay ninguna diferencia;
  - diferencias menores: difiere menos del 1 % de las notas (lo esperable por la hora);
  - distinto: más que eso (el workflow falla a la vista);
  - esperando: la última recolección de Informado no es de la misma vuelta (sale con código 3).

Uso: python comparar_sombra.py RUTA_A_INFORMADO [--salida verificacion/recolector.json]
"""
import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

AQUI = Path(__file__).resolve().parent
IGNORAR = {"visto_primero", "visto_ultimo"}
MISMA_VUELTA_SEG = 15 * 60
UMBRAL_MENOR = 0.01


def notas(carpeta):
    out = {}
    for f in sorted(Path(carpeta).glob("*.json")):
        for nid, n in json.loads(f.read_text(encoding="utf-8")).items():
            out[(f.stem, nid)] = n
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("informado")
    ap.add_argument("--salida", default="verificacion/recolector.json")
    a = ap.parse_args()
    inf = Path(a.informado)
    rec_i = json.loads((inf / "datos/ultima_recoleccion.json").read_text(encoding="utf-8"))
    rec_s = json.loads((AQUI / "datos/ultima_recoleccion.json").read_text(encoding="utf-8"))
    dif = abs((datetime.fromisoformat(rec_i["inicio"]) - datetime.fromisoformat(rec_s["inicio"])).total_seconds())
    resultado = {"verificado": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                 "informado_inicio": rec_i["inicio"], "sombra_inicio": rec_s["inicio"],
                 "diferencia_segundos": round(dif)}
    if dif > MISMA_VUELTA_SEG:
        print(f"Esperando: la última recolección de Informado empezó {round(dif)} s antes o después que esta.")
        sys.exit(3)

    ni, ns = notas(inf / "datos/notas"), notas(AQUI / "datos/notas")
    comunes = ni.keys() & ns.keys()
    solo_i, solo_s = sorted(ni.keys() - ns.keys()), sorted(ns.keys() - ni.keys())
    campos, con_diferencias, ejemplos = {}, 0, []
    for k in sorted(comunes):
        a_, b_ = ni[k], ns[k]
        distintos = sorted(c for c in (a_.keys() | b_.keys()) - IGNORAR if a_.get(c) != b_.get(c))
        if distintos:
            con_diferencias += 1
            for c in distintos:
                campos[c] = campos.get(c, 0) + 1
            if len(ejemplos) < 15:
                ejemplos.append({"dia": k[0], "id": k[1], "diario": a_.get("diario"), "titulo": a_.get("titulo", "")[:100],
                                 "campos": {c: {"informado": a_.get(c), "sombra": b_.get(c)} for c in distintos[:4]}})
    por_diario = {}
    for conjunto, clave in ((ni, "informado"), (ns, "sombra")):
        for n in conjunto.values():
            por_diario.setdefault(n.get("diario", "?"), {"informado": 0, "sombra": 0})[clave] += 1
    for lista, clave in ((solo_i, "solo_informado"), (solo_s, "solo_sombra")):
        for k in lista:
            d = (ni.get(k) or ns.get(k)).get("diario", "?")
            por_diario[d][clave] = por_diario[d].get(clave, 0) + 1
    errores = {"informado": rec_i.get("totales", {}).get("errores"), "sombra": rec_s.get("totales", {}).get("errores")}
    total = max(len(ni), 1)
    afectadas = len(solo_i) + len(solo_s) + con_diferencias
    estado = "idéntico" if afectadas == 0 else ("diferencias menores" if afectadas / total < UMBRAL_MENOR else "distinto")
    resultado.update(estado=estado,
                     notas={"informado": len(ni), "sombra": len(ns), "comunes": len(comunes), "solo_informado": len(solo_i),
                            "solo_sombra": len(solo_s), "comunes_con_diferencias": con_diferencias,
                            "afectadas_pct": round(100 * afectadas / total, 2)},
                     campos_distintos=dict(sorted(campos.items(), key=lambda kv: -kv[1])),
                     errores_de_fuentes=errores, por_diario=dict(sorted(por_diario.items())),
                     ejemplos_solo_informado=[{"dia": d, "id": i, "titulo": ni[(d, i)].get("titulo", "")[:100]} for d, i in solo_i[:10]],
                     ejemplos_solo_sombra=[{"dia": d, "id": i, "titulo": ns[(d, i)].get("titulo", "")[:100]} for d, i in solo_s[:10]],
                     ejemplos=ejemplos)
    Path(a.salida).parent.mkdir(parents=True, exist_ok=True)
    Path(a.salida).write_text(json.dumps(resultado, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: resultado[k] for k in ("estado", "diferencia_segundos", "notas", "campos_distintos")}, ensure_ascii=False))
    if estado == "distinto":
        print("::error::La sombra del recolector difiere en más del 1 % de las notas (ver verificacion/recolector.json).")
        sys.exit(1)


if __name__ == "__main__":
    main()
