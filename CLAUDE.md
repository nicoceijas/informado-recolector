# informado-recolector

Las reglas de trabajo del proyecto están en el CLAUDE.md de `nicoceijas/informado`: valen también acá (ningún cambio sin consulta a Nico, castellano rioplatense, nada que dependa de Chrome). El estado y los pendientes están en el `ESTADO.md` de Informado.

Esta pieza:
- **En producción desde el 11/12** (paso 3 de la mudanza): las notas que usan procesamiento y servicios salen de acá. La configuración (`config/fuentes.yaml` y `config/temas.yaml`) todavía se lee de `nicoceijas/informado` hasta el paso 5. Si hay que reparar un feed, se repara acá. `config/` de este repositorio es una copia que no se usa: la que vale es la de Informado.
- De cada nota se guarda título, bajada breve, fecha, sección y enlace. Nunca el cuerpo, y nada que saltee muros de pago.
- Cambiar fuentes, frecuencias o exclusiones es un cambio de criterio: se propone a Nico.
- Antes de subir: `python -m pytest -q tests`.
- El formato de las notas está en `docs/formato.md` de `nicoceijas/informado-procesamiento`.
