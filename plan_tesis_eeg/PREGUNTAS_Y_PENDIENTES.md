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
| D6 | Clasificadores | **Entrenados en las 3 condiciones:** clasificador basado en PSD, EEGNet y WaveNet. **Referencias del estado del arte:** FBCCA (sin entrenamiento) y TRCA [18] (desde el 29/11/2026; ver D25). |
| D7 | Aumentos clásicos | **Solo traslación en el tiempo, implementada como segmentación por ventana deslizante** (*sliding-window segmentation*) dentro del periodo de estimulación, con **ventana de 2 s y paso de 0,2 s (50 muestras)**: 15 ventanas desplazadas por ensayo en Benchmark y 5 en BETA S16–S70; por cada ensayo real se elige al azar una de las ventanas desplazadas (proporción 1:1). La inversión temporal **se descartó** porque invierte la fase del SSVEP. Redactado en 4.7. |
| D8 | Métricas de clasificación | **Exactitud (*accuracy*) media ± desviación estándar entre sujetos e ITR** (bits/min). |
| D9 | Métricas de generación | **PSD y SNR**, más otras que aún se están investigando. |
| D10 | Protocolo de evaluación | **Entre sujetos, con validación cruzada de 5 grupos de sujetos** (*leave-one-group-out*), asignados al azar en cada base. El generador y los aumentos se ajustan solo con los sujetos de entrenamiento de cada iteración. Redactado en 4.5. |
| D12 | Escasez (OE4) | **Eje A, todos los niveles:** de 1 a 6 bloques por sujeto de entrenamiento en Benchmark y de 1 a 4 en BETA (verificado: Readme de Benchmark y [16]). |
| D13 | Proporción de aumento | **r = 1** (una señal aumentada por cada señal real), igual para la traslación y para el Transformer. Sin análisis de sensibilidad. |
| D15 | Duración de ventanas | **Ventanas de 2 s en ambas bases** (duración mínima de BETA, S1–S15; verificado en [16]). Benchmark (5 s) se recorta igual, de modo que las dos bases sean comparables. Los grupos se asignan al azar sin estratificar. Redactado en 4.5. |
| D16 | Sistema de electrodos | Se menciona que BETA usa el **10-10** [16] y que los canales **se adaptarán al 10-20** (ver Q12). Redactado en 3.1. |
| D17 | Origen de las bases | "Publicadas por el laboratorio BCI de la Universidad de Tsinghua". Redactado en 4.4. |
| D18 | Inicio de la ventana | **2 s contados desde el inicio del estímulo**, sin desfase de latencia. En los archivos, el estímulo empieza a los 0,5 s del ensayo (muestra 125 a 250 Hz) en ambas bases (Readme de Benchmark y [16]). Redactado en 4.5. |
| D19 | Canales | **Opción (a): solo P3, Pz, P4, O1, Oz y O2**, los canales parieto-occipitales comunes al 10-10 y al 10-20. Se descartan PO3, PO4, PO5, PO6 y POz. Redactado en 3.1. Pendiente técnico: confirmar los nombres exactos de esos seis canales en `64-channels.loc` (Benchmark) y en la matriz de canales de BETA antes de programar la selección. |
| D20 | Generador condicionado | **Confirmado:** el Transformer se entrena condicionado a la frecuencia de estimulación, para que cada señal sintética tenga etiqueta. Redactado en 4.7. |
| D21 | Tiempo T del ITR | **T = 2 s + 0,55 s = 2,55 s en ambas bases.** [16] adopta los 0,55 s "according to the previous studies (Chen et al., 2015b; Wang et al., 2017)", y Wang et al. 2017 es Benchmark [15]: el valor es el mismo y no hace falta promediar. Pendiente: confirmarlo en el PDF de [15], que no está en `Papers/`. |
| D22 | Filtrado y normalización | **Pasa-banda de 5 a 100 Hz** (por debajo de los 125 Hz de Nyquist a 250 Hz), **notch de 50 Hz** (red eléctrica del lugar de registro; ambas bases ya traían un notch de 50 Hz [16], [20]) y **z-score por canal de cada ensayo**, con la media y la DE de la propia ventana (sin información de otros sujetos). Redactado en 4.7. |
| D23 | BETA S1–S15 | **Solo como sujetos de prueba:** nunca se entrenan ni se aumentan. Los 5 grupos de BETA se forman con S16–S70 (11 sujetos por grupo) y S1–S15 se evalúan en cada una de las 5 iteraciones; sus resultados se promedian entre iteraciones. Redactado en 4.5 y 4.7. |
| D24 | Tipo, nivel y método | **Aplicada, cuantitativa, nivel explicativo, método experimental computacional** con CRISP-ML(Q) [17] como marco de proceso (sin las fases de despliegue y monitoreo). Redactado en 4.1–4.3. Propuesta: confirmar con el asesor. |
| D25 | TRCA como referencia | **TRCA pasa de clasificador a referencia del estado del arte**, evaluado **dentro de cada sujeto** (uso clásico): validación cruzada dejando un bloque fuera en cada participante de ambas bases (incluidos BETA S1–S15), sin aumento y con el mismo preprocesamiento. Representa el techo con calibración personal; su protocolo es distinto al de los demás métodos (entre sujetos), lo que debe aclararse al comparar. Redactado en 1.2.3.2, 4.2, 4.5 y 4.7. |
| D14 | Repeticiones | **3 semillas por nivel**, promediadas por sujeto antes de calcular la media ± DE entre sujetos. |
| D11 | FBCCA | **Línea base del estado del arte:** no se entrena, así que se evalúa una vez por sujeto de prueba y no depende del aumento. |
| - | Enlaces de referencias | **Se mantienen como están**; se cambiarán por enlaces oficiales más adelante. |

## B. Preguntas abiertas

| # | Pregunta | Afecta a |
|---|---|---|
| Q2b | **Otras métricas de generación** (por investigar): candidatas a evaluar (verificar), como la correlación temporal real/sintético, la distancia entre PSD medias, la SNR en armónicos, la visualización t-SNE/UMAP y *train-on-synthetic-test-on-real* (TSTR). | OE2, 4.7 |
| Q14 | **¿TRCA también se evalúa con menos bloques de calibración?** Con el eje A de escasez, podría calibrarse con 1, 2… bloques del propio sujeto para mostrar cuánto cae con poca calibración (según [16], [18], la exactitud de TRCA depende mucho del número de bloques). Por ahora 4.5 usa todos los bloques restantes (dejar uno fuera). | 4.5 |
| Q15 | **¿Traslación convencional o con fase fija (PLTS)?** Mai *et al.* [7] señalan que la traslación en el tiempo convencional no mejora el desempeño en SSVEP porque rompe la sincronía de fase, y proponen PLTS. La traslación de D7 (paso de 0,2 s) es la convencional: con 8–15,8 Hz equivale a 1,6–3,16 ciclos, que no son enteros. Opciones: (a) mantenerla como línea base clásica y justificarla con [7]; (b) reemplazarla por PLTS; (c) evaluar ambas. | D7, 4.7 |
| Q6 | **¿Hipótesis y variables?** El plan no las tiene; confirmar si la guía de la UNI las exige. | Estructura |

> **Nota sobre la traslación en el tiempo (D7):** al desplazar la ventana también cambia la fase
> de la respuesta SSVEP respecto al inicio del estímulo. Conviene acotar el desplazamiento máximo
> (p. ej. unos pocos ciclos o una fracción de la ventana) y citar su uso en la literatura SSVEP al
> redactar P06.

---

## C. Notas de los autores dentro del texto (marcadores `[[Pnn: ...]]`)

| ID | Sección | Nota literal | Qué hay que hacer |
|---|---|---|---|
| P00 | Portada | Nombre del asesor | Se deja pendiente por decisión D4. |
| P01 | 1.2 | Agregar fuente o calcular en base a los articulos | Sustentar los "10 - 45 min por sujeto por sesión" con la duración declarada de los protocolos de Benchmark y BETA, o con los artículos [11]–[14]. |

| P14 | 4.7 Evaluación OE2 | Completar las métricas adicionales de similitud estadística, temporal y espacial | **Por definir** (Q2b). |
| P15 | 4.7 Análisis estadístico | Confirmar la prueba estadística definitiva y el nivel de significancia | **Provisional: ANOVA de medidas repetidas** (como [16]). Falta el nivel de significancia (p. ej. 0,05) y la prueba *post hoc*. |
| P16 | 4.7 Herramientas | Especificar las bibliotecas, sus versiones y el hardware de cómputo (GPU) | Se completa al iniciar la implementación; alimenta 5.2. |

| P17 | 4.1 | Agregar la referencia metodológica IEEE que respalde la clasificación del tipo y del nivel de investigación | Usar el manual de metodología que exija o recomiende la UNI (p. ej. el texto de metodología del curso). No se ha citado ninguno para no inventar la fuente. |

Resueltos: P02, P04, P05, P06 y P07 (redactados en 1.2 con [1]–[10] el 29/11/2026; ver la sección F), P13 (ventana deslizante con paso de 0,2 s; BETA S1–S15 solo como prueba), P12 (filtro 5–100 Hz, notch de 50 Hz y z-score por canal), P03 (se eliminó la afirmación sobre las armónicas en FBCCA), P08 (D1: Transformers), P09 (ITR: Wolpaw et al. [19]), P10 (bloques: Benchmark [15] y BETA [16]) y P11 (ventana de 2 s).

---

## D. Secciones vacías (marcadores `[Redacción correspondiente a ...]`)

| Sección | Contenido esperado |
|---|---|
| 3.1 Densidad Espectral de potencia | Título suelto que **duplica** la viñeta PSD de "Análisis… en el dominio de la frecuencia". Decidir si se desarrolla (método de Welch, resolución espectral) o se elimina. |
| 3.1 Transformada corta de fourier | Igual que la anterior, pero para STFT. |
| 5.1 Cronograma | Diagrama de Gantt sobre las seis etapas de 4.8. |
| 5.2 Presupuesto | GPU o nube, licencias, horas-hombre y bibliografía. |
| 5.3 Financiamiento | Autofinanciado u otra fuente. |
| ANEXOS | Matriz de consistencia (si se exige), descripción de Benchmark y BETA, etc. |

---

## E. Erratas restantes (NO corregidas; requieren autorización)

| # | Ubicación | Texto actual | Observación |
|---|---|---|---|
| E7 | 1.2.1 | "yadav et al", "Riascos, et al", "Karikari, et al" | En IEEE: "Yadav *et al.* [13]", sin coma antes de *et al.* |
| E8 | 1.2.1 | "…[12]. Existe…" / "[13]. Menciona…" | El punto corta la oración: "…[12], existe…", "…[13] menciona…". |
| E9 | 1.2 | "Descripción. del Problema" (índice y título) | Sobra un punto. |
| E10 | Índice | "1.1 Diagnostico" | Sin tilde; en el cuerpo dice "Diagnóstico". |
| E12 | Título del Cap. I (PDF) | "PROBLEMА" | En el PDF la "А" es cirílica; ya se transcribió con "A" latina. |
| E14 | 1.2.2.1 | "adquisición ?" | Sobra el espacio antes del signo de cierre. |
| E15 | 3.2 | (no existen) | Faltan definiciones de TRCA, EEGNet, WaveNet, Transformer y aumento de datos. LDA y CCA están definidos, pero no se usan en el texto. |
| E16 | 1.1 | "electroencefalográficas(EEG)", "mediante  procesamiento" | Espaciado. |
| E17 | 3.1 | Sin citas | Todo el Cap. III necesita respaldo bibliográfico [n]. |

---

## F. Referencias (enlaces se mantienen por ahora)

> **Renumeración (28/11/2026):** al citar CRISP-ML(Q) en 4.3 como [7], Wolpaw et al. pasó de [7] a [8] y el sitio de Tsinghua de [8] a [9], para respetar el orden IEEE de primera aparición. **Segunda renumeración (29/11/2026):** al citar TRCA en 4.5 como [8], Wolpaw et al. pasó a [9] y el sitio de Tsinghua a [10]. La bitácora (sección G) conserva la numeración vigente en cada fecha. El auditor verifica ese orden automáticamente. **Tercera renumeración (29/11/2026):** al redactar P02 y P04–P07 en 1.2, que aparece antes de 1.2.1, se insertaron diez fuentes nuevas como [1]–[10] y las anteriores [1]–[10] pasaron a [11]–[20]. Las demás secciones de esta hoja ya usan la numeración nueva.

| Ref. | Enlace actual | Pendiente para la versión final |
|---|---|---|
| [1] | doi: 10.1109/TNSRE.2024.3404432 | SSVEP-DAN (Chen *et al.*, 2024). Respalda que el CCA es un método sin entrenamiento. Solo resumen e introducción; fuente secundaria para CCA: conviene añadir el artículo original del CCA. |
| [2] | doi: 10.3390/app12168274 | Wu *et al.*, 2022 (FBCCA sin datos de entrenamiento). Solo resumen; añadir el original de FBCCA (Chen *et al.*, 2015). |
| [3] | doi: 10.1088/1741-2552/ab6a67 | Ravi *et al.*, 2020 (CNN dependiente e independiente del usuario). Cifras tomadas del resumen (conjunto 1, ventana de 1 s); verificar con el PDF. |
| [4] | doi: 10.1016/j.neunet.2023.04.045 | SSVEPformer (Chen *et al.*, 2023). Verificado con el resumen del preprint. |
| [5] | doi: 10.1109/ACCESS.2024.3442235 | Wahab *et al.*, 2024. Solo resumen; IEEE usa *et al.* por tener 8 autores. |
| [6] | doi: 10.1016/j.jneumeth.2020.108885 | Lashgari *et al.*, 2020 (revisión de aumento de datos en EEG). Verificado con el resumen. |
| [7] | doi: 10.1109/TNSRE.2023.3323351 | Mai *et al.*, 2023 (PLTS). Verificado con el resumen; ver Q15. |
| [8] | doi: 10.53375/ijecer.2023.370 | Figueiredo *et al.*, 2023 (GAN para SSVEP). Verificado con el resumen. |
| [9] | doi: 10.24425/mms.2026.3052 | Wiszniewski *et al.*, 2026 (GAN frente a difusión). Solo resumen; verificar volumen y páginas. |
| [10] | doi: 10.1109/LRA.2021.3056355 | Bird *et al.*, 2021 (GPT-2 para EEG sintético). Verificado con el resumen. |
| [11] | esann.org/…/ES2024-4.pdf | Formato IEEE completo (autores, título, ESANN 2024, páginas). |
| [12] | sci-net.xyz/10.1007/s12551-023-01138-6 | Enlace oficial `https://doi.org/10.1007/s12551-023-01138-6` y formato IEEE. |
| [13] | sci-net.xyz/10.1007/s11042-023-15653-x | Enlace oficial `https://doi.org/10.1007/s11042-023-15653-x` y formato IEEE. |
| [14] | ieeexplore-ieee-org.uni.lookproxy.com/… | Enlace oficial `https://ieeexplore.ieee.org/document/9385317` y formato IEEE. |
| [15] | doi: 10.1109/TNSRE.2016.2627556 | Benchmark (Wang et al., 2017). Datos tomados de la lista de referencias de [16]; **el artículo original no está en `Papers/`**: verificar el número de fascículo. |
| [16] | doi: 10.3389/fnins.2020.00627 | BETA (Liu et al., 2020). **Verificado con el PDF** en `Papers/fnins-14-00627.pdf`. |
| [17] | doi: 10.3390/make3020020 | CRISP-ML(Q) (Studer et al., 2021), citado en 4.3. Metadatos reutilizados de la tesis SipánGPT de este repositorio (TESIS.md, verificada en su Hito 21). |
| [18] | doi: 10.1109/TBME.2017.2694818 | TRCA (Nakanishi et al., 2018). Datos tomados de la lista de referencias de [16]; el artículo original no está en `Papers/`: verificar el número de fascículo. |
| [19] | doi: 10.1016/S1388-2457(02)00057-3 | Fórmula del ITR (Wolpaw et al., 2002). Datos tomados de la lista de referencias de [16]; verificar el número de fascículo. |
| [20] | bci.med.tsinghua.edu.cn/download.html | Sitio de descarga (verificado el 28/11/2026, HTTP 200). Respalda los datos del Readme de Benchmark citados en 4.6. |
| - | - | Solo hay 4 antecedentes; ampliar 1.2.1. Faltan los originales de CCA, FBCCA (Chen *et al.*, 2015), EEGNet (Lawhern *et al.*, 2018) y WaveNet, y una fuente que use WaveNet como clasificador SSVEP: EEGNet y WaveNet se mencionan en 1.2 sin cita. |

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
| 28/11/2026 | 4.5 | Sección vacía | Redacción nueva autorizada: diseño experimental (3 condiciones × 4 clasificadores × 2 bases), LOSO entre sujetos, prevención de filtración, FBCCA como línea base, exactitud ± DE e ITR, y escasez (P09, P10 pendientes) |
| 28/11/2026 | 4.5 | "variando la cantidad de datos reales disponibles para el entrenamiento [[P10…]]" | "variando el número de bloques de registro utilizados de cada sujeto de entrenamiento… El sujeto de prueba se evalúa siempre con la totalidad de sus bloques [[P10…]]" (eje A) |
| 28/11/2026 | 4.5 | "validación cruzada dejando un sujeto fuera (*leave-one-subject-out*, LOSO)…" | "validación cruzada dejando un grupo de sujetos fuera (*leave-one-group-out*)… cinco grupos disjuntos…" |
| 28/11/2026 | 4.5 | P10 sobre niveles, r y semillas | Niveles 1–6 (Benchmark) y 1–4 (BETA), proporción 1:1, tres semillas promediadas por sujeto; el nuevo P10 solo pide verificar el número de bloques y citar las bases |
| 28/11/2026 | 4.5 | (sin texto) | Nuevo párrafo: en BETA todas las ventanas se recortan a la duración del ensayo más corto (P11) |
| 28/11/2026 | 4.4 | "Benchmark y BETA" | "Benchmark [5] y BETA [6]" |
| 28/11/2026 | 4.5 | Párrafo de recorte solo para BETA con P11 | Ventanas de 2 s en ambas bases, con las duraciones de BETA (2 s y 3 s) [6] y de Benchmark (5 s) [5] |
| 28/11/2026 | 4.5 | [[P09…]] y [[P10…]] | Citas [7] (ITR), [5] y [6] (bloques por base) |
| 28/11/2026 | Referencias | [1]–[4] | Se añaden [5] Benchmark, [6] BETA y [7] Wolpaw et al. en formato IEEE |
| 28/11/2026 | 3.1 | (sin texto) | Nuevo párrafo tras "Sistema Internacional 10-20": 64 canales [5], [6]; BETA en 10-10 [6]; adaptación al 10-20 |
| 28/11/2026 | 4.4 | "de la Universidad de Tsinghua" | "publicadas por el laboratorio BCI de la Universidad de Tsinghua" |
| 28/11/2026 | 4.5 | "una misma duración de 2 s, correspondiente…" | "una misma duración de 2 s contados desde el inicio del estímulo, correspondiente…" |
| 28/11/2026 | 3.1 | "…se adaptarán a las posiciones del sistema 10-20." | Se añade: "Para ello, se emplearán únicamente los canales de la región parieto-occipital que son comunes a ambos sistemas: P3, Pz, P4, O1, Oz y O2." |
| 28/11/2026 | 4.6 | Sección vacía | Redacción nueva: análisis documental, archivos de Benchmark y BETA [5], [6], [8], verificación de integridad y registro de resultados |
| 28/11/2026 | 4.7 | Sección vacía | Redacción nueva: preprocesamiento, aumento 1:1, generador condicionado, evaluación OE2 (PSD, SNR [6]), clasificación, exactitud e ITR [7], análisis estadístico y herramientas (P12–P16 pendientes) |
| 28/11/2026 | Referencias | [1]–[7] | Se añade [8] (sitio de descarga de Tsinghua) |
| 28/11/2026 | 4.7 | [[P12…]] (filtrado y normalización) | Pasa-banda de 5 a 100 Hz, notch de 50 Hz [6], [8] y z-score por canal |
| 28/11/2026 | 4.7 | "…0,55 s, valor empleado en [6]." | Se aplica a ambas bases, ya que [6] lo adopta siguiendo estudios previos, entre ellos Benchmark [5] |
| 28/11/2026 | 4.7 | "pruebas estadísticas para muestras relacionadas [[P15…]]" | "ANOVA de medidas repetidas [[P15: Confirmar la prueba estadística definitiva…]]" |
| 28/11/2026 | 4.7 | "una copia mediante traslación en el tiempo… [[P13: Definir el desplazamiento máximo…]]" | Segmentación por ventana deslizante dentro del estímulo; una ventana elegida al azar por ensayo real (1:1); P13 reformulado |
| 28/11/2026 | 4.7 | "cada canal se normalizará mediante z-score…" | "cada canal de cada ensayo… calculados sobre la propia ventana…" |
| 28/11/2026 | 4.5 | (sin texto) | Nuevo párrafo: BETA S1–S15 no se entrenan; los 5 grupos se forman con S16–S70 y S1–S15 se evalúan en cada iteración |
| 28/11/2026 | 4.7 | "…un paso fijo… [[P13…]]" | Paso de 0,2 s (50 muestras): 15 ventanas en Benchmark y 5 en BETA S16–S70; S1–S15 no se aumentan |
| 28/11/2026 | 4.1–4.3 | Secciones vacías | Redacción nueva: tipo aplicada y cuantitativa (P17), nivel explicativo, método experimental computacional y correspondencia de 4.8 con CRISP-ML(Q) [7] |
| 28/11/2026 | Referencias | [7] Wolpaw, [8] sitio | Se inserta [7] Studer et al.; Wolpaw pasa a [8] y el sitio de Tsinghua a [9] |
| 29/11/2026 | 1.2.3.2 | "Clasificadores en base a PSD, TRCA y redes… como  FBCCA." | "Clasificadores en base a PSD y redes… como  FBCCA y TRCA." |
| 29/11/2026 | 4.2 | "…con los de la línea base FBCCA." | "…con los de los métodos de referencia FBCCA y TRCA." |
| 29/11/2026 | 4.5 | "…basados en PSD, TRCA, EEGNet y WaveNet…" | Sin TRCA; nuevo párrafo de TRCA como segunda referencia dentro de sujeto [6], [8] |
| 29/11/2026 | 4.7 | "…basados en PSD, TRCA, EEGNet y WaveNet…" | Sin TRCA; se añade su evaluación dentro de sujeto |
| 29/11/2026 | Referencias | [8] Wolpaw, [9] sitio | Se inserta [8] Nakanishi et al.; Wolpaw pasa a [9] y el sitio a [10] |

---
| 29/11/2026 | 1.2 | "como el FBCCA [[P02…]]" | "como el análisis de correlación canónica (CCA) [1] y su extensión con banco de filtros, el FBCCA [2]" |
| 29/11/2026 | 1.2 | "(EEGNet, WaveNet, [[P04…]] )" | "(EEGNet, WaveNet, redes convolucionales con entrada espectral [3] y SSVEPformer, basado en Transformers [4])" |
| 29/11/2026 | 1.2 | [[P05…]] | Caída entre sujetos: Ravi *et al.* [3] (92,5% frente a 81,6%) y Wahab *et al.* [5] |
| 29/11/2026 | 1.2 | [[P06…]] | Aumento clásico según Lashgari *et al.* [6] y problema de fase de la traslación en SSVEP con PLTS de Mai *et al.* [7] |
| 29/11/2026 | 1.2 | [[P07…]] | IA generativa: GAN en SSVEP [8], GAN frente a difusión [9] y GPT-2 para EEG [10] |
| 29/11/2026 | Referencias | [1]–[10] | Se insertan diez fuentes nuevas como [1]–[10]; las anteriores pasan a [11]–[20] |

## H. Qué se tiene que hacer (orden sugerido)

1. Cuando se definan, cerrar P14 (métricas de generación) y P15 (prueba estadística definitiva) en 4.7.
2. Conseguir los PDF de [11]–[14] y de las fuentes de Benchmark, BETA, FBCCA, TRCA, EEGNet y WaveNet en la carpeta de evidencias.
3. Cerrar P01, P02 y P04–P07 en 1.2 con citas IEEE.
4. Cerrar P17 (referencia metodológica de 4.1–4.2).
5. Completar el Cap. III con citas y definiciones (E15, E17); decidir qué hacer con los títulos duplicados de PSD y STFT.
6. Cap. V: cronograma, presupuesto y financiamiento.
7. Erratas E7–E16 cuando se autoricen; enlaces oficiales y formato IEEE de las referencias (sección F).
8. Después de cada cambio: `python scripts/build_plan_tesis_docx.py`, luego `python scripts/audit_style_grammar.py --perfil plan_eeg`, y un commit.

---

## I. Propuesta para los niveles de escasez (OE4, Q3, P10)

**Objetivo:** OE4 busca saber *cuánto* ayuda el aumento según la cantidad de datos reales. La
hipótesis habitual en la literatura es que el beneficio es mayor cuando hay pocos datos reales y
disminuye cuando hay muchos. Para mostrarlo se necesita una **curva de aprendizaje**: exactitud (e
ITR) frente a la cantidad de datos reales, con una curva por condición (sin aumento, traslación y
Transformer) y FBCCA como línea horizontal de referencia.

**Datos de partida (verificados el 28/11/2026 con el Readme de Benchmark y el PDF de BETA [16]):**

| Base | Sujetos | Objetivos | Bloques por sujeto | Duración del estímulo |
|---|---|---|---|---|
| Benchmark | 35 | 40 (8–15,8 Hz) | 6 | 5 s |
| BETA | 70 | 40 (8–15,8 Hz) | 4 | 2 s (S1–S15) y 3 s (S16–S70) |

Cada bloque contiene un ensayo por objetivo; por tanto, un bloque equivale a 40 ensayos por sujeto.

**Hay tres ejes posibles para reducir los datos reales.** Se recomienda elegir uno principal:

| Eje | Cómo se reduce | Qué representa en la práctica | Ejemplo de niveles |
|---|---|---|---|
| A. Bloques por sujeto de entrenamiento | Se usan solo *b* bloques de cada sujeto de entrenamiento | Sesiones de calibración más cortas (menos minutos por sujeto) | Benchmark: b = 1, 2, 3, 5; BETA: b = 1, 2, 3 |
| B. Número de sujetos de entrenamiento | Se usan solo *n* sujetos (elegidos al azar) en lugar de todos | Laboratorios con pocos voluntarios | n = 5, 10, 20, todos − 1 |
| C. Combinado (A × B) | Rejilla de bloques × sujetos | Análisis completo, pero muy costoso | 3 × 4 = 12 configuraciones |

- **El eje A** conecta directamente con el problema del plan (1.2: "10 - 45 min por sujeto por
  sesión") y es la opción más defendible. Con LOSO, en cada iteración se recortan los bloques de
  los sujetos de entrenamiento y se prueba con **todos** los bloques del sujeto excluido.
- **El eje B** conecta con la dificultad de reclutar participantes y con la *BCI illiteracy*.
- Los niveles con subconjuntos aleatorios (qué bloques o qué sujetos) deben **repetirse con varias
  semillas** (p. ej. 3–5) para que la desviación estándar refleje la variabilidad del muestreo.

**Proporción de señales añadidas.** Además del nivel de escasez, hay que fijar cuántas señales
aumentadas se añaden por cada señal real (*r*). Lo recomendable es usar el **mismo *r*** para la
traslación y para el Transformer, de modo que la comparación sea justa: p. ej. r = 1 (duplicar)
como valor principal y r = 0,5, 2 y 5 como análisis de sensibilidad.

**Costo computacional (relacionado con Q7).** Por ejemplo, con el eje A y LOSO: (35 + 70)
iteraciones × 4 niveles = 420 entrenamientos del generador, más los clasificadores de cada
condición. Si resulta inviable, se puede usar una validación cruzada de 5 grupos de sujetos:
(5 + 5) × 4 = 40 entrenamientos del generador. Este dato también alimenta 5.2 (presupuesto de GPU).

**Decisión final (28/11/2026):** eje A con todos los niveles (Benchmark 1–6 y BETA 1–4 bloques),
r = 1, 3 semillas por nivel y validación cruzada de 5 grupos de sujetos. Todo está redactado en 4.5.

**Costo estimado del generador:** 5 grupos × (6 + 4) niveles × 3 semillas = **150 entrenamientos**
del Transformer (también el nivel completo lleva 3 semillas, porque las semillas cambian la
inicialización y el muestreo del generador). A esto se suman los entrenamientos
del clasificador PSD, EEGNet y WaveNet en cada combinación × 3 condiciones. TRCA se calibra una vez por sujeto (dentro de sujeto) y FBCCA no se
entrena. Este dato alimenta 5.2 (presupuesto de GPU).

**Semillas:** con *b* bloques de un total de *B* hay varias combinaciones posibles (en Benchmark,
2 de 6 bloques admite 15). Cada semilla fija qué bloques se conservan, la inicialización de las redes
y el muestreo del generador. Primero se promedian las semillas de cada sujeto y después se calcula la
media ± DE entre sujetos. El nivel completo (todos los bloques) tiene una sola combinación. Las
semillas multiplican el costo: 420 entrenamientos × 3 semillas = 1260 con LOSO.
