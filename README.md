# informado-recolector

Recolector de [Informado](https://github.com/nicoceijas/informado): captura las notas de 9 diarios nacionales (RSS, sitemaps y portadas). De cada nota guarda solo título, bajada breve, fecha, sección y enlace; nunca el cuerpo, y nada que saltee muros de pago.

## Estado: en sombra (desde el 4/12)

Todavía manda el recolector de Informado. Este corre en paralelo para comprobar que captura lo mismo:

- Lo lanza «Recolectar» de Informado al empezar cada recolección (clave `INFORMADO_AVISOS`), así las dos capturas arrancan en el mismo minuto. Durante la sombra, los diarios reciben los pedidos dos veces.
- Usa la configuración de Informado (`config/` de allá), para comparar igual contra igual. `config/` de este repositorio es una copia que pasa a valer en el cambio.
- Guarda sus notas en `datos/notas/` (arrancó con una copia de las de Informado del 4/12) y compara nota por nota con lo que guardó Informado: `verificacion/recolector.json` (`comparar_sombra.py`). Estados: idéntico, diferencias menores (menos del 1 % de las notas, esperable por los segundos de diferencia entre las dos capturas) o distinto.
- Todavía lleva adentro el clasificador y las exclusiones, igual que el de Informado. Se sacan en un paso aparte (opción A: pasan al clasificador de `informado-procesamiento`).

## Después del cambio

Este repositorio va a tener su propio reloj de 2 horas (entorno `reloj`, ya configurado), va a avisar a `informado-procesamiento` y va a quedarse solo con la captura: `config/fuentes.yaml` con los diarios, feeds, portadas y pausas, y el sondeo de fuentes.

## A mano

```
pip install -r requirements.txt pytest
python -m pytest -q tests
RECOLECTOR_CONFIG=RUTA/informado/config python -m recolector.recolectar
python comparar_sombra.py RUTA/informado
```
