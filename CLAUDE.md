# informado-recolector

Las reglas de trabajo del proyecto están en el CLAUDE.md de `nicoceijas/informado`: valen también acá (ningún cambio sin consulta a Nico, castellano rioplatense, nada que dependa de Chrome). El estado y los pendientes están en el `ESTADO.md` de Informado.

Esta pieza:
- **En sombra desde el 4/12:** todavía manda el recolector de Informado. No cambies la lógica de captura durante la sombra: rompería la comparación. Si hay que reparar un feed, se repara en Informado (y acá, igual).
- De cada nota se guarda título, bajada breve, fecha, sección y enlace. Nunca el cuerpo, y nada que saltee muros de pago.
- Cambiar fuentes, frecuencias o exclusiones es un cambio de criterio: se propone a Nico.
- Antes de subir: `python -m pytest -q tests`.
- El formato de las notas está en `docs/formato.md` de `nicoceijas/informado-procesamiento`.
