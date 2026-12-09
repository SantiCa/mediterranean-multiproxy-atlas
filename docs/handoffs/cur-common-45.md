# CUR-COMMON-45

09-12-2026. `atlas-quantitative-2026-12-09-v45-cec72a862ca` añade el espeleotema RAT de la cueva Murada (Menorca), tres series y 931 observaciones a v44. Los registros y series anteriores se conservan; cuatro valores sin edad permanecen sin fechar.

La [tabla PANGAEA.986464](https://doi.pangaea.de/10.1594/PANGAEA.986464) y [Torner et al. (2025)](https://doi.org/10.5194/cp-21-465-2025) documentan δ¹⁸O y δ¹³C de carbonato (‰ PDB, referencia VPDB) y Mg/Ca (mmol/mol). Son indicadores geoquímicos interpretados en contexto hidroclimático y de cueva; no son mediciones directas de temperatura superficial marina ni de precipitación. Se conservan las desviaciones estándar de Mg/Ca publicadas para sus muestras.

El artículo describe un modelo StalAge con 39 dataciones U/Th para RAT. La columna nativa se denomina «Age dated», pero contiene edades puntuales del modelo en ka BP. Se conserva sin interpolación nueva. Los límites e incertidumbres de edad permanecen en la tabla original y no se trasladaron al formato compacto. El geocódigo nativo «Depth sed» corresponde aquí a posición en el espeleotema, no a profundidad sedimentaria.

Se revisaron nombre y proximidad: Algendar está aproximadamente a 1,3 km, pero es otro lugar denominado; la cercanía no demuestra identidad ni independencia entre archivos. La auditoría no encontró vectores completos duplicados. Las 931 observaciones, edades, posiciones y desviaciones disponibles de Mg/Ca coinciden con el original. La auditoría científica no detectó errores estructurales y conserva avisos históricos; las auditorías de uso y alias controlados no detectaron errores.

Pasaron los archivos de pruebas Python, 50 pruebas Node, TypeScript y compilación. La instantánea se cotejó celda a celda: 1.090.420 valores en 1.286 archivos. Reproducir con `python scripts/build_common_v45.py --fetch`. Integración y publicación para rol 04; conservar la selección manual de grupos y el QC heredado, y realizar el QA visual pendiente de esa selección.
