# CUR-COMMON-44

09-12-2026. `atlas-quantitative-2026-12-09-v44-cc845e9757f` añade un registro, una serie y 265 valores de δ¹⁸O en calcita del espeleotema BA18-4 de la cueva de Básura (Italia). Los registros y series de v43 se conservan.

La [tabla PANGAEA.982324](https://doi.pangaea.de/10.1594/PANGAEA.982324), publicada en 2025 y relacionada con [Hu et al. (2022)](https://doi.org/10.1038/s41467-022-34952-9), registra δ¹⁸O de calcita en ‰ PDB frente a VPDB. La señal se usa en la interpretación de cambios hidrológicos y de circulación atmosférica; no es una medición directa de temperatura ni precipitación. Se conservan las edades puntuales publicadas en ka BP y la distancia original en milímetros a lo largo del espeleotema, que no es profundidad sedimentaria.

La fuente incluye error de edad de 2σ y columnas asimétricas que siguen disponibles en el original; no se han trasladado al formato compacto ni se ha estimado incertidumbre nueva. La cronología y la interpretación requieren revisión independiente. La búsqueda por nombre y cercanía no halló el mismo evento en el atlas; la ausencia de coincidencia espacial no demuestra independencia con todas las bases.

Se examinó también [PANGAEA.995416](https://doi.pangaea.de/10.1594/PANGAEA.995416), de 2026, con 796 valores de δ¹⁸O de foraminíferos bentónicos del compuesto U1386. El integrador la retiene porque existe un registro homónimo de Mendeley con coordenadas redondeadas y el enlace entre proveedores requiere coordenadas exactas. No se fuerza la vinculación ni se añade un duplicado. La fuente indica además que el propio δ¹⁸O contribuyó a establecer la cronología y que mezcla especies, sin asignación por fila. PANGAEA.993913, 992690 y 991019 ya tenían series en v43; PANGAEA.994156 conserva pendiente su revisión cronológica.

Se cotejaron los 265 valores, edades, distancias y localizadores con la fuente. Auditorías científicas y de alias sin errores estructurales ni vectores completos duplicados, con avisos históricos conservados. Pasaron los archivos de pruebas Python, 50 pruebas Node, TypeScript y compilación. La instantánea se cotejó celda a celda: 1.089.489 valores en 1.283 archivos. Reproducir con `python scripts/build_common_v44.py --fetch`.

Integración y publicación para rol 04; conservar la selección manual de grupos y el QC heredado, y realizar el QA visual pendiente de esa selección.
