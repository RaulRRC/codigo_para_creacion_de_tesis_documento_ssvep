# Plan de Tesis EEG/SSVEP: preguntas abiertas y tareas pendientes

Fuente: `PLAN DE TESIS V1.pdf` (transcrito literalmente en `PLAN_TESIS.md`, sin corregir nada).
Este archivo **no forma parte del plan**: es la hoja de trabajo para rellenarlo.
La lista viva de marcadores se obtiene siempre con:

```
python scripts/audit_style_grammar.py --perfil plan_eeg
```

> Datos técnicos marcados con **(verificar)** son sugerencias de partida que deben confirmarse
> contra el artículo original antes de escribirse en el plan. No se ha insertado ninguno en el documento.

---

## A. Decisiones que bloquean la redacción (responder primero)

| # | Pregunta | Afecta a |
|---|---|---|
| D1 | **Arquitectura generativa: ¿Transformer, GAN o difusión?** (nota P08). El título, el objetivo general, OE1, el problema específico 1 y la justificación dicen "Transformers"; si se cambia, hay que reescribir todos. Opción intermedia: Transformer como generador dentro de un esquema GAN o de difusión. | Título, 1.2.2.2, 1.2.3.1, 2.1, 2.2, 4.8 |
| D2 | **Norma de citación exigida por la UNI (FIIS, posgrado): ¿IEEE numérica o APA 7?** El plan usa `[1]`…`[4]`; las reglas del repositorio (SipánGPT) prohíben corchetes numéricos. El auditor del plan los reporta solo como advertencia hasta decidir. | 1.2.1, Referencias |
| D3 | **Formato oficial de la UNI** (márgenes, fuente, interlineado, numeración, ¿lleva hipótesis y matriz de consistencia?). El generador usa por ahora A4, márgenes 3,5/2,5 cm y Times New Roman 12 con interlineado 1,5. | Todo el .docx |
| D4 | **Nombre del asesor** (marcador P00 en la portada). Confirmar también la grafía "Kewin Rougelly Cuadros Claro" y si "Jhan Gomez" va con nombre completo. | Portada |
| D5 | **Bases de datos definitivas:** Benchmark (Wang et al., 2017 (verificar): 35 sujetos, 40 objetivos de 8–15,8 Hz, 64 canales) y/o BETA (Liu et al., 2020 (verificar): 70 sujetos). | 4.4, 4.5, 4.6 |
| D6 | **Clasificadores a comparar:** el plan nombra PSD, TRCA, EEGNet, "EEGNe", WaveNet y FBCCA (línea base). LDA y CCA aparecen en 3.2 pero no se usan en el texto. | 1.2, 1.2.3.2, 3.2, 4.7 |
| D7 | **Aumentos "tradicionales" contra los que se compara** (OE3): por ejemplo ruido gaussiano, desplazamiento temporal, escalado de amplitud, recorte/ventaneo, *mixup*, permutación de segmentos. | 1.2 (P06), 4.7 |
| D8 | **Métricas:** de clasificación (exactitud, ITR en bits/min, F1) y de similitud real/sintético (PSD media, SNR en la frecuencia de estímulo y sus armónicos, correlación, distancia espectral, t-SNE/UMAP, *train-on-synthetic-test-on-real*). | OE2, OE3, 4.7 |
| D9 | **Regímenes de escasez para OE4:** cuántos bloques/ensayos reales por sujeto (p. ej. 1, 2, 3… bloques) y si la evaluación es dependiente o independiente del sujeto. | OE4, 4.5, 4.8 |

---

## B. Notas de los autores dentro del texto (marcadores `[[Pnn: ...]]`)

| ID | Sección | Nota literal | Qué hay que hacer |
|---|---|---|---|
| P00 | Portada | Nombre del asesor | Escribir el nombre (D4). |
| P01 | 1.2 | Agregar fuente o calcular en base a los articulos | Sustentar los "10 - 45 min por sujeto por sesión" con la duración declarada de los protocolos de Benchmark/BETA o de los artículos [1]–[4]. |
| P02 | 1.2 | Es el unico metodo? | No: también existen CCA estándar, MEC, MsetCCA y otros métodos sin entrenamiento (verificar). Redactar "métodos sin entrenamiento como CCA y FBCCA (Chen et al., 2015 (verificar))". |
| P03 | 1.2 | Corroborar a otros metodos o especificar que solo es para FBCCA | **Revisar la afirmación.** 3.2 (definición 4) dice que FBCCA *aprovecha* los armónicos; 1.2 dice que está *limitado* para discernirlos. Hay que precisar cuál es la limitación real (p. ej. referencias sinusoidales fijas, sin datos de calibración del sujeto). |
| P04 | 1.2 | Completar la lista de metodos usados | Candidatos (verificar): EEGNet (Lawhern et al., 2018), CCNN, ConvCA, DNN de Guney et al. (2021), SSVEPformer. Confirmar si **WaveNet** se ha usado como *clasificador* SSVEP: es originalmente un modelo generativo de audio. |
| P05 | 1.2 | Buscar acerca de generalizacion y detalles con respecto a los metodos | Buscar evidencia de la caída de exactitud entre sujetos (*cross-subject*) frente a dentro de sujeto (*within-subject*). |
| P06 | 1.2 | Hablar de los metodos de aumento de datos clasicos | Un párrafo sobre aumento clásico en EEG (ver D7), con su cita. |
| P07 | 1.2 | Hablar acerca de la ia generativa y su uso en generacion de datos extras | Un párrafo sobre GAN, VAE, difusión y Transformers para EEG sintético, con citas, y enlazarlo con [4]. |
| P08 | 1.2.2.2 | Se mantiene transformers o se va por GANs… o ir por difusión | Es la decisión D1. Al resolverla, eliminar el marcador. |

---

## C. Secciones vacías en el PDF (marcadores `[Redacción correspondiente a ...]`)

| Sección | Contenido esperado |
|---|---|
| 3.1 Densidad Espectral de potencia | Título suelto al final de 3.1 que **duplica** la viñeta PSD de "Análisis… en el dominio de la frecuencia". Decidir si se desarrolla (método de Welch, resolución) o se elimina. |
| 3.1 Transformada corta de fourier | Igual que la anterior, pero para STFT. |
| 4.1 Tipo de Investigación | Probablemente "aplicada" o "tecnológica" (confirmar con la guía UNI). |
| 4.2 Nivel de Investigación | Probablemente "explicativo" o "experimental" (efecto del aumento sobre el desempeño). |
| 4.3 Métodos de Trabajo | Metodología de proceso (p. ej. CRISP-DM o CRISP-ML(Q), coherente con las seis etapas de 4.8) y método experimental. **El PDF tiene una barra negra en esta zona:** confirmar si ocultaba texto. |
| 4.4 Población y Muestra | **Ver E1:** el texto que está bajo 4.5 parece pertenecer aquí. |
| 4.6 Técnicas e Instrumentos de Recolección de Datos | Análisis documental de bases públicas; instrumentos: archivos `.mat` de Benchmark y BETA, y scripts de descarga. |
| 4.7 Técnicas e Instrumentos de Análisis y Procesamiento de Datos | Herramientas (Python, MNE, SciPy, PyTorch), métricas (D8) y pruebas estadísticas (p. ej. Wilcoxon o ANOVA de medidas repetidas). |
| 5.1 Cronograma | Diagrama de Gantt sobre las seis etapas de 4.8. |
| 5.2 Presupuesto | GPU o nube, licencias, horas-hombre y bibliografía. |
| 5.3 Financiamiento | Autofinanciado u otra fuente. |
| ANEXOS | Matriz de consistencia (si la UNI la exige), descripción de las bases de datos, etc. |

---

## D. Inconsistencias y erratas detectadas (NO corregidas, por instrucción de no modificar)

| # | Ubicación | Texto actual | Observación |
|---|---|---|---|
| E1 | 4.5 Tipo de Diseño | "La investigación utilizará registros…", "La muestra estará conformada…" | El contenido describe **población y muestra**, no tipo de diseño. Probablemente 4.4 quedó oculto por la barra negra y el texto debe moverse a 4.4. Falta también el diseño propiamente dicho (p. ej. experimental computacional con grupos de comparación: sin aumento, con aumento clásico y con aumento generativo). |
| E2 | 3.1 | "Sistema Intencionalidad 10 -20" | Debe decir "Sistema **Internacional** 10-20". |
| E3 | 1.2.3.2 | "EEGNe" | Debe decir "EEGNet". |
| E4 | 1.2.2 | "Estímulos Visuales en Estadio Estacionario" | No coincide con la definición de SSVEP (Potenciales Evocados Visuales de Estado Estable). |
| E5 | 1.1 / 1.2.2 / 3.1 | "cerebro- computador", "Cerebro Máquina", "cerebro-computadora" | Tres nombres distintos para BCI; unificar en "interfaz cerebro-computadora". |
| E6 | 1.2.1 | "el letrado de BCI" | El término habitual es "analfabetismo BCI" (*BCI illiteracy*) o "ineficiencia BCI". Verificar también el rango "15 al 30%" en [3]. |
| E7 | 1.2.1 | "yadav et al", "Riascos, et al", "Karikari, et al" | Mayúscula inicial en Yadav y sin coma antes de "et al.". |
| E8 | 1.2.1 | "Según Riascos, et al [1] y Karikari, et al [2]. Existe…" / "[3]. Menciona…" | El punto corta la oración; debería seguir con minúscula ("…[2], existe…"). |
| E9 | 1.2 | "Descripción. del Problema" (en el índice y en el título) | Sobra un punto. |
| E10 | Índice | "1.1 Diagnostico" | Sin tilde; en el cuerpo dice "Diagnóstico". |
| E11 | Índice (PDF) | "1.2.1 Antecedentes Bibliográficos. 1.2.2 Formulación del Problema." | En el PDF las dos entradas estaban en una sola línea. En la transcripción se separaron en dos líneas (solo estructura, sin cambiar palabras). |
| E12 | Título del Cap. I (PDF) | "PROBLEMА" | En el PDF la última "А" es una letra **cirílica** (U+0410), lo que impide encontrarlo con búsquedas. Se transcribió con "A" latina. |
| E13 | 1.2.2 | "los interfaces" / "del interfaz" (1.2) | "Interfaz" es femenino: "las interfaces", "de la interfaz". |
| E14 | 1.2.2.1 | "adquisición ?" | Sobra el espacio antes del signo de cierre. |
| E15 | 1.2.3.2 | "clasificadores de frecuencia tales como: Clasificadores en base a PSD, TRCA…" | TRCA, EEGNet, WaveNet, Transformer, GAN y "aumento de datos" no tienen definición en 3.2; LDA y CCA sí, aunque no se usan. |
| E16 | 1.1 | "electroencefalográficas(EEG)", "mediante  procesamiento" (doble espacio) | Espaciado. |
| E17 | General | Las Bases Teóricas (3.1) no tienen ninguna cita | Todo el Cap. III necesita respaldo bibliográfico. |
| E18 | Estructura | No hay **hipótesis** ni **variables** | Confirmar si la guía UNI las exige (D3). |

---

## E. Referencias: problemas a resolver

| Ref. | Enlace actual | Problema | Acción |
|---|---|---|---|
| [1] | esann.org/…/ES2024-4.pdf | Solo hay URL | Completar autores, título, actas ESANN 2024 y páginas (Riascos et al.). |
| [2] | sci-net.xyz/10.1007/s12551-023-01138-6 | **sci-net es un espejo no oficial** (biblioteca "sombra"), no aceptable en un plan | Reemplazar por `https://doi.org/10.1007/s12551-023-01138-6` y completar la referencia (Karikari et al.). |
| [3] | sci-net.xyz/10.1007/s11042-023-15653-x | El mismo problema | `https://doi.org/10.1007/s11042-023-15653-x` (Yadav et al.). |
| [4] | ieeexplore-ieee-org.uni.lookproxy.com/… | Enlace del **proxy institucional** (no funciona fuera de la UNI) | `https://ieeexplore.ieee.org/document/9385317`; identificar autores y título. |
| - | - | Solo hay 4 antecedentes | Ampliar 1.2.1 (lo usual es 10 o más, entre nacionales e internacionales; confirmar con D3). |

---

## F. Qué se tiene que hacer (orden sugerido)

1. **Responder D1–D4** (arquitectura, norma de citación, formato UNI y asesor): sin esto se reescribiría dos veces.
2. **Corregir referencias** (sección E) y conseguir los PDF de [1]–[4] en la carpeta de evidencias.
3. **Cerrar las notas P01–P07** en 1.2 con fuentes reales (búsqueda bibliográfica dirigida).
4. **Resolver E1** (mover el texto de 4.5 a 4.4 y redactar el diseño real), luego **4.1–4.3, 4.6 y 4.7**.
5. **Completar el Cap. III** con citas, eliminar o desarrollar los títulos duplicados PSD/STFT y añadir definiciones (TRCA, EEGNet, Transformer, GAN, aumento de datos).
6. **Cap. V:** cronograma (Gantt), presupuesto y financiamiento.
7. **Pasada de erratas** E2–E16 cuando se autorice modificar el texto.
8. Después de cada cambio: `python scripts/build_plan_tesis_docx.py`, luego `python scripts/audit_style_grammar.py --perfil plan_eeg`, y un commit.
