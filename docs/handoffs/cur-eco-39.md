# CUR-ECO-39

27-11-2026. `atlas-quantitative-2026-11-27-v39-c8f9da1a39c` incorpora seis eventos, 24 series y 1.824 observaciones a v38, conservando su contenido. Son Plan du Laus (ALLOS), Balladrum (BAL2), Malschötscher Hotter (MALSCH), Pavullo nel Frignano (PAVULLO), turbera de Peyre (PEYREII) y Lago di Nemi (PNEM94-1B).

La [tabla PANGAEA.989934](https://doi.pangaea.de/10.1594/PANGAEA.989934), relacionada con [d'Oliveira et al. (2025)](https://doi.org/10.5194/cp-21-2331-2025), aporta la media publicada de MAT y BRT para temperatura del aire (°C) y precipitación (mm por estación), separadas por verano e invierno. Son reconstrucciones climáticas basadas en polen, no observaciones directas; los componentes y la media comparten muestras. No se calculan valores ni incertidumbres adicionales.

Se cotejaron nombres y proximidad frente a v38. La distancia no demuestra independencia entre archivos; quedan pendientes la identidad cruzada y la revisión de los modelos de edad. El TSV identifica las fuentes previas de las secuencias, incluido el artículo de Lago di Nemi y los DOI Neotoma de los demás eventos. Los caracteres de reemplazo presentes en algunos metadatos del TSV servido por el proveedor se conservan; las unidades de las columnas seleccionadas se cotejaron con XML.

Las 1.824 observaciones nuevas coinciden con sus edades, profundidades y localizadores originales. La auditoría científica no encontró errores estructurales; señala 47 temperaturas invernales de ALLOS inferiores a −3 °C (mínimo −11,84 °C) y 55 de MALSCH (mínimo −17,11 °C). El umbral genérico de °C también se aplica a series marinas y no establece por sí solo un error en reconstrucciones de aire invernal: conservar originales y revisar científicamente. Persisten avisos históricos. Auditoría de uso sin vectores duplicados y alias controlados revisados.

Pasaron los archivos de pruebas Python, 49 pruebas Node, TypeScript y compilación. La instantánea se cotejó celda a celda: 1.083.124 valores en 1.248 archivos. Reproducir con `python scripts/build_common_v39.py --fetch`. Integración y publicación para rol 04, conservando el QC heredado.
