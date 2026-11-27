# CUR-ECO-43

27-11-2026. `atlas-quantitative-2026-11-27-v43-c0c7c16a0d0` añade el testigo DP30PC del golfo de Tarento, 17 series y 4.148 recuentos de quistes de dinoflagelados a v42. Se conservan los registros y series del padre.

La [tabla PANGAEA.962972](https://doi.pangaea.de/10.1594/PANGAEA.962972) acompaña el [artículo de Zonneveld et al. (2024)](https://doi.org/10.1126/sciadv.adk1033). Se seleccionaron 17 taxones nominales y se excluyeron las categorías de quistes retrabajados y otros. Son recuentos nativos (`#`), no porcentajes ni concentraciones; no se infiere automáticamente temperatura o salinidad a partir de un taxón. La fuente también contiene reconstrucciones e índices, no incorporados en esta tanda.

Las edades numéricas etiquetadas BCE/CE se conservan y transforman aritméticamente con `(1950 − año)/1000` a ka BP, sin interpolación. La convención de año cero para los valores anteriores a nuestra era y el modelo de edad requieren revisión independiente. Los testigos GT89-3 y GT90-3 están a unos 11 km: son nombres y campañas distintos, pero la proximidad no demuestra independencia de muestras ni comparabilidad de cronologías.

Los 4.148 valores, edades, profundidades y localizadores coinciden con la tabla original. La auditoría científica no detectó errores estructurales y conserva avisos heredados; las auditorías de uso y alias controlados no detectaron errores ni vectores completos duplicados. Pasaron los archivos de pruebas Python, 49 pruebas Node, TypeScript y compilación. La instantánea se cotejó celda a celda: 1.089.224 valores en 1.282 archivos. Reproducir con `python scripts/build_common_v43.py --fetch`.

Integración y publicación para rol 04, conservando la validación de asociaciones y el QC heredado de v41–v42.
