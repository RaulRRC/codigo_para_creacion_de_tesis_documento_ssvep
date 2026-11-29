<!--
  PLAN_TESIS.md: transcripción literal (palabra por palabra) de "PLAN DE TESIS V1.pdf".
  Solo se aplican las correcciones autorizadas por los autores (ver bitácora en PREGUNTAS_Y_PENDIENTES.md).
  Citación: IEEE numérica [n]. Formato: A4, Times New Roman 12, interlineado 1,5.
  Fuente única de verdad del plan. El .docx se regenera con:
      python scripts/build_plan_tesis_docx.py
  Convenciones de relleno (NO alteran el texto original):
    [[Pnn: ...]]                      Nota/pregunta de los autores tal como aparece en el PDF (en negrita).
                                      Para rellenar: reemplazar el marcador completo por la redacción final.
    [Redacción correspondiente a X]   Sección vacía en el PDF. Reemplazar por la redacción final.
  Ver PREGUNTAS_Y_PENDIENTES.md para el detalle de cada marcador.
-->

::: portada
UNIVERSIDAD NACIONAL DE INGENIERÍA
PLAN DE TESIS
UNIDAD DE POSGRADO FACULTAD DE INGENIERÍA INDUSTRIAL Y SISTEMAS ESCUELA DE POSGRADO
{{LOGO}}
PLAN DE TESIS
*“Aumento de datos EEG mediante modelos generativos basados en Transformers para mejorar la clasificación en BCI basadas en SSVEP ante la escasez de muestras de entrenamiento”*
ELABORADA POR :
Raul Ricardo Rivera Castillo
Kewin Rougelly Cuadros Claro
Jhan Gomez
Asesor: [[P00: Nombre del asesor]]
LIMA, PERU
2026
:::

::: indice
CAPITULO I. PLANTEAMIENTO DEL PROBLEMA.
1.1 Diagnostico
1.2 Identificación y Descripción. del Problema de Estudio.
1.2.1 Antecedentes Bibliográficos.
1.2.2 Formulación del Problema.
1.2.2.1 Formulación del Problema General
1.2.2.2 Formulación de los Problemas Específicos
1.2.3 Justificación y Alcances.
1.2.3.1 Justificación
1.2.3.2 Alcances
CAPÍTULO II. OBJETIVOS
2.1 Objetivo General.
2.2 Objetivos Específicos.
CAPÍTULO III. MARCO TEÓRICO
3.1 Bases Teóricas.
3.2 Definición de Términos
CAPÍTULO IV. METODOLOGÍA
4.1 Tipo de Investigación
4.2 Nivel de Investigación
4.3 Métodos de Trabajo.
4.4 Población y Muestra (cuando corresponda / si aplica).
4.5 Tipo de Diseño.
4.6 Técnicas e Instrumentos de Recolección de Datos.
4.7 Técnicas e Instrumentos de Análisis y Procesamiento de Datos.
4.8 Etapas de Intervención del Estudio
CAPÍTULO V. ADMINISTRACIÓN DEL PLAN DE TESIS
5.1 Cronograma.
5.2 Presupuesto.
5.3 Financiamiento.
REFERENCIAS
ANEXOS
:::

# CAPÍTULO I. PLANTEAMIENTO DEL PROBLEMA.

## 1.1 Diagnóstico

Las interfaces cerebro-computadora (Brain-Computer Interfaces, BCI) permiten crear una comunicación entre la actividad cerebral y dispositivos externos mediante  procesamiento de señales electroencefalográficas(EEG). Entre los diferentes paradigmas utilizados para implementar estas interfaces se encuentran los potenciales evocados visuales de estado estable (SSVEP), los cuales se producen cuando una persona observa estímulos visuales que parpadean a frecuencias específicas, generando respuestas cerebrales que pueden ser identificadas y clasificadas mediante técnicas de procesamiento de señales y aprendizaje automático.

El desarrollo de sistemas BCI basados en SSVEP requiere disponer de conjuntos de señales EEG que permitan entrenar y evaluar los modelos de clasificación. Sin embargo, la adquisición de estos registros implica realizar sesiones experimentales con participantes, preparar los equipos de medición y recopilar suficientes ensayos para obtener información representativa de las respuestas cerebrales. Este procedimiento demanda tiempo y recursos, además de estar condicionado por la variabilidad de las señales entre participantes y sesiones experimentales.

## 1.2 Identificación y Descripción. del Problema de Estudio.

La adquisición de señales EEG para entrenar modelos de clasificación SSVEP requiere sesiones experimentales con voluntarios, lo que demanda tiempo y recursos. Actualmente un investigador dedica una cantidad de tiempo de entre 10 - 45 [[P01: Agregar fuente o calcular en base a los articulos]] min por sujeto por sesión para la adquisición de datos. Esto ocasiona que la cantidad de datos disponibles sea limitada y el desempeño de los clasificadores sea atado al acceso de recursos del laboratorio para la búsqueda de participantes. Debido a esto, esfuerzos para el diseño de clasificadores ajenos al uso de datos de entrenamiento han sido desarrollados y  acogidos por el estado del arte como el análisis de correlación canónica (CCA) [1] y su extensión con banco de filtros, el FBCCA [2]. Sin embargo estos limitan el uso de frecuencias para el paradigma SSVEP a un rango determinado por el investigador que puede o no ser restrictivo para la aplicación de uso de la interfaz. Por otro lado, recientemente se ha empezado a dar uso de clasificadores en base a deep learning (EEGNet, WaveNet, redes convolucionales con entrada espectral [3] y SSVEPformer, basado en Transformers [4]) que se caracterizan por proponer una arquitectura de modelo que sea capaz de aprovechar las características temporales del SSVEP. Sin embargo son propensos a ser dependientes y exclusivos al grupo de sujetos de los cuales los datos fueron extraídos. Ravi *et al.* [3] reportan que una red convolucional entrenada con datos del propio usuario alcanzó una exactitud media de 92,5% frente a 81,6% al entrenarse con datos de otros usuarios, con ventanas de 1 s. Wahab *et al.* [5] observan la misma caída al pasar del escenario dependiente del sujeto (93% y 95,3%) al independiente (79% y 92,33%) en dos bases de datos públicas. Esto deja una brecha entre la capacidad de generalización disponible por el modelo y la cantidad de datos existentes. Para compensar la escasez de datos se ha recurrido al aumento de datos clásico. En su revisión sobre aprendizaje profundo aplicado a EEG, Lashgari *et al.* [6] agrupan técnicas como la adición de ruido, las ventanas deslizantes, el muestreo, la transformada de Fourier y la recombinación de segmentos, entre las cuales la adición de ruido y las ventanas deslizantes aportaron la mayor ganancia de exactitud. No obstante, en SSVEP la traslación en el tiempo convencional no mejora el desempeño ante datos limitados, porque rompe la sincronía de fase que deben mantener las muestras de entrenamiento. Para resolverlo, Mai *et al.* [7] proponen una traslación con fase fija (*phase-locked time-shift*, PLTS) que, con un solo bloque de calibración prolongado levemente (de 48 s a 51,5 s), elevó la tasa de transferencia de información (ITR) de 40,88 a 122,61 bits/min en la base BETA. Una alternativa es la IA generativa, que sintetiza señales EEG nuevas en lugar de transformar las existentes. En SSVEP, Figueiredo *et al.* [8] reemplazaron hasta el 30% de los datos reales por señales generadas con redes generativas adversarias (GAN) sin pérdida de desempeño con dos estímulos visuales, aunque con reducciones de entre 7% y 10,3% con cuatro estímulos. Wiszniewski *et al.* [9] compararon las GAN con modelos de difusión y obtuvieron con estos últimos señales SSVEP sintéticas de mayor fidelidad en los dominios del tiempo y de la frecuencia. Por su parte, Bird *et al.* [10] mostraron que modelos Transformer generativos (GPT-2) pueden sintetizar señales EEG que mejoran la clasificación de datos reales, incluso en sujetos no observados durante el entrenamiento. Debido a esto, se requiere un método que pueda mejorar la generalización de los modelos mediante aumento de datos sintéticos frente técnicas de aumentos de datos clásicos.

### 1.2.1 Antecedentes Bibliográficos.

Según Riascos, et al [11] y Karikari, et al [12]. Existe la necesidad de trabajar con modelos de machine learning que puedan aprender de data pequeña. Usualmente experimentos de BCI y aplicaciones se limitan a sólo recolectar unas pocas muestras de datos para el entrenamiento de modelos. Asimismo la calibración resultante es tediosa y consume tiempo para el usuario.

Asimismo, yadav et al [13]. Menciona que existe otro factor que afecta a los investigadores de BCI, la *BCI illiteracy* de los usuarios. Se menciona que dentro del 15 al 30% de personas no son capaces de producir señales EEG suficientemente robustas para ser útiles en un sistema BCI. Esto, nuevamente, introduce tiempos largos para la adquisición nuevos datos experimentales.

Por otro lado, esfuerzos recientes en la síntesis de paradigmas similares [14], muestran avances prometedores al ofrecer un método de aumento de datos en base a redes generativas adversarias. Aunque con resultados mixtos en la comparación de desempeño dependiente de cada participante e independiente.

### 1.2.2 Formulación del Problema.

El desarrollo de interfaces cerebro-computadora (BCI) basadas en el paradigma de Potenciales Evocados Visuales de Estado Estable (SSVEP) presenta tiempos de adquisición de datos prolongados que afectan el desempeño final de las interfaces en su clasificación de señales.

#### 1.2.2.1 Formulación del Problema General

¿Cómo mejorar el desempeño de las BCI basadas en SSVEP ante la escasez de datos de entrenamiento derivada de los largos tiempos de adquisición ?

#### 1.2.2.2 Formulación de los Problemas Específicos

¿Cómo diseñar e implementar un modelo generativo basado en Transformers capaz de sintetizar señales EEG correspondientes al paradigma SSVEP a partir de registros reales?

¿En qué medida las señales EEG sintéticas generadas conservan las características estadísticas, temporales, espectrales y, cuando corresponda, espaciales de las señales EEG reales?

¿Qué diferencias existen en el desempeño de los clasificadores SSVEP al utilizar conjuntos de entrenamiento sin aumento de datos, con métodos de aumento tradicionales y con señales sintéticas generadas mediante Transformers?

¿Cómo varía el desempeño de los clasificadores SSVEP al incorporar señales sintéticas cuando se dispone de diferentes cantidades de datos EEG reales para el entrenamiento?

### 1.2.3 Justificación y Alcances.

#### 1.2.3.1 Justificación

La investigación propone desarrollar un modelo generativo basado en Transformers aplicado a la síntesis de señales EEG correspondientes al paradigma SSVEP. El desarrollo permitirá explorar una arquitectura de inteligencia artificial orientada a modelar características temporales y potencialmente espaciales de las señales cerebrales, generando muestras sintéticas que puedan complementar los registros originales.

El estudio permitirá analizar la capacidad de los modelos generativos basados en Transformers para reproducir características relevantes de señales EEG y determinar su utilidad como estrategia de aumento de datos.

La generación de señales EEG sintéticas podría contribuir a reducir la dependencia exclusiva de nuevas sesiones de adquisición experimental durante el entrenamiento de clasificadores SSVEP.

#### 1.2.3.2 Alcances

Se aborda el uso de bases de datos de acceso libre para la síntesis de señales EEG caracterizadas exclusivamente por el paradigma SSVEP para modelos de clasificación en base a datos de entrenamiento. Esto incluye el tipo de tratamiento que las señales van a ser expuestos, métodos de preprocesamiento de señales en tiempo y frecuencia, los clasificadores de frecuencia tales como: Clasificadores en base a PSD y redes neuronales profundas como EEGNet y WaveNet. Comparados en referencia al uso de métodos adoptados por el estado del arte como  FBCCA y TRCA.

No se abordará la adquisición de nuevos datos de entrenamiento. Como delimitación preliminar, no se plantea desarrollar un sistema BCI clínico completo ni validar una aplicación médica. Tampoco se asumirá que la generación sintética permite reemplazar íntegramente la adquisición de señales reales. Estos límites deberán ajustarse al alcance definitivo de la tesis.

# CAPÍTULO II. OBJETIVOS

## 2.1 Objetivo General.

Desarrollar y evaluar un modelo basado en Transformers para generar señales EEG sintéticas y analizar su utilidad como aumento de datos en la clasificación SSVEP.

## 2.2 Objetivos Específicos.

- **OE1:** diseñar e implementar un modelo generativo basado en Transformers para sintetizar señales EEG del paradigma SSVEP.
- **OE2:** evaluar la similitud entre señales sintéticas y reales mediante características estadísticas, temporales, espectrales y, cuando corresponda, espaciales.
- **OE3:** comparar el desempeño de clasificadores SSVEP sin aumento, con aumento tradicional y con señales sintéticas del modelo propuesto.
- **OE4:** analizar cómo varía el desempeño al incorporar señales sintéticas cuando la cantidad de datos reales es limitada.

# CAPÍTULO III. MARCO TEÓRICO

## 3.1 Bases Teóricas.

**Interfaces cerebro-computadora (BCI)**

Las interfaces cerebro-computadora (Brain-Computer Interfaces, BCI) son sistemas que permiten establecer una comunicación directa entre la actividad cerebral y dispositivos externos, sin requerir necesariamente la intervención de los mecanismos motores convencionales. Para ello, estos sistemas utilizan técnicas de adquisición y procesamiento de señales cerebrales, permitiendo identificar patrones asociados a determinadas actividades o respuestas neuronales.

**Señales electroencefalográficas (EEG)**

La electroencefalografía permite registrar la actividad eléctrica cerebral mediante electrodos distribuidos sobre el cuero cabelludo. Las señales obtenidas presentan características temporales y espectrales que permiten analizar diferentes patrones de actividad neuronal.

Las señales EEG presentan una naturaleza no estacionaria y pueden variar considerablemente entre individuos y sesiones de adquisición. Asimismo, pueden verse afectadas por artefactos fisiológicos y ambientales, como movimientos oculares, actividad muscular e interferencias eléctricas.

**Preprocesamiento de señales EEG**

- **Selección de canales:** identificación de electrodos relevantes para el registro de respuestas SSVEP, considerando principalmente las regiones occipitales y parietales.
- **Filtrado pasa-banda:** reducción de componentes frecuenciales que no resultan relevantes para el análisis.
- **Filtrado notch:** atenuación de interferencias eléctricas asociadas a la frecuencia de alimentación.
- **Segmentación temporal:** división de las señales continuas en ventanas correspondientes a los ensayos experimentales.
- **Normalización:** transformación de los valores de las señales para facilitar el entrenamiento del modelo generativo.

**Análisis de señales EEG en el dominio de la frecuencia**

- **Densidad Espectral de Potencia (PSD):** permite analizar cómo se distribuye la potencia de una señal EEG en las distintas frecuencias.
- **Transformada de Fourier de Tiempo Corto (STFT):** permite analizar la variación del contenido frecuencial de una señal a lo largo del tiempo.

**Sistema Internacional 10-20**

Es un sistema estandarizado para ubicar los electrodos sobre el cuero cabelludo durante el registro de señales EEG. Permite establecer posiciones reproducibles de los electrodos en función de las distancias entre referencias anatómicas de la cabeza. Es importante para identificar los canales cerebrales utilizados en la adquisición y análisis de señales SSVEP.

Las bases de datos empleadas en esta investigación contienen registros de 64 canales [15], [16]. En particular, BETA se registró según el sistema internacional 10-10 [16], que amplía el sistema 10-20 con posiciones intermedias entre los electrodos. En la presente investigación, los canales de dichas bases se adaptarán a las posiciones del sistema 10-20. Para ello, se emplearán únicamente los canales de la región parieto-occipital que son comunes a ambos sistemas: P3, Pz, P4, O1, Oz y O2.

**Densidad Espectral de potencia**

[Redacción correspondiente a 3.1 Bases Teóricas – Densidad Espectral de potencia]

**Transformada corta de fourier**

[Redacción correspondiente a 3.1 Bases Teóricas – Transformada corta de fourier]

## 3.2 Definición de Términos

**1. SSVEP (Steady-State Visual Evoked Potentials – Potenciales Evocados Visuales de Estado Estable):** Son respuestas eléctricas del cerebro que se producen cuando una persona observa un estímulo visual que parpadea a una frecuencia constante.

**2. LDA (Linear Discriminant Analysis – Análisis Discriminante Lineal):** Es un método de clasificación supervisada que busca encontrar una combinación lineal de características que permita separar diferentes clases de datos.

**3. CCA (Canonical Correlation Analysis – Análisis de Correlación Canónica):** Es un método estadístico que permite medir la relación entre dos conjuntos de variables mediante la identificación de combinaciones lineales que maximizan su correlación.

**4. FBCCA (Filter Bank Canonical Correlation Analysis – Análisis de Correlación Canónica mediante Banco de Filtros):** Es una extensión del método CCA que emplea un conjunto de filtros pasa-banda para analizar diferentes rangos de frecuencia de las señales EEG. Cada banda permite evaluar componentes fundamentales y armónicos de las respuestas SSVEP. Posteriormente, los resultados de las diferentes bandas se combinan para mejorar la identificación de la frecuencia de estimulación visual.

**5. STFT (Short-Time Fourier Transform – Transformada de Fourier de Tiempo Corto):** Es una técnica de análisis tiempo-frecuencia que permite estudiar cómo varía el contenido frecuencial de una señal a lo largo del tiempo. Para ello, divide la señal en segmentos temporales mediante una ventana y calcula la transformada de Fourier en cada segmento.

**6. PSD (Power Spectral Density – Densidad Espectral de Potencia):** Es una representación que describe cómo se distribuye la potencia de una señal en función de la frecuencia. En el análisis de señales EEG, permite identificar las frecuencias que concentran mayor potencia, así como los picos espectrales asociados a la frecuencia fundamental de estimulación SSVEP y sus armónicos. Se utiliza tanto para caracterizar las señales como para evaluar las propiedades espectrales de las señales sintéticas generadas.

# CAPÍTULO IV. METODOLOGÍA

## 4.1 Tipo de Investigación

La investigación es de tipo aplicada, ya que utiliza conocimientos existentes sobre modelos generativos basados en Transformers y sobre clasificación de señales SSVEP para atender un problema práctico concreto: la escasez de datos de entrenamiento en las BCI basadas en SSVEP. Asimismo, presenta un enfoque cuantitativo, puesto que sus resultados se expresan mediante métricas numéricas (exactitud, ITR, PSD y SNR) que se comparan estadísticamente entre condiciones experimentales [[P17: Agregar la referencia metodológica IEEE que respalde la clasificación del tipo y del nivel de investigación]].

## 4.2 Nivel de Investigación

La investigación es de nivel explicativo, dado que busca determinar el efecto que produce la estrategia de aumento de datos (variable independiente) sobre el desempeño de los clasificadores SSVEP (variable dependiente), con distintas cantidades de datos reales de entrenamiento. Para ello, se manipulan deliberadamente las condiciones experimentales descritas en 4.5 y sus resultados se contrastan con los de la condición sin aumento y con los de los métodos de referencia FBCCA y TRCA.

## 4.3 Métodos de Trabajo.

El estudio emplea el método experimental en un entorno computacional. Las condiciones de aumento de datos se manipulan de forma controlada sobre las mismas señales, los mismos clasificadores y el mismo protocolo de validación, de modo que las diferencias de desempeño puedan atribuirse a la estrategia de aumento.

Como marco de proceso se adopta el modelo CRISP-ML(Q) (*Cross-Industry Standard Process for Machine Learning with Quality Assurance*) [17], que organiza el desarrollo de soluciones de aprendizaje automático en fases sucesivas con verificación de calidad al cierre de cada una. Las seis etapas de intervención descritas en 4.8 se corresponden con dicho modelo de la siguiente manera:

- **Comprensión del problema y de los datos:** fase de comprensión del negocio y de los datos.
- **Preparación de datos:** fase de preparación de datos.
- **Diseño y entrenamiento:** fase de ingeniería del modelo.
- **Evaluación de calidad y evaluación experimental:** fase de evaluación del modelo.
- **Análisis y cierre:** síntesis de resultados y documentación del estudio.

Las fases de despliegue y de monitoreo y mantenimiento de CRISP-ML(Q) no se aplican, puesto que el estudio no contempla la implementación de un sistema BCI en operación.

## 4.4 Población y Muestra (cuando corresponda / si aplica).

La investigación utilizará registros de señales EEG procedentes de bases de datos de acceso abierto correspondientes al paradigma SSVEP.

Por su naturaleza, el estudio no contempla la captación directa de participantes ni la adquisición experimental de nuevas señales EEG. La unidad de análisis estará constituida por los registros y segmentos de señales EEG disponibles en las bases de datos seleccionadas.

Se utilizarán ambas bases de datos, Benchmark [15] y BETA [16], publicadas por el laboratorio BCI de la Universidad de Tsinghua.

La muestra estará conformada por los segmentos de señales EEG seleccionados de dichas bases de datos, considerando los participantes, canales, frecuencias de estímulo y ensayos disponibles.

## 4.5 Tipo de Diseño.

La investigación adopta un diseño experimental computacional, en el que se manipula la estrategia de aumento de datos aplicada al conjunto de entrenamiento y se mide su efecto sobre el desempeño de los clasificadores SSVEP. Se contrastan tres condiciones experimentales:

- **Sin aumento:** los clasificadores se entrenan únicamente con señales EEG reales.
- **Aumento tradicional:** las señales reales de entrenamiento se complementan con copias obtenidas mediante traslación en el tiempo.
- **Aumento generativo:** las señales reales de entrenamiento se complementan con señales sintéticas producidas por el modelo generativo basado en Transformers propuesto.

Cada condición se evalúa con los clasificadores basados en PSD, EEGNet y WaveNet, de forma independiente sobre las bases de datos Benchmark y BETA.

La evaluación se realizará entre sujetos (*cross-subject*) mediante validación cruzada dejando un grupo de sujetos fuera (*leave-one-group-out*). Los participantes de cada base de datos se asignarán aleatoriamente a cinco grupos disjuntos. En cada iteración, la totalidad de los registros de los participantes de un grupo se reserva como conjunto de prueba y los registros de los participantes de los cuatro grupos restantes conforman el conjunto de entrenamiento. El procedimiento se repite hasta que cada grupo haya sido utilizado una vez como conjunto de prueba, de modo que el desempeño se mide siempre sobre sujetos cuyas señales no fueron vistas durante el entrenamiento.

En la base BETA, los participantes S1 a S15, cuya estimulación dura 2 s [16], no se emplearán para el entrenamiento, ya que su duración no deja margen para la segmentación por ventana deslizante descrita en 4.7. Por ello, los cinco grupos de BETA se formarán únicamente con los participantes S16 a S70. Los participantes S1 a S15 se evaluarán como sujetos de prueba adicionales en cada una de las cinco iteraciones y sus resultados se promediarán entre iteraciones.

Dado que en la base BETA la duración de la estimulación varía entre participantes (2 s para los participantes S1 a S15 y 3 s para los participantes S16 a S70) [16], las ventanas de análisis de ambas bases de datos se recortarán a una misma duración de 2 s contados desde el inicio del estímulo, correspondiente a la del ensayo más corto. De este modo, todos los sujetos aportan segmentos de igual longitud y la asignación aleatoria a los grupos no introduce diferencias de duración entre los conjuntos de entrenamiento y de prueba. Asimismo, al aplicar la misma duración a Benchmark, cuya estimulación dura 5 s [15], los resultados de ambas bases de datos serán directamente comparables.

Para evitar la filtración de información entre conjuntos, el entrenamiento del modelo generativo, la aplicación de los aumentos tradicionales y el ajuste de hiperparámetros se realizarán exclusivamente con los datos de entrenamiento de cada iteración. Los registros de los sujetos de prueba no intervienen en la generación de señales sintéticas ni en ninguna decisión de modelado.

El método FBCCA se empleará como referencia de comparación del estado del arte. Al no requerir datos de entrenamiento, su desempeño no depende de la estrategia de aumento, por lo que se evalúa una única vez sobre cada sujeto de prueba y constituye la línea base frente a la cual se contrastan los clasificadores entrenados en las tres condiciones experimentales.

El método TRCA (*Task-Related Component Analysis*) [18] se empleará como segunda referencia del estado del arte. A diferencia de FBCCA, TRCA requiere datos de calibración del propio usuario para estimar sus filtros espaciales. Además, su exactitud depende en gran medida de la cantidad de bloques de entrenamiento disponibles [16], [18]. Por ello, se evaluará según su uso habitual, dentro de cada sujeto: para cada participante de ambas bases se aplicará una validación cruzada dejando un bloque fuera, en la que el método se calibra con los bloques restantes del mismo participante y se prueba con el bloque excluido. Esta referencia representa el desempeño alcanzable con calibración personal, no utiliza aumento de datos y emplea el mismo preprocesamiento que los demás métodos.

El desempeño de cada clasificador se reportará mediante la exactitud (*accuracy*), expresada como la media y la desviación estándar entre los sujetos de prueba, así como la tasa de transferencia de información (*Information Transfer Rate*, ITR), expresada en bits por minuto y calculada a partir de la exactitud, el número de objetivos de estimulación y la duración de la ventana de análisis [19].

Para analizar el efecto de la escasez de datos (OE4), el protocolo anterior se repetirá variando el número de bloques de registro utilizados de cada sujeto de entrenamiento, lo que equivale a simular sesiones de calibración de menor duración. Los sujetos de prueba se evalúan siempre con la totalidad de sus bloques. Se considerarán todos los niveles posibles: de uno a seis bloques por sujeto en Benchmark [15] y de uno a cuatro bloques por sujeto en BETA [16].

En las condiciones con aumento se añadirá una señal aumentada por cada señal real de entrenamiento (proporción 1:1), de modo que la traslación en el tiempo y el modelo generativo se comparen con la misma cantidad de datos. Cada nivel se repetirá con tres semillas aleatorias, que determinan los bloques conservados, la inicialización de los modelos y el muestreo del generador. Los resultados de las tres semillas se promediarán por sujeto antes de calcular la media y la desviación estándar entre sujetos.

## 4.6 Técnicas e Instrumentos de Recolección de Datos.

La recolección de datos se realizará mediante la técnica de análisis documental de fuentes secundarias, dado que el estudio no contempla la adquisición experimental de nuevas señales EEG. Los registros se obtendrán de los repositorios públicos de Benchmark [15] y BETA [16], disponibles en el sitio de descarga del laboratorio BCI de la Universidad de Tsinghua [20].

Los instrumentos de recolección serán los propios archivos de las bases de datos:

- **Benchmark:** un archivo .mat por participante (S1 a S35) con una matriz de 64 canales × 1500 muestras × 40 objetivos × 6 bloques, acompañado de los archivos de información de los participantes, de posiciones de los electrodos y de frecuencias y fases de estimulación [20].
- **BETA:** un archivo .mat por participante (S1 a S70) con los datos EEG organizados como canales × muestras × bloques × objetivos, junto con su información complementaria de canales, participantes y SNR [16].

En ambas bases, cada ensayo incluye 0,5 s previos al inicio del estímulo y las señales se encuentran remuestreadas a 250 Hz [16], [20].

Antes del procesamiento se verificará la integridad de las descargas, comprobando que el número de participantes, bloques y objetivos, así como las dimensiones de cada archivo, coincidan con la documentación de cada base. Asimismo, los resultados generados durante la experimentación (métricas por participante, grupo de validación, nivel de escasez, semilla y condición experimental) se registrarán en archivos estructurados, que constituirán el instrumento de recolección de los resultados del estudio.

## 4.7 Técnicas e Instrumentos de Análisis y Procesamiento de Datos.

**Preprocesamiento**

Las señales de ambas bases se procesarán con el mismo flujo. En primer lugar, se seleccionarán los canales P3, Pz, P4, O1, Oz y O2. A continuación, se extraerán ventanas de 2 s a partir del inicio del estímulo, lo que corresponde a 500 muestras a 250 Hz contadas desde la muestra situada a 0,5 s del comienzo de cada ensayo. Luego, se aplicará un filtro pasa-banda de 5 a 100 Hz, rango compatible con la frecuencia de muestreo de 250 Hz de ambas bases. Además, se aplicará un filtro notch de 50 Hz para eliminar el ruido de la línea eléctrica, cuya frecuencia corresponde a la red del lugar de registro [16], [20]. Por último, cada canal de cada ensayo se normalizará mediante z-score, de modo que tenga media cero y desviación estándar unitaria. La media y la desviación estándar se calcularán sobre la propia ventana, por lo que la normalización no utiliza información de otros ensayos ni de otros sujetos.

**Aumento de datos**

El aumento tradicional aplicará la traslación en el tiempo mediante segmentación por ventana deslizante (*sliding-window segmentation*): dentro del periodo de estimulación de cada ensayo real de entrenamiento se extraerán ventanas de 2 s desplazadas sucesivamente con un paso de 0,2 s (50 muestras a 250 Hz) respecto al inicio del estímulo. Con este paso, cada ensayo de Benchmark admite 15 ventanas desplazadas y cada ensayo de BETA (participantes S16 a S70) admite 5. Para mantener la proporción 1:1, por cada ensayo real se seleccionará aleatoriamente una de las ventanas desplazadas. Los participantes S1 a S15 de BETA no se aumentan, puesto que solo se emplean como sujetos de prueba. El aumento generativo producirá, para cada ensayo real de entrenamiento, una señal sintética de la misma frecuencia de estimulación mediante el modelo basado en Transformers, que se entrenará condicionado a la clase de cada ensayo para que las señales sintéticas tengan una etiqueta asignada. En ambos casos se mantiene la proporción 1:1 definida en el diseño. Las ventanas de los sujetos de prueba no se desplazan ni se aumentan.

**Evaluación de la calidad de las señales sintéticas (OE2)**

Las señales sintéticas se compararán con las señales reales de la misma clase y del mismo conjunto de entrenamiento. En el dominio de la frecuencia se compararán sus densidades espectrales de potencia, con énfasis en la frecuencia de estimulación y sus armónicos, así como la relación señal-ruido (SNR) de banda estrecha y de banda ancha según las definiciones de [16] [[P14: Completar las métricas adicionales de similitud estadística, temporal y espacial]].

**Clasificación (OE3 y OE4)**

En cada iteración de la validación cruzada se entrenarán los clasificadores basados en PSD, EEGNet y WaveNet con el conjunto de entrenamiento correspondiente a cada condición experimental y se evaluarán sobre los sujetos de prueba. El método FBCCA se aplicará directamente sobre los sujetos de prueba como línea base. El método TRCA se evaluará dentro de cada sujeto mediante validación cruzada dejando un bloque fuera, según lo descrito en 4.5.

**Métricas de desempeño**

La exactitud se calculará como la proporción de ensayos correctamente clasificados de cada sujeto de prueba y se reportará como media y desviación estándar entre sujetos. La ITR, en bits por minuto, se calculará según [19]:

::: ecuacion
ITR = 60 · [log2 M + P log2 P + (1 − P) log2((1 − P) / (M − 1))] / T
:::

donde M es el número de objetivos (40), P es la exactitud y T es el tiempo por selección en segundos, igual a la duración de la ventana (2 s) más un tiempo de cambio de mirada de 0,55 s. Este valor se aplicará a ambas bases de datos, ya que [16] lo adopta siguiendo estudios previos, entre ellos el de la base Benchmark [15].

**Análisis estadístico**

Las diferencias de exactitud e ITR entre condiciones experimentales y entre clasificadores se evaluarán mediante un análisis de varianza (ANOVA) de medidas repetidas, considerando a cada sujeto de prueba como unidad de análisis [[P15: Confirmar la prueba estadística definitiva y el nivel de significancia]].

**Herramientas**

El procesamiento, el entrenamiento de los modelos y el análisis estadístico se implementarán en el lenguaje Python con bibliotecas de procesamiento de señales, aprendizaje automático y aprendizaje profundo [[P16: Especificar las bibliotecas, sus versiones y el hardware de cómputo (GPU)]].

## 4.8 Etapas de Intervención del Estudio

La intervención experimental se desarrollará siguiendo una secuencia de seis etapas:

- **Comprensión del problema y de los datos**
  Revisión bibliográfica, análisis exploratorio y selección de bases EEG.
- **Preparación de datos**
  Preprocesamiento, segmentación, normalización y particionamiento.
- **Diseño y entrenamiento**
  Implementación del Transformer y generación de señales sintéticas.
- **Evaluación de calidad**
  Comparación estadística, temporal y espectral entre señales reales y sintéticas.
- **Evaluación experimental**
  Comparación de clasificadores y estrategias de aumento bajo diferentes cantidades de datos.
- **Análisis y cierre**
  Evaluación estadística, discusión, conclusiones y documentación.

Las etapas tendrán una relación secuencial, de manera que los productos de cada fase constituyan las entradas para las siguientes. Sin embargo, se contemplarán iteraciones de retroalimentación entre el entrenamiento del modelo y la evaluación de las señales sintéticas, así como ajustes derivados de los resultados de clasificación.

# CAPÍTULO V. ADMINISTRACIÓN DEL PLAN DE TESIS

## 5.1 Cronograma.

[Redacción correspondiente a 5.1 Cronograma]

## 5.2 Presupuesto.

[Redacción correspondiente a 5.2 Presupuesto]

## 5.3 Financiamiento.

[Redacción correspondiente a 5.3 Financiamiento]

# REFERENCIAS

::: referencias
[1] S.-Y. Chen, C.-M. Chang, K.-J. Chiang, and C.-S. Wei, "SSVEP-DAN: Cross-domain data alignment for SSVEP-based brain–computer interfaces," *IEEE Trans. Neural Syst. Rehabil. Eng.*, vol. 32, pp. 2027–2037, 2024, doi: 10.1109/TNSRE.2024.3404432.
[2] Y. Wu, R. Yang, W. Chen, X. Li, and J. Niu, "Research on unsupervised classification algorithm based on SSVEP," *Appl. Sci.*, vol. 12, no. 16, Art. no. 8274, 2022, doi: 10.3390/app12168274.
[3] A. Ravi, N. H. Beni, J. Manuel, and N. Jiang, "Comparing user-dependent and user-independent training of CNN for SSVEP BCI," *J. Neural Eng.*, vol. 17, no. 2, Art. no. 026028, 2020, doi: 10.1088/1741-2552/ab6a67.
[4] J. Chen, Y. Zhang, Y. Pan, P. Xu, and C. Guan, "A transformer-based deep neural network model for SSVEP classification," *Neural Netw.*, vol. 164, pp. 521–534, 2023, doi: 10.1016/j.neunet.2023.04.045.
[5] A. Wahab *et al.*, "Improved accuracy for subject-dependent and subject-independent deep learning-based SSVEP BCI classification: A user-friendly approach," *IEEE Access*, vol. 12, pp. 115935–115950, 2024, doi: 10.1109/ACCESS.2024.3442235.
[6] E. Lashgari, D. Liang, and U. Maoz, "Data augmentation for deep-learning-based electroencephalography," *J. Neurosci. Methods*, vol. 346, Art. no. 108885, 2020, doi: 10.1016/j.jneumeth.2020.108885.
[7] X. Mai, J. Ai, Y. Wei, X. Zhu, and J. Meng, "Phase-locked time-shift data augmentation method for SSVEP brain-computer interfaces," *IEEE Trans. Neural Syst. Rehabil. Eng.*, vol. 31, pp. 4096–4105, 2023, doi: 10.1109/TNSRE.2023.3323351.
[8] G. Figueiredo, S. N. Carvalho, G. V. Vargas, V. Barbosa, C. Peixoto, and H. M. de A. Leite, "Optimizing SSVEP-based BCI training through adversarial generative neural networks," *Int. J. Electr. Comput. Eng. Res.*, vol. 3, no. 4, pp. 8–14, 2023, doi: 10.53375/ijecer.2023.370.
[9] P. Wiszniewski, M. Kołodziej, and A. Majkowski, "Comparison of generative adversarial networks and diffusion models for synthetic steady-state visual evoked potential signal generation," *Metrol. Meas. Syst.*, vol. 33, no. 2, pp. 1–21, 2026, doi: 10.24425/mms.2026.3052.
[10] J. J. Bird, M. Pritchard, A. Fratini, A. Ekárt, and D. R. Faria, "Synthetic biological signals machine-generated by GPT-2 improve the classification of EEG and EMG through data augmentation," *IEEE Robot. Autom. Lett.*, vol. 6, no. 2, pp. 3498–3504, 2021, doi: 10.1109/LRA.2021.3056355.
[11] https://www.esann.org/sites/default/files/proceedings/2024/ES2024-4.pdf
[12] https://sci-net.xyz/10.1007/s12551-023-01138-6
[13] https://sci-net.xyz/10.1007/s11042-023-15653-x
[14] https://ieeexplore-ieee-org.uni.lookproxy.com/abstract/document/9385317
[15] Y. Wang, X. Chen, X. Gao, and S. Gao, "A benchmark dataset for SSVEP-based brain–computer interfaces," *IEEE Trans. Neural Syst. Rehabil. Eng.*, vol. 25, pp. 1746–1752, 2017, doi: 10.1109/TNSRE.2016.2627556.
[16] B. Liu, X. Huang, Y. Wang, X. Chen, and X. Gao, "BETA: A large benchmark database toward SSVEP-BCI application," *Front. Neurosci.*, vol. 14, Art. no. 627, 2020, doi: 10.3389/fnins.2020.00627.
[17] S. Studer, T. B. Bui, C. Drescher, A. Hanuschkin, L. Winkler, S. Peters, and K.-R. Müller, "Towards CRISP-ML(Q): A machine learning process model with quality assurance methodology," *Mach. Learn. Knowl. Extr.*, vol. 3, no. 2, pp. 392–413, 2021, doi: 10.3390/make3020020.
[18] M. Nakanishi, Y. Wang, X. Chen, Y.-T. Wang, X. Gao, and T.-P. Jung, "Enhancing detection of SSVEPs for a high-speed brain speller using task-related component analysis," *IEEE Trans. Biomed. Eng.*, vol. 65, pp. 104–112, 2018, doi: 10.1109/TBME.2017.2694818.
[19] J. R. Wolpaw, N. Birbaumer, D. J. McFarland, G. Pfurtscheller, and T. M. Vaughan, "Brain–computer interfaces for communication and control," *Clin. Neurophysiol.*, vol. 113, pp. 767–791, 2002, doi: 10.1016/S1388-2457(02)00057-3.
[20] Laboratorio BCI de la Universidad de Tsinghua, "Download," bci.med.tsinghua.edu.cn. [En línea]. Disponible en: https://bci.med.tsinghua.edu.cn/download.html (accedido: 28 nov. 2026).
:::

# ANEXOS

[Redacción correspondiente a ANEXOS]
