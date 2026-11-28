# Plan de Tesis EEG/SSVEP: preguntas abiertas y tareas pendientes

Fuente: `PLAN DE TESIS V1.pdf`, transcrito literalmente en `PLAN_TESIS.md`. Solo se aplican las
correcciones que los autores autorizan (ver la bitácora de la sección G).
Este archivo **no forma parte del plan**: es la hoja de trabajo para rellenarlo.
La lista viva de marcadores se obtiene siempre con:

```
python scripts/audit_style_grammar.py --perfil plan_eeg
```

> Los datos técnicos marcados con **(verificar)** son sugerencias de partida que deben confirmarse
> contra el artículo original antes de escribirse en el plan. No se ha insertado ninguno en el documento.

---

## A. Decisiones tomadas (28/11/2026)

| # | Tema | Decisión |
|---|---|---|
| D1 | Arquitectura generativa | **Transformers.** Se descartan GAN y difusión como propuesta (pueden citarse como antecedentes). |
| D2 | Norma de citación | **IEEE numérica `[n]`.** El auditor del perfil `plan_eeg` la acepta y verifica que cada `[n]` citado tenga su entrada en REFERENCIAS. |
| D3 | Formato | **A4, Times New Roman 12, interlineado 1,5** (márgenes 3,5/2,5 cm). |
| D4 | Asesor | **Se deja sin completar** (marcador P00 en la portada). |
| D5 | Bases de datos | **Ambas: Benchmark y BETA** (Universidad de Tsinghua). |
| D6 | Clasificadores | **Los del texto:** clasificador basado en PSD, TRCA, EEGNet y WaveNet, con FBCCA como referencia del estado del arte. |
| D7 | Aumentos clásicos | **Traslación en el tiempo e inversión de espejo.** La inversión de espejo consiste en **invertir el segmento completo en el tiempo** (leer la señal al revés). |
| D8 | Métricas de clasificación | **Precisión con desviación estándar e ITR** para comparar los clasificadores. |
| D9 | Métricas de generación | **PSD y SNR**, más otras que aún se están investigando. |
| D10 | Protocolo de evaluación | **Entre sujetos** (*cross-subject*). |
| - | Enlaces de referencias | **Se mantienen como están**; se cambiarán por enlaces oficiales más adelante. |

## B. Preguntas abiertas

| # | Pregunta | Afecta a |
|---|---|---|
| Q2 | **¿"Precisión" significa *accuracy* (exactitud: aciertos / total) o *precision* (VP / (VP + FP))?** En la literatura SSVEP se reporta casi siempre la exactitud media ± DE junto con el ITR, y el ITR se calcula a partir de la exactitud. Conviene fijar el término antes de redactar 4.7. | OE3, 4.7 |
| Q2b | **Otras métricas de generación** (por investigar): candidatas a evaluar (verificar), como la correlación temporal real/sintético, la distancia entre PSD medias, la SNR en armónicos, la visualización t-SNE/UMAP y *train-on-synthetic-test-on-real* (TSTR). | OE2, 4.7 |
| Q3 | **Regímenes de escasez para OE4:** cuántos bloques o ensayos reales se usan en cada nivel (p. ej. 1, 2, 3… bloques de los sujetos de entrenamiento). | OE4, 4.5, 4.8 |
| Q6 | **¿Hipótesis y variables?** El plan no las tiene; confirmar si la guía de la UNI las exige. | Estructura |

> **Riesgo técnico de D7 a documentar en 4.7:** invertir el segmento en el tiempo conserva la PSD
> (el espectro de magnitud no cambia), pero invierte la fase de la respuesta SSVEP. Como TRCA y las
> plantillas de referencia dependen de la fase, conviene justificar este aumento con una cita o
> analizar su efecto en los resultados.
>
> **Implicación de D10:** con evaluación entre sujetos, FBCCA sigue sin entrenamiento, mientras que
> TRCA, el clasificador PSD, EEGNet y WaveNet se entrenan con los sujetos de entrenamiento y se
> prueban en sujetos no vistos (p. ej. *leave-one-subject-out*). Hay que confirmar el esquema de
> particionado en 4.5 y 4.7.

---

## C. Notas de los autores dentro del texto (marcadores `[[Pnn: ...]]`)

| ID | Sección | Nota literal | Qué hay que hacer |
|---|---|---|---|
| P00 | Portada | Nombre del asesor | Se deja pendiente por decisión D4. |
| P01 | 1.2 | Agregar fuente o calcular en base a los articulos | Sustentar los "10 - 45 min por sujeto por sesión" con la duración declarada de los protocolos de Benchmark y BETA, o con los artículos [1]–[4]. |
| P02 | 1.2 | Es el unico metodo? | No: también existen el CCA estándar y otros métodos sin entrenamiento (verificar). Redactar algo como "métodos sin entrenamiento como CCA y FBCCA [n]". |
| P04 | 1.2 | Completar la lista de metodos usados | Candidatos (verificar): EEGNet, CCNN, ConvCA, la DNN de Guney et al., SSVEPformer. Confirmar con fuente el uso de **WaveNet** como *clasificador* SSVEP (originalmente es un modelo generativo de audio). |
| P05 | 1.2 | Buscar acerca de generalizacion y detalles con respecto a los metodos | Evidencia de la caída de exactitud entre sujetos (*cross-subject*) frente a dentro de sujeto (*within-subject*). |
| P06 | 1.2 | Hablar de los metodos de aumento de datos clasicos | Un párrafo sobre **traslación en el tiempo e inversión de espejo (inversión temporal del segmento)** (D7), con su cita IEEE. |
| P07 | 1.2 | Hablar acerca de la ia generativa y su uso en generacion de datos extras | Un párrafo sobre modelos generativos para EEG sintético (GAN, VAE, difusión, Transformers) enlazado con [4], que conduzca a la elección de Transformers (D1). |

Resueltos: P03 (se eliminó la afirmación sobre las armónicas en FBCCA) y P08 (D1: Transformers).

---

## D. Secciones vacías (marcadores `[Redacción correspondiente a ...]`)

| Sección | Contenido esperado |
|---|---|
| 3.1 Densidad Espectral de potencia | Título suelto que **duplica** la viñeta PSD de "Análisis… en el dominio de la frecuencia". Decidir si se desarrolla (método de Welch, resolución espectral) o se elimina. |
| 3.1 Transformada corta de fourier | Igual que la anterior, pero para STFT. |
| 4.1 Tipo de Investigación | Probablemente "aplicada" o "tecnológica". |
| 4.2 Nivel de Investigación | Probablemente "explicativo" o "experimental" (efecto del aumento sobre el desempeño). |
| 4.3 Métodos de Trabajo | Metodología de proceso coherente con las seis etapas de 4.8 (p. ej. CRISP-DM o CRISP-ML(Q)) y método experimental. El PDF tenía una barra negra en esta zona. |
| 4.5 Tipo de Diseño | Diseño experimental computacional con tres condiciones (sin aumento, aumento clásico de D7 y aumento con Transformer) × los cuatro clasificadores de D6 × los regímenes de Q3, sobre Benchmark y BETA, con evaluación entre sujetos (D10). |
| 4.6 Técnicas e Instrumentos de Recolección de Datos | Análisis documental de bases públicas; instrumentos: archivos `.mat` de Benchmark y BETA, y scripts de descarga. |
| 4.7 Técnicas e Instrumentos de Análisis y Procesamiento de Datos | Herramientas (Python, MNE, SciPy, PyTorch), métricas (D8, D9, Q2) y pruebas estadísticas (p. ej. Wilcoxon o ANOVA de medidas repetidas). |
| 5.1 Cronograma | Diagrama de Gantt sobre las seis etapas de 4.8. |
| 5.2 Presupuesto | GPU o nube, licencias, horas-hombre y bibliografía. |
| 5.3 Financiamiento | Autofinanciado u otra fuente. |
| ANEXOS | Matriz de consistencia (si se exige), descripción de Benchmark y BETA, etc. |

---

## E. Erratas restantes (NO corregidas; requieren autorización)

| # | Ubicación | Texto actual | Observación |
|---|---|---|---|
| E7 | 1.2.1 | "yadav et al", "Riascos, et al", "Karikari, et al" | En IEEE: "Yadav *et al.* [3]", sin coma antes de *et al.* |
| E8 | 1.2.1 | "…[2]. Existe…" / "[3]. Menciona…" | El punto corta la oración: "…[2], existe…", "…[3] menciona…". |
| E9 | 1.2 | "Descripción. del Problema" (índice y título) | Sobra un punto. |
| E10 | Índice | "1.1 Diagnostico" | Sin tilde; en el cuerpo dice "Diagnóstico". |
| E12 | Título del Cap. I (PDF) | "PROBLEMА" | En el PDF la "А" es cirílica; ya se transcribió con "A" latina. |
| E14 | 1.2.2.1 | "adquisición ?" | Sobra el espacio antes del signo de cierre. |
| E15 | 3.2 | (no existen) | Faltan definiciones de TRCA, EEGNet, WaveNet, Transformer y aumento de datos. LDA y CCA están definidos, pero no se usan en el texto. |
| E16 | 1.1 | "electroencefalográficas(EEG)", "mediante  procesamiento" | Espaciado. |
| E17 | 3.1 | Sin citas | Todo el Cap. III necesita respaldo bibliográfico [n]. |

---

## F. Referencias (enlaces se mantienen por ahora)

| Ref. | Enlace actual | Pendiente para la versión final |
|---|---|---|
| [1] | esann.org/…/ES2024-4.pdf | Formato IEEE completo (autores, título, ESANN 2024, páginas). |
| [2] | sci-net.xyz/10.1007/s12551-023-01138-6 | Enlace oficial `https://doi.org/10.1007/s12551-023-01138-6` y formato IEEE. |
| [3] | sci-net.xyz/10.1007/s11042-023-15653-x | Enlace oficial `https://doi.org/10.1007/s11042-023-15653-x` y formato IEEE. |
| [4] | ieeexplore-ieee-org.uni.lookproxy.com/… | Enlace oficial `https://ieeexplore.ieee.org/document/9385317` y formato IEEE. |
| - | - | Solo hay 4 antecedentes; ampliar 1.2.1. Agregar las referencias de Benchmark, BETA, FBCCA, TRCA, EEGNet, WaveNet y Transformer. |

---

## G. Bitácora de correcciones autorizadas

| Fecha | Sección | Antes | Después |
|---|---|---|---|
| 28/11/2026 | 1.1 | "interfaces cerebro- computador (BCI Brain-computer interface)" | "interfaces cerebro-computadora (Brain-Computer Interfaces, BCI)" |
| 28/11/2026 | 1.2 | "Sin embargo estos se encuentran limitados en su capacidad de discernir frecuencias armónicas [[P03…]] y limitan…" | "Sin embargo estos limitan…" |
| 28/11/2026 | 1.2 | "uso del interfaz" | "uso de la interfaz" (concordancia por la normalización de BCI) |
| 28/11/2026 | 1.2.1 | "el letrado de BCI" | "la *BCI literacy*" |
| 28/11/2026 | 1.2.2 | "Interfaces Cerebro Máquina basados en el paradigma de Estímulos Visuales en Estadio Estacionario… de los interfaces" | "interfaces cerebro-computadora (BCI) basadas en el paradigma de Estímulos Visuales en Estado Estable… de las interfaces" |
| 28/11/2026 | 1.2.2.2 | Nota P08 (Transformers/GAN/difusión) | Eliminada (D1) |
| 28/11/2026 | 1.2.3.2 | "EEGNe" | "EEGNet" |
| 28/11/2026 | 3.1 | "Sistema Intencionalidad 10 -20" | "Sistema Internacional 10-20" |
| 28/11/2026 | 4.4 / 4.5 | Texto de población y muestra bajo "4.5 Tipo de Diseño" | Movido a "4.4 Población y Muestra"; 4.5 queda como sección vacía |
| 28/11/2026 | 4.4 | "Se consideran inicialmente las bases de datos Benchmark y BETA de la Universidad de Tsinghua, cuya selección definitiva dependerá de la disponibilidad, calidad y compatibilidad de los registros con los objetivos de la investigación." | "Se utilizarán ambas bases de datos, Benchmark y BETA, de la Universidad de Tsinghua." |
| 28/11/2026 | 1.2.2 | "paradigma de Estímulos Visuales en Estado Estable" | "paradigma de Potenciales Evocados Visuales de Estado Estable (SSVEP)" (traducción de *Steady-State Visual Evoked Potentials*, como en 1.1 y 3.2) |
| 28/11/2026 | 1.2.1 | "la *BCI literacy*" | "la *BCI illiteracy*" |

---

## H. Qué se tiene que hacer (orden sugerido)

1. Responder Q2 (precisión o exactitud) y Q3 (regímenes de escasez), e investigar Q2b: definen 4.5 y 4.7.
2. Conseguir los PDF de [1]–[4] y de las fuentes de Benchmark, BETA, FBCCA, TRCA, EEGNet y WaveNet en la carpeta de evidencias.
3. Cerrar P01, P02 y P04–P07 en 1.2 con citas IEEE.
4. Redactar 4.1, 4.2, 4.3, 4.5, 4.6 y 4.7.
5. Completar el Cap. III con citas y definiciones (E15, E17); decidir qué hacer con los títulos duplicados de PSD y STFT.
6. Cap. V: cronograma, presupuesto y financiamiento.
7. Erratas E7–E16 cuando se autoricen; enlaces oficiales y formato IEEE de las referencias (sección F).
8. Después de cada cambio: `python scripts/build_plan_tesis_docx.py`, luego `python scripts/audit_style_grammar.py --perfil plan_eeg`, y un commit.
