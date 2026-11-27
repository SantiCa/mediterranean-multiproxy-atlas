# CUR-ECO-42

27-11-2026. `atlas-quantitative-2026-11-27-v42-c0df91a7dd9` añade el evento LVL del lago Vouliagmeni (Grecia), nueve series y 324 recuentos de quistes de dinoflagelados a v41. La tabla reúne muestras de tres testigos (`LVL15 - 1`, `LVL15 - 3`, `LVL15 - 4`) bajo un único evento; no se cuentan como emplazamientos independientes.

La [tabla PANGAEA.963254](https://doi.pangaea.de/10.1594/PANGAEA.963254) documenta recuentos de la fracción >10 µm para diferentes taxones y dinoflagelados indeterminados. El [artículo relacionado de Koutsodendris et al. (2023)](https://doi.org/10.1177/09596836231183062) interpreta los cambios del ecosistema lacustre en un marco multiproxy, incluida su conexión artificial con el mar. Los recuentos (`#`) no son porcentajes ni concentraciones por masa; tampoco se convierten automáticamente en salinidad.

Se conservan las edades originales en años CE y su transformación explícita `(1950 − CE)/1000` a ka BP. Las 15 muestras identificadas como turbiditas en la fuente no tienen edad publicada: sus 135 valores permanecen sin fechar, sin interpolación. El código de testigo, la marca de turbidita y los límites de cada intervalo se consultan en las filas originales mediante sus localizadores. Los ceros medidos se conservan. La identidad entre archivos y el modelo cronológico requieren revisión independiente.

Los 324 valores, edades, profundidades y localizadores coinciden con el original. La auditoría científica no detectó errores estructurales y conserva avisos históricos; las auditorías de uso y alias controlados no detectaron errores ni vectores completos duplicados. Pasaron los archivos de pruebas Python, 49 pruebas Node, TypeScript y compilación. La instantánea se cotejó celda a celda: 1.085.076 valores en 1.265 archivos. Reproducir con `python scripts/build_common_v42.py --fetch`.

Integración y publicación para rol 04, incluyendo la validación de asociaciones y el QC heredado de v41.
