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
| D1 | Arquitectura generativa | **Sustituida por D48 (10/12/2026): variante temporal de TEGAN.** Decisión original: **Transformers.** Se descartan GAN y difusión como propuesta (pueden citarse como antecedentes). |
| D2 | Norma de citación | **IEEE numérica `[n]`.** El auditor del perfil `plan_eeg` la acepta y verifica que cada `[n]` citado tenga su entrada en REFERENCIAS. |
| D3 | Formato | **A4, Times New Roman 12, interlineado 1,5** (márgenes 3,5/2,5 cm). |
| D4 | Asesor | **Se deja sin completar** (marcador P00 en la portada). |
| D5 | Bases de datos | **Ambas: Benchmark y BETA** (Universidad de Tsinghua). |
| D6 | Clasificadores | **Entrenados en las 4 condiciones:** clasificador basado en PSD (**línea base débil** desde el 01/12/2026: con 2 s su resolución es 0,5 Hz frente a 0,2 Hz entre estímulos y descarta la fase), EEGNet y WaveNet. **Referencias del estado del arte:** FBCCA (sin entrenamiento) y TRCA [26] como techo de referencia (ver D25). |
| D7 | Aumentos clásicos | **Actualizado el 01/12/2026 (tercera vez): traslación en el tiempo con fase fija (PLTS) de Mai *et al.* [12]**, en sustitución de la adición de ruido (que era una línea base débil frente a los métodos específicos de SSVEP citados en 1.2). Paso por clase Δs = fs / f [12]; con r = 1 se extrae una ventana adicional de 2 s desplazada **un periodo** (0,063 s a 15,8 Hz; 0,125 s a 8 Hz), del ensayo ya filtrado, sin hiperparámetros. Se declara que la PLTS usa hasta 0,125 s de señal real posterior a la ventana y que [12] la verificó con eTRCA y TDCA, no con redes profundas. **Propuesta propia (confirmar):** un solo paso por la proporción 1:1 y el redondeo de Δs a la muestra más cercana (250 / f no es entero; error máximo de 2 ms). Verificado con el texto completo de [12] en `Papers/tema_data-augmentation-ssvep-classification-perfor/evidencia.json` (ecuaciones 9 y 10). Redactado en 1.2.4, 4.5 y 4.7. |
| D8 | Métricas de clasificación | **Exactitud (*accuracy*) media ± desviación estándar entre sujetos e ITR** (bits/min). |
| D9 | Métricas de generación | **PSD y SNR** más, según el criterio de Aznan *et al.* [20] y las fuentes de `papers/` ([14], [23]): distancia euclídea espectral, Wasserstein, PCA, autocorrelación, correlación entre canales y utilidad para clasificación. Redactado en 4.7 (30/11/2026). **01/12/2026: se añaden tres medidas de fase** (fase en f y armónicos con diferencia circular media; consistencia de fase entre ensayos; correlación con la plantilla temporal de la clase frente a las de clases vecinas, como en [26] y [12]). Fundamento: codificación por frecuencia y fase [3], [32]. La consistencia de fase entre ensayos y la diferencia circular no tienen aún una cita específica (propuesta propia; buscar fuente). No se añade la prueba TSTR (decisión de los autores: ya la cubren las distribuciones de entrenamiento). El rango de 5–50 Hz de la distancia espectral es una propuesta propia (confirmar). |
| D10 | Protocolo de evaluación | **Entre sujetos, con validación cruzada de 5 grupos de sujetos** (*leave-one-group-out*), asignados al azar en cada base. El generador y los aumentos se ajustan solo con los sujetos de entrenamiento de cada iteración. Redactado en 4.5. |
| D12 | Escasez (OE4) | **Actualizado el 01/12/2026 (opción A): número de sujetos de entrenamiento**, en subconjuntos anidados de 4, 8 y 16 sujetos más el nivel completo (28 en Benchmark y 44 en BETA), con todos sus bloques. Reemplaza el eje de bloques por sujeto (1–6 y 1–4), que no correspondía al problema. Las semillas determinan los sujetos elegidos. Redactado en 1.2.2, 1.2.4, 2.2, 4.2, 4.5 y 4.8. |
| D13 | Proporción de aumento | **r = 1** (una señal aumentada por cada señal real), igual para la PLTS, la WGAN y el Transformer. Sin análisis de sensibilidad. |
| D15 | Duración de ventanas | **Ventanas de 2 s en ambas bases.** Benchmark (5 s) y BETA S16–S70 (3 s) se recortan a la misma duración, de modo que las dos bases sean comparables. Los grupos se asignan al azar sin estratificar. Redactado en 4.5. **01/12/2026: se retira el motivo original** ("duración mínima de BETA, S1–S15"), que dejó de aplicar al excluirse esos sujetos (D23). |
| D16 | Sistema de electrodos | Se menciona que BETA usa el **10-10** [3]. **Desde el 01/12/2026 ya no se adaptan los canales al 10-20**: los nueve canales PO/O forman parte del montaje de 64 canales de ambas bases (ver D19). Redactado en 3.1. |
| D17 | Origen de las bases | "Publicadas por el laboratorio BCI de la Universidad de Tsinghua". Redactado en 4.4. |
| D18 | Inicio de la ventana | **Sustituida el 03/12/2026 por D40 (con latencia).** Antes: **2 s contados desde el inicio del estímulo**, sin desfase de latencia. En los archivos, el estímulo empieza a los 0,5 s del ensayo (muestra 125 a 250 Hz) en ambas bases (Readme de Benchmark y [3]). Redactado en 4.5. |
| D19 | Canales | **Actualizado el 01/12/2026: los nueve canales estándar Pz, PO3, PO5, PO4, PO6, POz, O1, Oz y O2**, que [3] usa en el análisis en línea y en la validación de BETA (verificado en `Papers/fnins-14-00627.pdf`, secciones 2.5 y 4.1). Se descarta la opción (a) de seis canales 10-20 (P3, Pz, P4, O1, Oz, O2), que eliminaba los PO. Redactado en 3.1 y 4.7. Pendiente técnico: confirmar los nombres exactos de los nueve canales en `64-channels.loc` (Benchmark) y en la matriz de canales de BETA antes de programar la selección. |
| D20 | Generador condicionado | **Confirmado:** el Transformer se entrena condicionado a la frecuencia de estimulación, para que cada señal sintética tenga etiqueta. Redactado en 4.7. |
| D21 | Tiempo T del ITR | **T = 2 s + 0,55 s = 2,55 s en ambas bases.** [3] adopta los 0,55 s "according to the previous studies (Chen et al., 2015b; Wang et al., 2017)", y Wang et al. 2017 es Benchmark [1]: el valor es el mismo y no hace falta promediar. Pendiente: confirmarlo en el PDF de [1], que no está en `Papers/`. |
| D22 | Filtrado y normalización | **Pasa-banda de 5 a 100 Hz** (fase cero, hacia adelante y hacia atrás, como en [3]), **notch de 50 Hz** y **z-score por canal de cada ensayo**. **Orden actualizado el 01/12/2026: primero se filtra el ensayo completo** (6 s / 1500 muestras en Benchmark; 4 s / 1000 muestras en BETA S16–S70) **y después se extrae la ventana de 2 s**, como en [3] ("band-pass filtered ... before epoching", sección 4.2), para que los transitorios del filtro no caigan dentro de la ventana. Redactado en 4.5 y 4.7. |
| D23 | BETA S1–S15 | **Actualizado el 01/12/2026: se excluyen del estudio** (protocolo distinto: 2 s de estimulación y ensayos de 3 s [3]). BETA queda con S16–S70 (55 sujetos, 11 por grupo); tampoco entran en TRCA. Redactado en 4.4, 4.5 y 4.6. El cálculo de tiempos de 1.2 (sección K) se mantiene porque describe la base, no la muestra. |
| D24 | Tipo, nivel y método | **Aplicada, cuantitativa, nivel explicativo, método experimental computacional** con CRISP-ML(Q) [31] como marco de proceso (sin las fases de despliegue y monitoreo). Redactado en 4.1–4.3. Propuesta: confirmar con el asesor. |
| D25 | TRCA como referencia | **TRCA es techo de referencia**, evaluado **dentro de cada sujeto**: validación cruzada dejando un bloque fuera, sin aumento y con el mismo preprocesamiento. Desde el 01/12/2026 se reporta solo de forma descriptiva (sin pruebas de hipótesis), porque su protocolo no es comparable con la evaluación entre sujetos. Redactado en 4.2, 4.5 y 4.7. |
| D14 | Repeticiones | **Vigente (restituida el 03/12/2026; se revierte D42).** **3 semillas por nivel**, promediadas por sujeto antes de calcular la media ± DE entre sujetos. |
| D11 | FBCCA | **Línea base del estado del arte:** no se entrena, así que se evalúa una vez por sujeto de prueba y no depende del aumento. |
| D26 | TRCA con menos bloques (Q14) | **Sí.** TRCA también se calibra con 2 a 5 bloques (Benchmark) y 2 a 3 (BETA), además del nivel completo. No hay nivel de 1 bloque porque TRCA necesita al menos 2 ensayos de calibración por estímulo [6]. Redactado en 4.5 y 4.7. |
| D27 | Traslación en el tiempo (Q15) | **Sustituida el 01/12/2026 por la adición de ruido y luego, el mismo día, por la PLTS** (ver D7). |
| D28 | Preentrenamiento y volumen (Q16) | **Se incluyen como análisis complementario** en EEGNet y WaveNet: preentrenamiento sintético con ajuste fino y curva de pérdida, y proporciones de 0,5, 2 y 5 sintéticas por real en los niveles de 1 bloque y completo (las proporciones son propuesta propia; Aznan *et al.* [20] varían la cantidad en el rango de 100 a 1000 muestras). Redactado en 4.5 y 4.7. |
| D29 | Hipótesis y variables (Q6) | **Sí.** Nueva sección 1.2.4 con hipótesis general, H1 a H3 (una por OE2 a OE4), hipótesis nula y variables. Redactado en el Cap. I. |
| D30 | Tiempo de adquisición (P01) | **Promedio de 14,7 min** por participante (ponderado, Benchmark y BETA); rango de 8 a 24 min. Ver sección K. |
| D31 | Capítulo III | Citas añadidas en 3.1; desarrollados PSD y STFT; definiciones 7 a 13 en 3.2 (TRCA, EEGNet, WaveNet, Transformer, aumento de datos, ITR y SNR). |
| D32 | Generativo de referencia | **WGAN** (una de las arquitecturas de Nik Aznan *et al.* [20]) como cuarta condición, con las mismas ventanas, la misma proporción 1:1, el mismo condicionamiento a la clase y el mismo presupuesto de hiperparámetros que el Transformer. Permite atribuir las diferencias a la arquitectura. Redactado en 1.2.2.2, 1.2.4, 2.2, 4.5, 4.7 y 4.8 (01/12/2026). |
| D33 | Análisis estadístico | **Actualizado el 01/12/2026: modelo lineal mixto por base** con efectos fijos aumento (4) × clasificador (EEGNet y WaveNet) × número de sujetos (4) y efectos aleatorios de grupo de validación y sujeto anidado en grupo (evita la seudorreplicación de los modelos compartidos dentro de cada grupo); gl de Satterthwaite. **PSD solo descriptivo.** H2 = tres contrastes planificados Transformer frente a cada condición (Bonferroni ×3); H3 = tendencia de la diferencia Transformer − sin aumento a lo largo de los niveles. Tamaño del efecto: diferencia media con IC 95%. Robustez: *bootstrap* por grupos (reemplaza Wilcoxon). FBCCA con el mismo modelo sobre la diferencia por sujeto; TRCA sin pruebas; ITR descriptiva. Sin cita específica (métodos estadísticos estándar): **confirmar con el asesor**. Redactado en 4.7. |
| D34 | Margen de equivalencia de la SNR (H1) | **Actualizado el 01/12/2026:** TOST, α = 0,05, sobre las 40 clases, con un margen **recalculado antes de entrenar los generadores** como la diferencia de SNR media BETA (S16–S70) − Benchmark sobre las ventanas de 2 s y los nueve canales del estudio, con el procedimiento de [3]. Los ±0,62 / ±0,92 dB de [3] (3 s) quedan como referencia de escala. Se añade el **criterio de memorización** (distancia sintética → real más cercana frente a real → real más cercana de otro sujeto, por clase): si las sintéticas están más cerca, H1 no se cumple. Redactado en 1.2.4 y 4.7. |
| D35 | Preentrenamiento cruzado del generador | **01/12/2026:** el Transformer y la WGAN se preentrenan con la otra base (BETA S16–S70 para aumentar Benchmark; Benchmark S1–S35 para aumentar BETA) y luego se ajustan con los sujetos de entrenamiento de cada iteración. Motivo: con 4 sujetos solo hay 24 (Benchmark) o 16 (BETA) ensayos por clase. Válido porque ambas bases usan los mismos 40 estímulos con codificación de frecuencia y fase [1], [3] y el mismo flujo de 4.7; sin filtración (la otra base no contiene a los sujetos de prueba). Se declara que las condiciones generativas usan información indirecta de la otra base. Redactado en 4.5, 4.7 y 4.8. |
| D36 | H2 y H3 solo con EEGNet y WaveNet | **01/12/2026:** la hipótesis general, H2 y el modelo estadístico se restringen a EEGNet y WaveNet; PSD queda como cota inferior descriptiva (ver D6). Redactado en 1.2.4 y 4.7. |
| D37 | Mismos sujetos reales en todas las condiciones | **03/12/2026:** EEGNet y WaveNet se preentrenan con las señales reales de toda la otra base (sin aumento) y se ajustan con el conjunto de entrenamiento de cada condición; el clasificador PSD añade la otra base a su entrenamiento. Un preentrenamiento por base y semilla, común a todas las condiciones. Así ninguna condición accede a más sujetos reales que otra y H2/H3 miden el valor añadido del aumento sobre la transferencia de aprendizaje. Redactado en 4.5, 4.7 y 4.8. |
| D38 | Margen del TOST dentro de cada base | **03/12/2026 (sustituye a D34):** margen por clase = percentil 95 de la diferencia absoluta de SNR media entre dos mitades aleatorias de los sujetos de entrenamiento de la misma base (1000 particiones o todas si son menos), por iteración y nivel de escasez, banda ancha y estrecha por separado. Se descarta la diferencia entre bases porque el generador se preentrena con la otra base (margen circular). Los valores de [3] quedan como referencia de escala. Redactado en 4.7. |
| D39 | Ruido gaussiano como segundo aumento clásico | **03/12/2026:** cinco condiciones (sin aumento, adición de ruido, PLTS, WGAN y Transformer). Ruido gaussiano de media cero sobre la ventana normalizada, DE elegida entre 0,05, 0,1 y 0,2 por validación interna con los sujetos de entrenamiento [11], proporción 1:1. H2 pasa a cuatro contrastes con Bonferroni para cuatro. Redactado en 1.2.4, 2.2, 4.5 y 4.7 (actualiza D7, D13 y D33). |
| D40 | Latencia visual (sustituye a D18) | **03/12/2026:** la ventana de 2 s empieza tras el inicio del estímulo más la latencia de cada base: 0,14 s en Benchmark (muestra 160) y 0,13 s en BETA (33 muestras, muestra 158). Latencias medias 136,91 ± 18,4 ms y 124,96 ± 14,81 ms según [3] (verificado en `Papers/fnins-14-00627.pdf`, sección 4.3); los valores 0,14/0,13 s son los que usan [2] y [12] (verificado en `Papers/capitulo_1_consolidado/evidencia_consolidada.json`). La PLTS termina como máximo a 2,265 s del inicio del estímulo. Redactado en 4.5 y 4.7. |
| D41 | Escenario y limitación de FBCCA | **03/12/2026:** se reemplaza en 1.2 el argumento del "rango de frecuencias" por los de [3] (referencias sinusoidales sin plantillas individuales ni filtros espaciales aprendidos; los métodos supervisados los superan por amplio margen en ventanas de 0,2 a 1 s y dos de ellos en todas las longitudes). No se incluye el argumento de la fase por falta de fuente local. El escenario se declara como decodificación entre sujetos sin calibración en 1.2, 1.2.2.1, 1.2.3.2, 1.2.4.1 y 4.5. |
| D42 | Semilla única | **Revertida el 03/12/2026 (vuelve D14: 3 semillas).** Se había propuesto una sola semilla fija por costo computacional; nunca se llevó a PLAN_TESIS.md, que mantiene las 3 semillas en 4.5, 4.7 y 5.2. |
| D43 | Costo computacional y piloto | **03/12/2026:** 5.2 recoge la estimación del diseño actual (3 semillas): ~175 PFLOP, 4 a 16 h nominales y 10 a 40 h de GPU (**actualizado por D44 a ~200 PFLOP, 5 a 19 h nominales y 10 a 55 h de GPU**) con margen ×2–3, en una GPU de 16 GB tipo RX 9070 XT (3 a 12 TFLOP/s sostenidos supuestos). Supuestos de arquitectura y épocas declarados; búsqueda de hiperparámetros de los generadores excluida. **Piloto** con Benchmark, un grupo, una semilla y los niveles de 4 y todos los sujetos para medir tiempos reales; si el costo excede lo disponible, se reducen primero las semillas en 16 y todos los sujetos. Los montos de 5.2 siguen pendientes. Script: `costo_gpu.py` (scratchpad de la sesión). |
| D44 | Longitud de ventana como factor | **03/12/2026:** tres longitudes, 0,5, 1 y 2 s, desde el mismo inicio (estímulo + latencia). Motivo: con solo 2 s las diferencias entre métodos se reducen [3] (riesgo de techo). Generadores entrenados una vez con 2 s; las sintéticas se recortan desde su inicio y se renormalizan. Clasificadores, preentrenamiento, selección de la DE del ruido, FBCCA y TRCA por cada longitud. ITR con T = L + 0,55 s (1,05, 1,55 y 2,55 s). Ventana como efecto fijo del modelo mixto; H2 promediada sobre escasez y ventana; aumento × ventana exploratorio. Análisis complementarios solo con 1 s. Calidad (OE2, TOST) con 2 s. Costo: ~200 PFLOP, 10 a 55 h de GPU (script `costo_ventanas.py` del scratchpad). Redactado en 1.2.4.2, 4.5, 4.6, 4.7, 4.8 y 5.2. |
| D45 | Sin atribución causal a la arquitectura | **03/12/2026:** Transformer y WGAN difieren en arquitectura y en objetivo de entrenamiento; la ventaja se atribuye al "enfoque generativo propuesto" en su conjunto. Redactado en 4.5. |
| D46 | Criterio de memorización y diversidad | **03/12/2026 (sustituye al criterio anterior de 4.7):** distancias en el espacio PCA (95% de varianza, ajustado solo con reales de entrenamiento); por señal sintética, distancia al registro real más cercano de la misma clase y cociente con el segundo más cercano; referencia = reales de los sujetos de prueba de la iteración (solo evaluación, generador ya fijado); copia cercana si ambas medidas < percentil 5 de la referencia; prueba exacta de Fisher unilateral (α = 0,05). Nueva medida descriptiva de diversidad (distancia media entre pares sintética / real por clase) para el colapso de modos. Redactado en 4.7. |
| D47 | Reducción de alcance (maestría profesionalizante) | **07/12/2026 (sustituye en lo que se oponga a D6, D7, D25, D26, D28, D33, D36, D37, D39, D43, D44 y D46):** (1) evaluación solo en BETA S16–S70; Benchmark solo para preentrenar generadores y EEGNet. (2) Una ventana de 1 s para clasificar (generadores con 2 s, recortadas a 1 s); escasez en 4, 16 y 44 sujetos. (3) Cuatro condiciones: sin aumento, PLTS, WGAN y Transformer; se eliminan ruido gaussiano, WaveNet, el clasificador PSD y TRCA reimplementado (TRCA solo citado, P18). (4) OE2 con cuatro criterios de aceptación descriptivos (picos en f y 2f, SNR entre P5 y P95 de los sujetos reales, diferencia de fase < π/4, copias cercanas ≤ 10%), sin TOST ni Fisher; estadística con Wilcoxon pareado por sujeto, Holm ×3 para H2, Wilcoxon de la diferencia 4 vs 44 sujetos para H3 y Hodges-Lehmann con IC 95%; se eliminan los análisis complementarios. (5) Objetivo general orientado a una herramienta reproducible; OE3 y OE4 fusionados; nueva medida de sujetos equivalentes y minutos ahorrados (10,7 min por sujeto de BETA S16–S70); etapa de empaquetado en 4.3 y 4.8. Costo recalculado por escalado: ~45 PFLOP, 2 a 13 h de GPU. **Propuestas propias (confirmar con el asesor):** umbrales del 90% de clases, π/4 y 10% de copias. Versión previa en `PLAN_TESIS.antes_reduccion_alcance.md`. |
| D48 | Variante temporal de TEGAN como arquitectura propuesta | **10/12/2026 (sustituye a D1 y, en lo que se oponga, a D32, D35, D45 y D47):** (1) el generador propuesto deja de ser un Transformer y pasa a ser una **variante temporal de TEGAN** [4], construida sobre su implementación pública [32] (PyTorch); (2) se elimina la WGAN de referencia: **tres condiciones** (sin aumento, PLTS y variante de TEGAN), H2 con dos contrastes y Holm para dos; (3) factor de extensión 2: entrada de 0,5 s (primera mitad de la ventana real de 1 s) y salida de 1 s; se elimina la ventana de 2 s de los generadores y la calidad se evalúa sobre 1 s; (4) cuatro modificaciones frente al TEGAN original: clase verdadera en la cBN (sin pseudoetiqueta), dos etapas Benchmark → sujetos de entrenamiento de BETA (sin calibración del usuario), uso solo para aumentar el entrenamiento (las ventanas de prueba no se transforman) y sin módulos espaciales adicionales; (5) memorización calculada sobre la segunda mitad sintética; tercer armónico reportado de forma descriptiva; (6) hiperparámetros iniciales de [4]; LeCam 0,6/0,90 (paper) frente a 0,3/0,99 (código) se decide en el piloto, que también verifica el orden temporal de la entrada de la Bi-LSTM; (7) costo recalculado: ~13 PFLOP y 1 a 11 h de GPU; cronograma de seis meses en 5.1; (8) Cap. III reestructurado en 3.1.1–3.1.8 (se fusionan los títulos duplicados de PSD y STFT, se añaden métodos de clasificación, aumento, GAN y TEGAN) y 4.7 en 4.7.1–4.7.7; definición de LDA retirada (no se usa) y nuevas definiciones de GAN, TEGAN, PLTS y decodificación sin calibración; (9) corrección de [13]: reducciones de 7,0 a 10,7 puntos porcentuales (Tabla III del artículo) en lugar de las del resumen. Respaldo: `PLAN_TESIS.antes_tegan.md`. |
| D49 | Ajuste cruzado del generador y fidelidad pareada | **10/12/2026 (complementa D48 y sustituye, en lo que se oponga, al criterio de memorización de D46/D47):** (1) en cada iteración, nivel de escasez y semilla, los sujetos de entrenamiento se dividen al azar en dos mitades disjuntas por sujeto (2/2, 8/8, 22/22); desde el modelo preentrenado con Benchmark se ajusta un generador con cada mitad y cada uno genera las señales sintéticas de los ensayos de la otra mitad, de modo que ningún generador se aplica a ensayos con los que se ajustó; se mantiene la proporción 1:1; (2) nuevo criterio de **fidelidad de la continuación**: correlación de Pearson (media de 9 canales) entre la segunda mitad sintética y la segunda mitad real del mismo ensayo, frente a la correlación entre segundas mitades reales de la misma clase de otros sujetos de entrenamiento; se cumple si la mediana sintética supera la de referencia en ≥ 90% de las clases; (3) **memorización** medida solo contra los ensayos con que se ajustó cada generador (PCA 95% ajustado con ellos), con referencia en las segundas mitades reales de los ensayos de origen; ya no se usan sujetos de prueba en OE2; umbral p5 y criterio ≤ 10% sin cambios; H1 pasa a cinco criterios; (4) 90 ajustes del generador (45 × 2 mitades), con el mismo volumen total de ventanas, por lo que el costo de ~13 PFLOP no cambia. Redactado en 1.2.2.2, 1.2.4, 2.2, 4.5, 4.7.3, 4.7.4, 4.8, 5.1 y 5.2. |
| D50 | Criterio de fase relativo (H1) | **10/12/2026 (sustituye el umbral fijo de π/4):** la fase se calcula solo sobre la segunda mitad sintética (0,5 a 1 s) como error circular absoluto respecto a la segunda mitad real del mismo ensayo; referencia = diferencia de fase entre la segunda mitad real de cada ensayo y las de la misma clase de los demás sujetos de entrenamiento; se cumple si la mediana sintética no supera la de referencia en ≥ 90% de las clases. Motivo: la DE de la latencia en BETA (14,81 ms [3]) implica una dispersión de fase entre sujetos de ~0,74 rad a 8 Hz y ~1,47 rad a 15,8 Hz, comparable o mayor que π/4. Redactado en 1.2.4.1 y 4.7.4. |
| D51 | Contraste por partición con prueba t corregida | **10/12/2026 (sustituye, en lo que se oponga, al análisis de D47/D48):** validación cruzada repetida 3 × 5 (la semilla también redefine la partición en cinco grupos); unidad del contraste = partición (15), con la exactitud media de sus 11 sujetos de prueba; prueba t corregida para validación cruzada repetida [33], [34] con factor (1/(r·k) + n2/n1), r = 3, k = 5, n2/n1 = 11/44, 14 gl; H2 se contrasta **solo en el nivel de 4 sujetos** (Holm para dos), 16 y 44 descriptivos; H3 igual sobre la diferencia de ventajas 4 − 44; tamaño del efecto = diferencia media con IC 95% corregido; Wilcoxon por sujeto (n = 55) como sensibilidad, prevalece la corregida; si falta cómputo se pasa a 2 repeticiones (10 particiones) en todo el diseño. Redactado en 1.2.4.1, 4.5, 4.7.6, 5.2 y Referencias. |
| D52 | Escasez en la base objetivo, nivel 0 y sensibilidad sin preentrenamiento | **10/12/2026:** la escasez se define como de sujetos de la base objetivo (BETA), con Benchmark disponible para preentrenar (declarado en 1.2.3.2, 1.2.4.2 y 4.5); nuevo nivel 0 (EEGNet solo preentrenado, sin coste adicional) como ancla descriptiva de la curva de sujetos equivalentes, interpolada sobre log(1 + N); minutos ahorrados reportados como de la base objetivo; análisis de sensibilidad descriptivo con EEGNet entrenado desde cero en el nivel de 4 sujetos (sin aumento y generativa; +30 entrenamientos de EEGNet, coste despreciable). Redactado en 1.2.3.2, 1.2.4.2, 4.5, 4.7.5, 4.7.6, 5.1 y 5.2. |
| D53 | Control no generativo por recombinación intra-sujeto | **10/12/2026:** cuarta condición (control): cada ventana real de entrenamiento se complementa (1:1) con su primera mitad (0–0,5 s) concatenada con la segunda mitad (0,5–1 s) del mismo sujeto y clase en otro bloque elegido al azar entre los tres restantes; sin señal posterior a la ventana, z-score de nuevo, unión sin suavizar (declarado). Comprueba si TEGAN aporta más que reutilizar la señal ya registrada del sujeto; la comparación con "adquirir más datos" la cubre la curva de sujetos equivalentes. H2 pasa a tres contrastes en el nivel de 4 sujetos (sin aumento, PLTS y recombinación) con Holm para tres. Redactado en 1.2.2.2, 1.2.3, 1.2.4, 2.2, 4.5, 4.7.2, 4.7.6, 5.1 y 5.2. |
| D54 | PLTS 1:1 mantenida y PLTS máxima descriptiva | **10/12/2026:** se mantiene la PLTS 1:1 como referencia tradicional (el ensayo de BETA S16–S70 dura 3 s de estimulación; la ventana de 1 s es una decisión del plan, no la duración del ensayo). Se añade una PLTS máxima solo descriptiva en el nivel de 4 sujetos: desplazamientos de round(n · fs / f) muestras dentro de los 3 s (caben 14 a 8 Hz y 28 a 15 Hz), limitados a 14 por ensayo en todas las clases para no desbalancear (14:1); +15 ajustes de EEGNet. Redactado en 4.5, 4.7.2, 4.7.6, 5.1 y 5.2. |
| D55 | Subconjunto de 8 estímulos en todo el estudio | **10/12/2026:** clasificación, generador y OE2 con los 8 estímulos de frecuencia entera (8 a 15 Hz, separación 1 Hz; fases 0, 0,5π, π y 1,5π), en coherencia con TEGAN (4 y 12 clases; dificultad con más de diez [4]). Motivo: con 1 s la resolución nativa es 1 Hz y clases a 0,2 Hz caen en el mismo lóbulo. ITR con M = 8, solo para comparar condiciones (no comparable con 40 objetivos); TRCA citado solo como orden de magnitud; FBCCA con referencias de los 8 estímulos. OE2: criterios en ≥ 7 de 8 clases; SNR con vecinas a 1,2–2,0 Hz (fuera del lóbulo principal) y sin la referencia de escala de [3]; fase a 15 Hz: 1,40 rad. Minutos ahorrados con 2,1 min por sujeto (4 bloques × 8 ensayos de 4 s). Costo: ~3 PFLOP, 0,2 a 2,2 h de GPU. **Pendiente técnico:** verificar las fases de 8–15 Hz en `Freq_Phase.mat` (Benchmark) y en la información de estímulos de BETA. **Riesgo abierto:** con 8 clases separadas 1 Hz la tarea es más fácil y puede haber efecto techo en 1 s; revisarlo con FBCCA (sin entrenamiento) al preparar los datos, antes del ajuste de los modelos (el piloto se eliminó en D56). Redactado en 1.2.3.2, 1.2.4.2, 4.4, 4.5, 4.7.1–4.7.5 y 5.2. |
| D56 | Eliminación del estudio piloto | **10/12/2026:** con el alcance de maestría profesionalizante y el costo previsto (~3 PFLOP, 0,2 a 2,2 h de GPU), el piloto de 5.2 (D43, ampliado en D48, D49 y D51) deja de ser necesario y se elimina; el diseño completo se ejecuta directamente. Lo que dependía del piloto se resuelve así: (1) LeCam con los valores publicados en [4] (inicio en la época 50, peso 0,6 y decaimiento 0,90), sin búsqueda de hiperparámetros; (2) la entrada de la Bi-LSTM usa una transposición explícita en lugar del cambio de forma de [32]; (3) se retira la contingencia de reducir las repeticiones de 3 a 2, innecesaria con ese costo; (4) el mes 2 del cronograma queda como preparación de datos. Redactado en 4.7.3, 5.1 y 5.2. |
| D57 | Plantilla media como referencia de fidelidad y fase; entrada normalizada aparte | **10/12/2026 (sustituye, en lo que se oponga, a D49 y D50):** la referencia de los criterios de fidelidad de la continuación y de fase pasa a ser la **plantilla media de la clase** (promedio de las segundas mitades reales de esa clase de los sujetos con que se ajustó el generador, es decir, la otra mitad del ajuste cruzado); la señal sintética debe superarla en ≥ 7 de 8 clases. Motivo: con la referencia anterior (ensayos sueltos de otros sujetos), un generador que devolviera siempre la respuesta media de la clase cumplía ambos criterios. No se añade la recombinación como referencia (decisión de los autores). La entrada del generador (0 a 0,5 s) se normaliza con la media y la desviación estándar de esos 0,5 s, no con las de la ventana de 1 s, para que no contenga información de la continuación. Redactado en 1.2.4.1, 4.7.1, 4.7.3 y 4.7.4. |
| D58 | Argumento de la fase y regla ante efecto techo | **10/12/2026:** con 8 estímulos separados 1 Hz, la frecuencia basta para separar las clases; la fase se justifica por la **sincronía de fase dentro de cada clase** respecto al inicio del estímulo, que la traslación convencional rompe [12], y no por la discriminación entre clases. Regla fijada de antemano: tras el preentrenamiento y antes de ajustar las condiciones, se evalúan FBCCA y el nivel 0; si la exactitud media del nivel 0 ≥ 90%, H2 se contrasta con EEGNet desde cero en las cuatro condiciones del nivel de 4 sujetos y H3 con EEGNet desde cero (sin aumento y generativa) en 4 y 44 sujetos (+60 entrenamientos); los resultados con preentrenamiento pasan a ser descriptivos. Se descartó acortar la ventana a 0,5 s o reducir la separación entre estímulos porque ambas opciones contradicen el argumento de resolución espectral de D55 y la entrada de 0,25 s queda fuera del rango evaluado en [4]. El umbral del 90% es ajustable por los autores. Cierra el riesgo abierto de D55. Redactado en 1.2.3.1, 3.1.1, 4.5, 4.7.4, 4.7.6, 4.8 y 5.1. |
| D59 | Sujetos ahorrados como medida principal y costo por uso | **10/12/2026:** los sujetos ahorrados (equivalentes menos empleados) son la medida principal del valor práctico; el costo de adquisición se reporta como complemento con dos valores: cota inferior con 2,1 min de registro neto por sujeto y costo de una sesión completa (preparación, registro y descansos), cuya fuente queda pendiente (**P19**). El costo se compara con el cómputo **por uso** de la herramienta (dos ajustes cruzados y la generación a partir del generador preentrenado publicado: ~0,1 PFLOP con 44 sujetos, de menos de un minuto a unos 4 min de GPU; menos de un minuto con 4 sujetos), no con el del diseño completo. Redactado en 1.2.3.1, 1.2.4.2, 4.5 y 5.2. |
| D60 | Variante solo preentrenada y selección del estado del generador | **10/12/2026:** (1) variante descriptiva del generador **solo preentrenado con Benchmark**, sin ajuste con BETA ni ajuste cruzado, con EEGNet ajustado en los tres niveles (+45 ajustes) y evaluada con los cuatro primeros criterios de OE2 (la memorización no aplica); H2 y H3 se contrastan siempre con la variante ajustada; (2) las 200 y 500 épocas de [4] pasan a ser máximos y el *checkpoint* se elige cada 25 épocas por el **margen de fidelidad** (correlación sintética–continuación menos plantilla–continuación) en un bloque por sujeto reservado como validación interna (uno de cuatro en BETA y uno de seis en Benchmark), sin usar la otra mitad ni los sujetos de prueba; con 4 sujetos, cada generador se ajusta con 6 ensayos por clase. Motivo: la segunda etapa de [4] calibra al mismo sujeto evaluado, mientras que aquí se ajusta con pocos sujetos ajenos y lr = 0,01. Redactado en 4.5, 4.7.3, 4.7.4, 4.7.6, 4.8, 5.1 y 5.2. |
| D61 | Modelo lineal mixto con cuatro extracciones de 4 sujetos | **10/12/2026 (sustituye, en lo que se oponga, a D51):** en el nivel de 4 sujetos, cada partición tiene **cuatro extracciones** independientes de 4 sujetos (60 en total); el subconjunto de 16 contiene a la primera; 16 y 44 con una extracción por partición. Los contrastes pasan de la prueba t corregida a un **modelo lineal mixto** sobre la exactitud por sujeto de prueba, extracción y condición: condición como efecto fijo; efectos aleatorios de sujeto de prueba, partición, extracción dentro de la partición e interacciones condición × sujeto y condición × extracción; gl de Kenward-Roger. H2: tres contrastes unilaterales en el nivel de 4 sujetos con Holm. H3: contraste unilateral de la interacción condición × nivel (sin aumento y generativa, 4 frente a 44). Efecto mínimo detectable simulado con la condición sin aumento antes de ajustar las condiciones con aumento (80% de potencia, Holm), solo para interpretar. Wilcoxon por sujeto se mantiene como sensibilidad; si discrepa, prevalece el modelo mixto. [33] y [34] se conservan para justificar por qué no se usa la prueba t corregida (factor n2/n1 sin lectura justificada con 4 sujetos y sin mejora al añadir repeticiones). Costo: 180 ajustes del generador, 360 + 90 + 60 + 120 ajustes de EEGNet (+150 si se activa la regla ante efecto techo de D58, que antes eran +60); ~3 PFLOP + ~10%; 0,2 a 2,4 h de GPU. Revierte en parte D47 (que había retirado el modelo mixto). Fuente metodológica pendiente (**P20**). Redactado en 4.5, 4.6, 4.7.3, 4.7.6, 5.1 y 5.2. |
| D62 | Protocolo de EEGNet con igual número de actualizaciones | **10/12/2026:** configuración de [27] para clasificación entre sujetos (F1 = 8, D = 2, F2 = 16, *dropout* 0,25, núcleo temporal de fs/2 = 125 muestras, Adam 0,001; **verificar con el PDF de [27]**); preentrenamiento de 100 épocas con un bloque por participante como validación; ajuste de todas las capas con el **mismo número de actualizaciones** en todas las condiciones (el de 50 épocas sobre las reales de ajuste), lotes del conjunto ampliado; estado final por exactitud en el bloque de validación interna (solo reales), evaluado cada 10% de las actualizaciones. Motivo: con épocas fijas, 1:1 recibía el doble de actualizaciones y la PLTS máxima 15 veces más. Cada sujeto aporta 3 bloques de ajuste y 1 de validación (el mismo para generador y clasificador; no se aumenta); recombinación entre los otros dos bloques de ajuste. Número de actualizaciones añadido a las variables de control. Redactado en 1.2.4.2, 4.5, 4.7.2, 4.7.5 y 5.2. |
| D63 | Composición de la señal sintética | **10/12/2026:** como el objetivo de TEGAN no obliga a reproducir la entrada, la señal sintética se compone con los primeros 0,5 s reales y los últimos 0,5 s generados; el discriminador recibe la ventana compuesta (z-score de 1 s), para que el generador aprenda a continuar sin discontinuidad. Así es cierta la premisa de 4.5 y 4.7.4 de que la primera mitad procede de la entrada real. Redactado en 4.7.3. |
| D64 | Regla ante efecto techo sin sujetos de prueba | **10/12/2026 (corrige D58):** FBCCA y el nivel 0 de la regla se evalúan sobre los 44 sujetos de entrenamiento de BETA de cada partición (no vistos por EEGNet preentrenado), promediados en las 15 particiones; la versión de D58 usaba los sujetos de prueba y contradecía el principio de 4.5. Redactado en 4.5. |
| D65 | Plantilla de OE2 con todos los sujetos de entrenamiento y agrupación | **10/12/2026 (corrige D57):** la plantilla media se calcula con los 44 sujetos de entrenamiento de la partición, todos sus bloques, excepto el sujeto del ensayo de origen (con 4 sujetos, la mitad de ajuste solo tenía 6 ensayos por clase y la plantilla era ruidosa); los criterios se calculan por clase agrupando todas las extracciones y particiones de cada nivel. La plantilla interna del *checkpoint* (D60) no cambia. Redactado en 4.7.4. |
| D66 | Criterios de aceptación de la herramienta y validez externa | **10/12/2026:** OE1 se valida con tres criterios: reproducibilidad (misma iteración con la misma semilla y algoritmos deterministas: señales con diferencias ≤ 10⁻⁵ y misma exactitud por sujeto), instalación en entorno nuevo solo con la guía, y costo de uso medido con 4 y 44 sujetos frente a 5.2. Validez externa declarada en 1.2.3.2: Benchmark y BETA comparten laboratorio, montaje, frecuencia de muestreo y diseño de estímulos; otros montajes, equipos o diseños quedan fuera del alcance. Redactado en 1.2.3.1, 1.2.3.2, 4.7.7, 4.8 y 5.1. |
| D67 | Criterios espectrales de OE2 sobre la segunda mitad | **10/12/2026:** los cinco criterios se calculan sobre la segunda mitad (0,5 a 1 s), la única parte generada; antes, la PSD y la SNR se calculaban sobre la ventana compuesta, cuya primera mitad es real (D63). Con 0,5 s el lóbulo es ±2 Hz: los criterios espectrales comparan la posición del máximo del espectro medio (relleno a 0,2 Hz) y la SNR usa vecinas a 2,2–3,0 Hz. El argumento de 4.4 se refiere ahora a los espectros que se confunden con 0,2 Hz, no a los criterios de 4.7.4. Redactado en 4.4 y 4.7.4. |
| D68 | Referencia de SNR con los 44 sujetos e intervalo de los sujetos equivalentes | **10/12/2026:** (1) la referencia de la SNR (percentiles 5 y 95 de la SNR media por sujeto) se calcula con los 44 sujetos de entrenamiento de la partición, porque con 4 sujetos los percentiles de cuatro valores carecían de sentido; (2) los sujetos equivalentes, medida principal desde D59, se acompañan de un IC del 95% por *bootstrap* jerárquico (2000 remuestreos de particiones, extracciones y sujetos de prueba; percentiles 2,5 y 97,5). Redactado en 4.5 y 4.7.4. |
| D69 | Herramientas del modelo mixto y referencias completas | **10/12/2026:** el modelo mixto con efectos cruzados y Kenward-Roger se ajusta en R (lme4 [37] y pbkrtest), invocado desde Python, porque las bibliotecas habituales de Python no lo ofrecen; versiones fijadas en un archivo de dependencias (cierra P16). Nuevas referencias verificadas en Crossref: Baayen *et al.* 2008, Kenward y Roger 1997 (cierran P20) y Bates *et al.* 2015. **Renumeración IEEE por orden de aparición:** Baayen pasa a [33], Kenward-Roger a [34], Nadeau-Bengio a [35], Bouckaert-Frank a [36] y lme4 es [37]. [16]–[18] se completan con sus datos verificados en Crossref (ESANN 2024, *Biophys. Rev.* y *Multimedia Tools Appl.*) en lugar de los enlaces de sci-net; [19] pasa al enlace oficial de IEEE Xplore, pero **sus autores, título y año siguen sin verificar** (IEEE Xplore y dblp rechazaron la consulta automática). Sustituye la decisión de mantener los enlaces. Se reubica además la frase sobre la transposición de la Bi-LSTM en el párrafo de hiperparámetros. Redactado en 4.7.3, 4.7.6, 4.7.7 y Referencias. |
| D70 | Título y problema general con escasez de sujetos | **10/12/2026:** el título y el problema general hablaban de escasez de "muestras" o "datos" de entrenamiento, mientras que el objetivo general, las variables y el diseño estudian la escasez de **sujetos** de entrenamiento de la base objetivo (D52). Se armonizan: título "…ante la escasez de sujetos de entrenamiento" y problema general "…ante la escasez de sujetos de entrenamiento registrados, derivada de los largos tiempos de adquisición". Redactado en la portada y en 1.2.2.1. |
| D71 | Fuentes primarias de CCA, FBCCA y BCI; renumeración IEEE | **10/12/2026:** CCA y FBCCA se citaban solo con fuentes secundarias ([6] SSVEP-DAN y el antiguo [7] Wu *et al.*); se añaden las primarias verificadas en Crossref: Lin *et al.* 2006 (*IEEE TBME* 53(12)) y Chen *et al.* 2015 (*J. Neural Eng.* 12(4)), junto a las existentes. La definición de BCI en 3.1.1 pasa de [4] (TEGAN) a Wolpaw *et al.*. **Renumeración por orden de aparición (antiguo → nuevo):** Lin = 7; 7 → 8; Chen 2015 = 9; 8–22 → 10–24; 29 → 25; 23–28 → 26–31; 30–37 → 32–39. Las demás secciones de esta hoja conservan la numeración antigua. Redactado en 1.2, 3.1.1, 3.1.5, 3.2 y Referencias. |
| D72 | Ética de los datos, participantes comunes y GLMM binomial | **10/12/2026:** (1) aspectos éticos en 4.6: verificación en [1] y [3] del consentimiento informado y de la aprobación ética, condiciones de uso de [33] (sitio de descarga), uso solo en investigación, sin reidentificación y sin redistribuir los registros con la herramienta; (2) la afirmación de que Benchmark no contiene a los sujetos de prueba de BETA no estaba verificada: se revisarán los participantes comunes (excluirlos de Benchmark o declararlo como limitación); (3) sensibilidad con un modelo lineal generalizado mixto binomial (logit sobre aciertos de 32 ensayos), porque la exactitud es acotada y puede acercarse al techo; prevalece el modelo lineal mixto y las discrepancias se reportan. PLTS y recombinación se precisan sobre los bloques de ajuste. Redactado en 4.5, 4.6, 4.7.2 y 4.7.6. |
| D73 | Brecha de los antecedentes e hipótesis unilaterales | **10/12/2026:** (1) 1.2.1 terminaba sin identificar el vacío; se añade una síntesis que lo deriva solo de los antecedentes citados: TEGAN evaluado dentro del sujeto y con calibración [4], PLTS verificada con métodos calibrados [14], generadores entre sujetos que parten de ruido [22], [23], EEG-ME y BGMix sin síntesis [2], [24]; (2) las hipótesis nulas se redactaban como bilaterales ("no existen diferencias") aunque las pruebas son unilaterales; se reescriben como "no es mayor"; la hipótesis general deja de afirmar una relación monótona ("cuanto menor") que H3 no contrasta y compara pocos sujetos frente a todos. Redactado en 1.2.1 y 1.2.4.1. |
| D74 | Definiciones operativas, ITR por sujeto y casos límite de los sujetos equivalentes | **10/12/2026:** (1) 3.2 añade las definiciones 16 a 21 (ajuste cruzado, plantilla media, sujetos equivalentes, extracción de entrenamiento, modelo lineal mixto y efecto techo), sin citas nuevas; (2) la ITR se calcula por sujeto y se promedia (la ITR de la media no es la media de las ITR), se fija en 0 bits/min por debajo del azar (12,5%) y el término (1 − P) se anula con P = 1; (3) la curva de sujetos equivalentes se hace monótona por regresión isotónica antes de interpolar (tramos planos: menor número de sujetos); ahorros negativos se reportan como tales y por debajo del nivel 0 se indica que no alcanza al clasificador solo preentrenado; (4) 3.1.8 remite a las modificaciones de 4.7.3 y el mes 1 incluye la verificación ética y de participantes comunes. Redactado en 3.1.8, 3.2, 4.5, 4.7.5 y 5.1. |
| - | Enlaces de referencias | **Se mantienen como están**; se cambiarán por enlaces oficiales más adelante. |

## B. Preguntas abiertas

| # | Pregunta | Afecta a |
|---|---|---|
| Q2b | ~~Otras métricas de generación~~ **Resuelta el 30/11/2026** con seis características en 4.7 (ver D9). Quedan opcionales, no incluidas: t-SNE/UMAP, FID y MMD (citadas en [23]). | OE2, 4.7 |
| Q16 | ~~Análisis de Aznan no adoptados~~ **Resuelta el 30/11/2026: se incluyen** (D28). | 4.5, 4.7 |
| Q17 | **Sobre los artículos de `papers/`:** [20] y [23] se citan como preprints de arXiv (el PDF de [20] no declara el congreso; completar si se publicó). Sin usar aún: Pan *et al.* (TEGAN, 2301.05599), Ding *et al.* 2024 (EEG-ME), Chen *et al.* (SSVEP-DAN, ya es [6]), Yue *et al.* 2025 (BGMix/AETF) y Aznan *et al.* 2020 (SIS-GAN, 2007.11544): candidatos para 1.2.1 (antecedentes). | 1.2.1 |
| Q14 | ~~¿TRCA con menos bloques?~~ **Resuelta el 30/11/2026: sí** (D26). | 4.5 |
| Q15 | ~~¿Traslación convencional o PLTS?~~ **Resuelta el 30/11/2026: convencional** (D27). **Reabierta y resuelta el 01/12/2026: PLTS** (D7). | 4.7 |
| Q6 | ~~¿Hipótesis y variables?~~ **Resuelta el 30/11/2026: sí** (D29, sección 1.2.4). | Estructura |

> **Nota sobre la traslación en el tiempo (D7):** la PLTS resuelve el problema de fase de la
> traslación convencional desplazando la ventana un número entero de periodos de estimulación [12].

---

## C. Notas de los autores dentro del texto (marcadores `[[Pnn: ...]]`)

| ID | Sección | Nota literal | Qué hay que hacer |
|---|---|---|---|
| P00 | Portada | Nombre del asesor | Se deja pendiente por decisión D4. |
| P01 | 1.2 | ~~Agregar fuente o calcular~~ **Resuelto el 30/11/2026** (D30, sección K). | |

| P16 | 4.7 Herramientas | ~~Especificar las bibliotecas, sus versiones y el hardware de cómputo (GPU)~~ **Resuelto el 10/12/2026 (D69):** NumPy, SciPy y PyTorch en Python; lme4 [37] y pbkrtest en R para el modelo mixto; versiones fijadas en un archivo de dependencias al iniciar la implementación; GPU de 5.2. | |

| P18 | 4.5 | Seleccionar y citar la fuente con resultados de TRCA en BETA con ventana de 1 s | Sustituye a la reimplementación de TRCA (D47). No se pudo verificar en `Papers/fnins-14-00627.pdf` (PDF protegido) que [3] reporte TRCA con 1 s. |
| P19 | 4.5 | Citar una fuente con la duración típica de una sesión completa de registro EEG de 64 canales (preparación de electrodos, registro y descansos) | Añadido el 10/12/2026 (D59). Ninguna fuente local cuantifica la preparación (ver sección K). Hasta cerrarla, solo se puede reportar la cota inferior de 2,1 min por sujeto. |
| P20 | 4.7.6 | ~~Citar una referencia metodológica de modelos lineales mixtos con efectos aleatorios cruzados y de la aproximación de Kenward-Roger~~ **Resuelto el 10/12/2026 (D69):** [33] Baayen *et al.* (2008) y [34] Kenward y Roger (1997), verificados en Crossref. | |

| P17 | 4.1 | Agregar la referencia metodológica IEEE que respalde la clasificación del tipo y del nivel de investigación | Usar el manual de metodología que exija o recomiende la UNI (p. ej. el texto de metodología del curso). No se ha citado ninguno para no inventar la fuente. |

Resueltos: P15 (30/11/2026, sección 4.7; ver sección J), P01 (30/11/2026), P14 (30/11/2026, ver D9), P02, P04, P05, P06 y P07 (redactados en 1.2 con [6]–[15] el 29/11/2026; ver la sección F), P13 (ventana deslizante con paso de 0,2 s; BETA S1–S15 solo como prueba), P12 (filtro 5–100 Hz, notch de 50 Hz y z-score por canal), P03 (se eliminó la afirmación sobre las armónicas en FBCCA), P08 (D1: Transformers), P09 (ITR: Wolpaw et al. [30]), P10 (bloques: Benchmark [1] y BETA [3]) y P11 (ventana de 2 s).

---

## D. Secciones vacías (marcadores `[Redacción correspondiente a ...]`)

| Sección | Contenido esperado |
|---|---|
| 5.1 Cronograma | Diagrama de Gantt sobre las siete etapas de 4.8 (D47). |
| 5.2 Presupuesto | **Costo computacional redactado (D43, D44; recalculado por D47 y D55; piloto eliminado por D56).** Faltan los montos: equipo de cómputo, energía, horas-hombre y bibliografía. |
| 5.3 Financiamiento | Autofinanciado u otra fuente. |
| ANEXOS | Matriz de consistencia (si se exige), descripción de Benchmark y BETA, etc. |

---

## E. Erratas restantes (NO corregidas; requieren autorización)

| # | Ubicación | Texto actual | Observación |
|---|---|---|---|
| E7 | 1.2.1 | ~~"yadav et al", "Riascos, et al", "Karikari, et al"~~ | **Corregida el 30/11/2026:** "Yadav *et al.* [18]", "Riascos *et al.* [16]", "Karikari *et al.* [17]". |
| E8 | 1.2.1 | ~~Punto que corta la oración~~ | **Corregida el 30/11/2026:** "…[17], existe…" y "Yadav *et al.* [18] mencionan…" (plural por *et al.*). |
| E9 | 1.2 | ~~"Descripción. del Problema"~~ | **Corregida el 30/11/2026** en el índice y en el título. |
| E10 | Índice | ~~"1.1 Diagnostico"~~ | **Corregida el 30/11/2026:** "1.1 Diagnóstico". |
| E12 | Título del Cap. I (PDF) | "PROBLEMА" | En el PDF la "А" es cirílica; ya se transcribió con "A" latina. |
| E14 | 1.2.2.1 | ~~"adquisición ?"~~ | **Corregida el 30/11/2026:** "adquisición?". |
| E15 | 3.2 | ~~Faltan definiciones~~ **Resuelta el 30/11/2026**: definiciones 7 a 13 añadidas (D31). | LDA sigue sin uso en el texto y sin cita. |
| E16 | 1.1 | ~~Espaciado~~ | **Corregida el 30/11/2026:** "electroencefalográficas (EEG)" y "mediante procesamiento"; además se normalizaron dos espacios dobles en 1.2 y 1.2.3.2. |
| E17 | 3.1 | ~~Sin citas~~ **Resuelta el 30/11/2026** con citas en BCI, EEG, preprocesamiento, PSD y STFT (D31). | La viñeta de segmentación temporal sigue sin cita específica. |

---

## F. Referencias (enlaces se mantienen por ahora)

> **Sexta renumeración (07/12/2026):** al eliminar WaveNet de 3.2 (D47), su referencia [28] dejó de citarse y se retiró; [29]–[32] pasaron a [28]–[31] (Vaswani [28], Wolpaw [29], CRISP-ML(Q) [30] y el sitio de Tsinghua [31]). Las demás secciones de esta hoja conservan la numeración anterior.

> **Nueva referencia (10/12/2026, D48):** [32] implementación pública de TEGAN (github.com/YudongPan/TEGAN), citada por primera vez en 4.7.3; se verificó su código (`Model/TEGAN.py`, `Train/TEGAN_Trainer.py`). El texto de [4] se verificó con el preprint de arXiv (v5); la versión publicada es *Cognitive Neurodynamics*, 2024, doi: 10.1007/s11571-024-10134-9 (pendiente decidir cuál citar).

> **Nuevas referencias (10/12/2026, D51):** [33] Nadeau y Bengio (2003, *Machine Learning*) y [34] Bouckaert y Frank (2004, PAKDD, LNCS 3056), citadas por primera vez en 4.7.6. **Pendiente verificar con los PDF** los datos bibliográficos (volumen, páginas y DOI) y la forma exacta de la corrección de la varianza antes de dar la referencia por cerrada.

> **Quinta renumeración (30/11/2026):** al citar Benchmark, BETA y otras fuentes en la primera oración de 1.2 (P01) y al añadir seis fuentes nuevas, todas las referencias se renumeraron por primera aparición. Las secciones A–E y H ya usan la numeración nueva; la bitácora (G) conserva la vigente en cada fecha.

> **Cuarta renumeración (30/11/2026):** al citar cinco papers de `papers/` en 1.2.1 (después de [14]), Aznan *et al.* 2019 pasó de [21] a [15], se insertaron [16]–[19] y las anteriores [15]–[20] pasaron a [20]–[25]; Wang *et al.* pasó de [22] a [26]. Las secciones A–E y H ya usan la numeración nueva; la bitácora (G) conserva la vigente en cada fecha.

> **Renumeración (28/11/2026):** al citar CRISP-ML(Q) en 4.3 como [7], Wolpaw et al. pasó de [7] a [8] y el sitio de Tsinghua de [8] a [9], para respetar el orden IEEE de primera aparición. **Segunda renumeración (29/11/2026):** al citar TRCA en 4.5 como [8], Wolpaw et al. pasó a [9] y el sitio de Tsinghua a [10]. La bitácora (sección G) conserva la numeración vigente en cada fecha. El auditor verifica ese orden automáticamente. **Tercera renumeración (29/11/2026):** al redactar P02 y P04–P07 en 1.2, que aparece antes de 1.2.1, se insertaron diez fuentes nuevas como [1]–[10] y las anteriores [1]–[10] pasaron a [11]–[20]. Las demás secciones de esta hoja ya usan la numeración nueva.

| Ref. | Enlace actual | Pendiente para la versión final |
|---|---|---|
| [1] | doi: 10.1109/TNSRE.2016.2627556 | Benchmark (Wang et al., 2017). Datos tomados de la lista de referencias de [21]; **el artículo original no está en `Papers/`**: verificar el número de fascículo. |
| [2] | doi: 10.1109/TNSRE.2024.3366930 | Ding *et al.*, 2024 (EEG-ME). **Verificado con el PDF**; páginas 875–886 según el PDF (12 páginas). Citado en 1.2.1. |
| [3] | doi: 10.3389/fnins.2020.00627 | BETA (Liu et al., 2020). **Verificado con el PDF** en `Papers/fnins-14-00627.pdf`. |
| [4] | arXiv:2301.05599 | Pan *et al.* (TEGAN). **Verificado con el PDF**; el PDF es un preprint enviado a Elsevier, sin revista confirmada. Citado en 1.2.1. |
| [5] | arXiv:2506.01284 | Wang *et al.*, 2025 (SSVEP sin calibración). Texto tomado de `outputs/tema_how-long-does-eeg-data-acquisition...`; se usa para "una hora o más" de calibración y para la definición de TRCA. |
| [6] | doi: 10.1109/TNSRE.2024.3404432 | SSVEP-DAN (Chen *et al.*, 2024). Respalda que el CCA es un método sin entrenamiento. Solo resumen e introducción; fuente secundaria para CCA: conviene añadir el artículo original del CCA. |
| [7] | doi: 10.3390/app12168274 | Wu *et al.*, 2022 (FBCCA sin datos de entrenamiento). Solo resumen; añadir el original de FBCCA (Chen *et al.*, 2015). |
| [8] | doi: 10.1088/1741-2552/ab6a67 | Ravi *et al.*, 2020 (CNN dependiente e independiente del usuario). Cifras tomadas del resumen (conjunto 1, ventana de 1 s); verificar con el PDF. |
| [9] | doi: 10.1016/j.neunet.2023.04.045 | SSVEPformer (Chen *et al.*, 2023). Verificado con el resumen del preprint. |
| [10] | doi: 10.1109/ACCESS.2024.3442235 | Wahab *et al.*, 2024. Solo resumen; IEEE usa *et al.* por tener 8 autores. |
| [11] | doi: 10.1016/j.jneumeth.2020.108885 | Lashgari *et al.*, 2020 (revisión de aumento de datos en EEG). Verificado con el resumen. |
| [12] | doi: 10.1109/TNSRE.2023.3323351 | Mai *et al.*, 2023 (PLTS). Verificado con el resumen; ver Q15. |
| [13] | doi: 10.53375/ijecer.2023.370 | Figueiredo *et al.*, 2023 (GAN para SSVEP). Verificado con el resumen. |
| [14] | doi: 10.24425/mms.2026.3052 | Wiszniewski *et al.*, 2026 (GAN frente a difusión). Solo resumen; verificar volumen y páginas. |
| [15] | doi: 10.1109/LRA.2021.3056355 | Bird *et al.*, 2021 (GPT-2 para EEG sintético). Verificado con el resumen. |
| [16] | esann.org/…/ES2024-4.pdf | Formato IEEE completo (autores, título, ESANN 2024, páginas). |
| [17] | sci-net.xyz/10.1007/s12551-023-01138-6 | Enlace oficial `https://doi.org/10.1007/s12551-023-01138-6` y formato IEEE. |
| [18] | sci-net.xyz/10.1007/s11042-023-15653-x | Enlace oficial `https://doi.org/10.1007/s11042-023-15653-x` y formato IEEE. |
| [19] | ieeexplore-ieee-org.uni.lookproxy.com/… | Enlace oficial `https://ieeexplore.ieee.org/document/9385317` y formato IEEE. |
| [20] | arXiv:1901.07429 | Aznan *et al.*, 2019. **Verificado con el PDF** en `papers/`. Criterio de validación de OE2 en 4.7. |
| [21] | arXiv:2007.11544 | Aznan *et al.*, 2020 (SIS-GAN). **Verificado con el PDF** en `papers/`; citado en 1.2.1. Preprint: completar si se publicó. |
| [22] | doi: 10.34133/cbsystems.0379 | Yue *et al.*, 2025 (BGMix y AETF). **Verificado con el PDF**. Citado en 1.2.1. |
| [23] | arXiv:2603.12296 | Wang *et al.*, 2026 (survey con marco de evaluación de datos sintéticos, Sec. IV). Verificado con el PDF; IEEE usa *et al.* por tener 9 autores. |
| [24] | doi: 10.1109/TAU.1967.1161901 | Welch, 1967 (método de Welch para la PSD). Metadatos verificados por búsqueda web; PDF no disponible en `papers/`. Citado en 3.1. |
| [25] | doi: 10.1109/PROC.1977.10770 | Allen y Rabiner, 1977 (STFT). Metadatos verificados por búsqueda web; PDF no disponible. Citado en 3.1. |
| [26] | doi: 10.1109/TBME.2017.2694818 | TRCA (Nakanishi et al., 2018). Datos tomados de la lista de referencias de [21]; el artículo original no está en `Papers/`: verificar el número de fascículo. |
| [27] | doi: 10.1088/1741-2552/aace8c | Lawhern *et al.*, 2018 (EEGNet). Metadatos verificados por búsqueda web. Citado en 3.2. |
| [28] | arXiv:1609.03499 | van den Oord *et al.*, 2016 (WaveNet). Verificado por búsqueda web. **Es el artículo original de audio**: no se halló una fuente que use WaveNet como clasificador SSVEP. Citado en 3.2. |
| [29] | arXiv:1706.03762 | Vaswani *et al.*, 2017 (Transformer). Verificado por búsqueda web. Citado en 3.2. |
| [30] | doi: 10.1016/S1388-2457(02)00057-3 | Fórmula del ITR (Wolpaw et al., 2002). Datos tomados de la lista de referencias de [21]; verificar el número de fascículo. |
| [31] | doi: 10.3390/make3020020 | CRISP-ML(Q) (Studer et al., 2021), citado en 4.3. Metadatos reutilizados de la tesis SipánGPT de este repositorio (TESIS.md, verificada en su Hito 21). |
| [32] | bci.med.tsinghua.edu.cn/download.html | Sitio de descarga (verificado el 28/11/2026, HTTP 200). Respalda los datos del Readme de Benchmark citados en 4.6. |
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

| 30/11/2026 | 4.7 | "…así como la relación señal-ruido (SNR)… según las definiciones de [16] [[P14…]]." | Criterio de Aznan *et al.* [21] y seis características: PSD por clase con picos en la frecuencia de estimulación y armónicos, distancia euclídea espectral [9], SNR [16], [9], Wasserstein y PCA [9], autocorrelación y correlación entre canales [22], y utilidad para clasificación [21] |
| 30/11/2026 | Referencias | [1]–[20] | Se añaden [21] Aznan *et al.* y [22] Wang *et al.* |
| 30/11/2026 | 1.2.1 | Tres párrafos con [11]–[14] | Se añaden tres párrafos de antecedentes: Aznan *et al.* [15] y SIS-GAN [16], TEGAN [17] y SSVEP-DAN [1], EEG-ME [18] y BGMix/AETF [19] |
| 30/11/2026 | Referencias | [1]–[22] | Se insertan [15]–[19]; las anteriores [15]–[20] pasan a [20]–[25] y Wang *et al.* a [26] |
| 30/11/2026 | 1.2 | "…entre 10 - 45 [[P01…]] min por sujeto por sesión…" | Promedio de unos 15 min de registro neto (8 a 24 min; 14,7 min ponderado) calculado de los protocolos de Benchmark y BETA, más el protocolo de 15 min de Pan *et al.* y la cota de "una hora o más" de Wang *et al.* |
| 30/11/2026 | 1.2.4 | (no existía) | Nueva sección: hipótesis general, H1 a H3, hipótesis nula y variables; se añadió al índice |
| 30/11/2026 | 3.1 | Párrafos sin citas; PSD y STFT vacíos | Citas en BCI, EEG y preprocesamiento; desarrollo de PSD (Welch, SSVEP, SNR) y STFT (Allen y Rabiner, SpecAugment) |
| 30/11/2026 | 3.2 | Definiciones 1 a 6 | Citas en 1, 3, 4, 5 y 6; se añaden 7 a 13 (TRCA, EEGNet, WaveNet, Transformer, aumento de datos, ITR, SNR) |
| 30/11/2026 | 4.5 | TRCA solo con todos los bloques restantes | TRCA también con 2 a 5 bloques (Benchmark) y 2 a 3 (BETA); nuevo párrafo de preentrenamiento y volumen sintético |
| 30/11/2026 | 4.7 | Traslación sin comentario de fase | Se declara la traslación convencional y la limitación de fase; TRCA y análisis complementarios en Clasificación |
| 30/11/2026 | Referencias | 26 entradas | 32 entradas; seis nuevas (Welch, Allen y Rabiner, Wang *et al.* 2025, EEGNet, WaveNet, Transformer) y renumeración por primera aparición |
| 30/11/2026 | 4.7 | "…ANOVA de medidas repetidas… [[P15…]]" | ANOVA de medidas repetidas por base y nivel de escasez (factores: condición y clasificador), Mauchly con Greenhouse-Geisser, t pareadas con Bonferroni, eta cuadrado parcial, Wilcoxon como robustez, FBCCA y TRCA con pruebas pareadas, p < 0,05 |
| 30/11/2026 | 1.1, 1.2, 1.2.1, 1.2.2.1, índice | Erratas E7–E10, E14 y E16 | Corregidas (ver sección E): citas *et al.* en IEEE, puntuación en 1.2.1, "Descripción del Problema", "Diagnóstico", "adquisición?" y espaciados |
| 01/12/2026 | 1.2.2, 1.2.2.2, 1.2.4, 2.2, 4.2, 4.5, 4.8 | Escasez por bloques por sujeto (1–6 / 1–4) | Escasez por número de sujetos de entrenamiento (4, 8, 16 y todos; subconjuntos anidados) (D12) |
| 01/12/2026 | 4.5 | Clasificador PSD sin comentario | Se declara línea base débil (resolución de 0,5 Hz frente a 0,2 Hz entre estímulos; sin fase) (D6) |
| 01/12/2026 | 4.5, 4.7 | Ventana deslizante sobre todo el periodo de estimulación (15 y 5 ventanas) | Desplazamiento circular dentro de la misma ventana de 2 s, de 0,2 a 1,0 s (misma señal fuente para todas las condiciones) (D7) |
| 01/12/2026 | 1.2.2.2, 1.2.4, 2.2, 4.5, 4.7, 4.8 | Tres condiciones | Cuatro condiciones: se añade la WGAN de [20] como generativo de referencia (D32) |
| 01/12/2026 | 1.2.4, 4.7 | ANOVA por base y nivel de escasez; ITR contrastada; TRCA con pruebas pareadas; H1 sin criterio | Un ANOVA por base (aumento × clasificador × número de sujetos), ITR descriptiva, TRCA como techo sin pruebas, TOST con ±0,62 / ±0,92 dB para H1 (D25, D33, D34) |
| 01/12/2026 | 4.4, 4.5, 4.6 | BETA S1–S15 solo como sujetos de prueba | BETA S1–S15 excluidos del estudio; muestra BETA = S16–S70 (D23) |
| 01/12/2026 | 4.5, 4.7, 4.8 | Generadores entrenados solo con los sujetos de entrenamiento de cada iteración | Preentrenamiento cruzado con la otra base y ajuste con los sujetos de entrenamiento, para Transformer y WGAN por igual (D35) |
| 01/12/2026 | 1.2.4, 4.5, 4.7 | Aumento tradicional por traslación en el tiempo (desplazamiento circular de 0,2 a 1,0 s) | Aumento tradicional por adición de ruido gaussiano sobre la ventana normalizada, DE de 0,05 a 0,2 elegida con los sujetos de entrenamiento [11]; traslación descartada por la fase [12] (D7, D27) |
| 01/12/2026 | 3.1, 4.7 | Seis canales 10-20 (P3, Pz, P4, O1, Oz, O2) adaptados desde el 10-10 | Nueve canales estándar Pz, PO3, PO5, PO4, PO6, POz, O1, Oz y O2 [3], sin adaptar posiciones (D16, D19) |
| 01/12/2026 | 4.5, 4.7 | Se extraía la ventana de 2 s y después se filtraba | Se filtra el ensayo completo (fase cero, como en [3]) y después se extrae la ventana de 2 s (D22) |
| 01/12/2026 | 1.2.4, 4.7 | ANOVA de medidas repetidas con PSD; margen fijo de ±0,62 / ±0,92 dB; Wilcoxon como robustez | Modelo lineal mixto (grupo y sujeto anidado) solo con EEGNet y WaveNet, contrastes planificados con Bonferroni, IC 95%, *bootstrap* por grupos; margen recalculado con ventanas de 2 s y nueve canales; criterio de memorización en H1 (D33, D34, D36) |
| 01/12/2026 | 1.2.4, 4.5, 4.7 | Aumento tradicional por adición de ruido gaussiano (DE de 0,05 a 0,2) | Aumento tradicional por PLTS [12]: ventana adicional desplazada un periodo de estimulación (Δs = fs / f), sin hiperparámetros; se declaran los 0,125 s extra y que [12] la validó con eTRCA y TDCA (D7) |
| 01/12/2026 | 1.2.4, 4.7 | Calidad de las sintéticas solo con medidas de magnitud | Se añaden tres medidas de fase en 4.7 y la fase en las variables dependientes (D9) |
| 03/12/2026 | 4.5, 4.7, 4.8 | Solo los generadores se preentrenaban con la otra base | EEGNet y WaveNet se preentrenan con la otra base en las cinco condiciones; PSD la añade a su entrenamiento (D37) |
| 03/12/2026 | 4.7 | Margen del TOST = diferencia de SNR BETA − Benchmark | Margen dentro de cada base por división en mitades de los sujetos de entrenamiento (D38) |
| 03/12/2026 | 1.2.4, 2.2, 4.5, 4.7 | Cuatro condiciones (aumento tradicional solo PLTS) | Cinco condiciones: se añade la adición de ruido gaussiano; H2 con cuatro contrastes (D39) |
| 03/12/2026 | 4.5, 4.7 | Ventana de 2 s desde el inicio del estímulo | Ventana desplazada por la latencia visual: 0,14 s en Benchmark y 0,13 s en BETA (D40) |
| 03/12/2026 | 1.2, 1.2.2.1, 1.2.3.2, 1.2.4.1, 4.5 | "…limitan el uso de frecuencias… a un rango determinado por el investigador…" | Limitación de FBCCA según [3] y escenario de decodificación entre sujetos sin calibración (D41) |
| 03/12/2026 | 5.2 | [Redacción correspondiente a 5.2 Presupuesto] | Costo computacional (10 a 40 h de GPU) y piloto; montos pendientes con marcador (D43) |
| 03/12/2026 | 4.5, 4.7 | Tres semillas por nivel promediadas por sujeto | Una única semilla fija, reportada para reproducibilidad; limitación declarada (D42) |
| 03/12/2026 | (sin cambio en el texto) | Una única semilla fija (D42, solo en la hoja de trabajo y agents.md) | Se revierte a 3 semillas por nivel (D14); PLAN_TESIS.md ya las mantenía |
| 03/12/2026 | 1.2.4.2, 4.5, 4.6, 4.7, 4.8, 5.2 | Ventana única de 2 s | Longitud de ventana como factor (0,5, 1 y 2 s); ITR con T por ventana; costo ~200 PFLOP y 10 a 55 h de GPU (D44) |
| 03/12/2026 | 4.5 | "…si el modelo propuesto supera a la WGAN… la diferencia puede atribuirse a la arquitectura" | Ventaja atribuida al enfoque generativo propuesto en su conjunto (D45) |
| 03/12/2026 | 4.7 | Memorización: distancia sintética–real más cercana frente a real–real de otro sujeto | Distancia al registro más cercano y cociente con el segundo en espacio PCA, referencia con sujetos de prueba, Fisher unilateral; nueva medida de diversidad (D46) |
| 07/12/2026 | 1.2.2.2, 1.2.3, 1.2.4, 2, 3.1, 3.2, 4.1–4.8, 5.2, Referencias | Diseño con 5 condiciones, 3 clasificadores, 2 bases evaluadas, 3 ventanas, 4 niveles de escasez, TRCA reimplementado, OE2 con TOST/Fisher y modelo lineal mixto | Alcance reducido para maestría profesionalizante: BETA evaluada y Benchmark solo para preentrenar, ventana de 1 s, niveles 4/16/44, 4 condiciones con EEGNet, OE2 con criterios descriptivos, Wilcoxon + Holm, herramienta reproducible y sujetos equivalentes; WaveNet [28] retirada (D47) |
| 10/12/2026 | Portada, índice, 1.2, 1.2.1, 1.2.2.2, 1.2.3, 1.2.4, 2, 3.1, 3.2, 4.1, 4.4, 4.5, 4.7, 4.8, 5.1, 5.2, Referencias | Generador Transformer frente a WGAN de referencia, cuatro condiciones, generadores con ventanas de 2 s, Cap. III sin subsecciones y con títulos duplicados, 5.1 vacío | Variante temporal de TEGAN como único generador (tres condiciones), entrada de 0,5 s y salida de 1 s, arquitectura y modificaciones en 4.7.3, Cap. III en 3.1.1–3.1.8, 4.7 en 4.7.1–4.7.7, cronograma de seis meses, costo de ~13 PFLOP, nueva referencia [32] y corrección de las cifras de [13] (D48) |
| 10/12/2026 | 1.2.2.2, 1.2.4, 2.2, 4.5, 4.7.3, 4.7.4, 4.8, 5.1, 5.2 | Generador ajustado con todos los sujetos de entrenamiento y aplicado a esos mismos ensayos; memorización contra la segunda mitad real más cercana (incluido el propio ensayo de origen) con referencia en sujetos de prueba; H1 con cuatro criterios | Ajuste cruzado en dos mitades de sujetos (90 ajustes, mismo costo); nuevo criterio de fidelidad pareada con la continuación real; memorización solo contra los ensayos de ajuste del generador, con referencia en los ensayos de origen; H1 con cinco criterios (D49) |
| 10/12/2026 | 1.2.4.1, 4.7.4 | Fase: diferencia circular media sintética–real < π/4 en ≥ 90% de las clases | Error de fase pareado sobre la segunda mitad frente a la dispersión entre sujetos reales (D50) |
| 10/12/2026 | 1.2.4.1, 4.5, 4.7.6, 5.2, Referencias | Wilcoxon por sujeto (n = 55) sobre la media de los tres niveles; Hodges-Lehmann; partición fija en cinco grupos | Validación cruzada repetida 3 × 5, prueba t corregida por partición [33], [34], H2 en el nivel de 4 sujetos, Wilcoxon como sensibilidad (D51) |
| 10/12/2026 | 1.2.3.2, 1.2.4.2, 4.5, 4.7.5, 4.7.6, 5.1, 5.2 | Escasez sin precisar respecto al preentrenamiento; curva de sujetos equivalentes con 3 niveles | Escasez de la base objetivo declarada, nivel 0 como ancla, curva sobre log(1 + N), sensibilidad sin preentrenamiento del clasificador (D52) |
| 10/12/2026 | 1.2.2.2, 1.2.3, 1.2.4, 2.2, 4.5, 4.7.2, 4.7.6, 5.1, 5.2, índice | Tres condiciones (sin aumento, PLTS y variante de TEGAN); H2 con dos contrastes | Cuatro condiciones con el control de recombinación intra-sujeto; H2 con tres contrastes y Holm para tres; título de 4.7.2 ampliado (D53) |
| 10/12/2026 | 4.5, 4.7.2, 4.7.6, 5.1, 5.2 | PLTS solo con un desplazamiento | PLTS 1:1 mantenida y PLTS máxima (14:1) descriptiva en el nivel de 4 sujetos (D54) |
| 10/12/2026 | 1.2.3.2, 1.2.4.2, 4.4, 4.5, 4.7.1–4.7.5, 5.2 | 40 estímulos; criterios OE2 en ≥ 90% de 40 clases; SNR con vecinas inmediatas y referencia de [3]; ITR con M = 40; 10,7 min por sujeto; ~13 PFLOP y 1 a 11 h de GPU | 8 estímulos de 8 a 15 Hz; ≥ 7 de 8 clases; SNR con vecinas a 1,2–2,0 Hz; ITR con M = 8 solo comparativa; 2,1 min por sujeto; ~3 PFLOP y 0,2 a 2,2 h de GPU (D55) |
| 10/12/2026 | 4.7.3, 5.1, 5.2 | Piloto con un grupo y una semilla; LeCam 0,6/0,90 frente a 0,3/0,99 decidido en el piloto; verificación del orden de la Bi-LSTM en el piloto; reducción de repeticiones de 3 a 2 como contingencia; mes 2 con piloto | Sin piloto; LeCam con los valores de [4]; transposición explícita en la Bi-LSTM; sin contingencia; mes 2 de preparación de datos (D56) |
| 10/12/2026 | 1.2.4.1, 4.7.1, 4.7.3, 4.7.4 | Fidelidad y fase con referencia en ensayos sueltos de otros sujetos; entrada del generador normalizada con la ventana de 1 s | Referencia en la plantilla media de la clase; entrada normalizada con sus propios 0,5 s (D57) |
| 10/12/2026 | 1.2.3.1, 3.1.1, 4.5, 4.7.4, 4.7.6, 4.8, 5.1, 5.2 | Fase justificada por la distinción entre estímulos vecinos; riesgo de techo sin regla | Fase justificada por la sincronía dentro de cada clase [12]; regla ante efecto techo con el nivel 0 (D58) |
| 10/12/2026 | 1.2.3.1, 1.2.4.2, 4.5, 5.2 | Minutos ahorrados (2,1 min por sujeto) frente a las horas de cómputo del diseño | Sujetos ahorrados como medida principal; cota inferior y costo de sesión completa (P19); cómputo por uso (D59) |
| 10/12/2026 | 4.5, 4.7.3, 4.7.4, 4.7.6, 4.8, 5.1, 5.2 | Generador ajustado 500 épocas sin criterio de parada | Checkpoint por validación interna con el margen de fidelidad; variante solo preentrenada descriptiva (D60) |
| 10/12/2026 | 4.5, 4.6, 4.7.3, 4.7.6, 5.1, 5.2 | Una extracción de 4 sujetos por partición; prueba t corregida por partición [33], [34] | Cuatro extracciones de 4 sujetos por partición; modelo lineal mixto con sujeto y extracción cruzados, Kenward-Roger y efecto mínimo detectable simulado (D61) |
| 10/12/2026 | 1.2.3.1, 1.2.3.2, 1.2.4.2, 4.5, 4.7.2–4.7.5, 4.7.7, 4.8, 5.1, 5.2 | EEGNet sin protocolo y con épocas fijas; primera mitad sintética supuesta real; regla de techo sobre sujetos de prueba; plantilla con la mitad de ajuste; OE1 sin criterios de aceptación | Ronda 1 de revisión de fondo (D62–D66) |
| 10/12/2026 | 4.4, 4.5, 4.7.3, 4.7.4, 4.7.6, 4.7.7, Referencias | PSD y SNR sobre la ventana compuesta; SNR con percentiles de 4 sujetos; sujetos equivalentes sin incertidumbre; P16 y P20 abiertos; [16]–[19] como enlaces no oficiales; [33]–[34] para la prueba t | Ronda 2 de revisión de fondo (D67–D69); referencias renumeradas a [33]–[37] |
| 10/12/2026 | Portada, 1.2, 1.2.2.1, 3.1.1, 3.1.5, 3.2, 4.5, 4.6, 4.7.2, 4.7.6, Referencias | Título con "muestras"; CCA/FBCCA con fuentes secundarias; BCI definida con [4]; sin aspectos éticos; participantes comunes no verificados; solo modelo lineal | Ronda 3 de revisión de fondo (D70–D72); referencias renumeradas (39 en total) |
| 10/12/2026 | 1.2.1, 1.2.4.1, 3.1.8, 3.2, 4.5, 4.7.5, 5.1 | Antecedentes sin brecha; nulas bilaterales; hipótesis general monótona; términos operativos sin definir; ITR sin regla de cálculo; curva de sujetos equivalentes sin casos límite | Ronda 4 de revisión de fondo (D73–D74) |

## H. Qué se tiene que hacer (orden sugerido)

1. Cerrar P16 (bibliotecas, versiones y GPU).
2. Conseguir los PDF de [16]–[19] y de las fuentes de Benchmark, BETA, FBCCA, TRCA, EEGNet y WaveNet en la carpeta de evidencias.
3. Cerrar P01, P02 y P04–P07 en 1.2 con citas IEEE.
4. Cerrar P17 (referencia metodológica de 4.1–4.2).
5. Cap. III: reestructurado el 10/12/2026 (D48); títulos duplicados de PSD y STFT fusionados en 3.1.4.
6. Cap. V: cronograma, presupuesto y financiamiento.
7. Erratas E7–E16: cerradas el 30/11/2026 (E12 ya estaba transcrita); enlaces oficiales y formato IEEE de las referencias (sección F).
8. Después de cada cambio: `python scripts/build_plan_tesis_docx.py`, luego `python scripts/audit_style_grammar.py --perfil plan_eeg`, y un commit.

---

## I. Propuesta para los niveles de escasez (OE4, Q3, P10)

**Objetivo:** OE4 busca saber *cuánto* ayuda el aumento según la cantidad de datos reales. La
hipótesis habitual en la literatura es que el beneficio es mayor cuando hay pocos datos reales y
disminuye cuando hay muchos. Para mostrarlo se necesita una **curva de aprendizaje**: exactitud (e
ITR) frente a la cantidad de datos reales, con una curva por condición (sin aumento, traslación y
Transformer) y FBCCA como línea horizontal de referencia.

**Datos de partida (verificados el 28/11/2026 con el Readme de Benchmark y el PDF de BETA [3]):**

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

---

## J. Métodos estadísticos de los papers (insumo para P15)

| Fuente | Qué compara | Prueba y corrección | Nivel |
|---|---|---|---|
| BETA [3] | ITR y exactitud entre métodos | ANOVA de una vía de medidas repetidas (factor intra-sujeto: método); corrección de Greenhouse-Geisser si Mauchly rechaza la esfericidad; *post hoc* con t pareadas y ajuste de Bonferroni; eta cuadrado parcial como tamaño del efecto; Mann-Whitney U para comparar grupos de sujetos | p < 0,05 |
| Ding *et al.* [2] (EEG-ME) | Exactitud e ITR con y sin el aumento, por longitud de ventana | t pareada; si hay efecto principal, *post hoc* con Bonferroni | p < 0,05 |
| Yue *et al.* [22] (BGMix) | Exactitud con y sin BGMix | Wilcoxon de rangos con signo en la base I; t pareada en la base II | p < 0,05 y p < 0,01 |
| SSVEP-DAN [6] | Exactitud e ITR entre esquemas de alineación (promedio de diez repeticiones) | Wilcoxon de rangos con signo | p < 0,05 |
| Pan *et al.* [4] (TEGAN) | Exactitud e ITR con señal original y aumentada, por longitud | t pareada | p < 0,05, 0,01 y 0,001 |
| Aznan *et al.* [20], [21] | Exactitud por sujeto y entre sujetos | **Sin prueba de hipótesis**: media y desviación estándar de cinco o diez semillas con las mismas particiones | no aplica |
| Wiszniewski *et al.* [14] | Calidad de señales generadas | **Sin prueba de hipótesis**: distancias (euclídea y Wasserstein), SNR y PCA descriptivos | no aplica |

**Resumen.** Todos los que prueban hipótesis usan 0,05 como nivel de significancia. Los trabajos con varios métodos (BETA y EEG-ME) emplean ANOVA o t pareada con Bonferroni; los que comparan pares de condiciones usan t pareada o Wilcoxon de rangos con signo. Los trabajos de generación (Aznan y Wiszniewski) solo reportan estadísticos descriptivos.

**Propuesta para 4.7 (no redactada; confirmar):** ANOVA de medidas repetidas con la condición de aumento como factor intra-sujeto (y el clasificador como segundo factor), esfericidad de Mauchly con corrección de Greenhouse-Geisser, *post hoc* con t pareadas y Bonferroni, eta cuadrado parcial como tamaño del efecto, Wilcoxon de rangos con signo como prueba de robustez y p < 0,05. Queda por decidir si se verifica la normalidad (los papers no la reportan).

**Hallazgo útil para OE2:** Ding *et al.* [2] no usan armónicos por encima de 50 Hz porque la SNR es baja en Benchmark y BETA, lo que respalda el rango de 5 a 50 Hz de la distancia espectral en 4.7.

---

## K. Cálculo del tiempo de adquisición por sujeto (P01)

Se considera solo el tiempo neto de ensayos (señal de atención, estímulo y reposo), sin preparación de electrodos ni descansos entre bloques, que los papers no cuantifican.

| Base | Protocolo (fuente) | Ensayo | Total por sujeto |
|---|---|---|---|
| Benchmark (35 sujetos) | 6 bloques x 40 ensayos; 0,5 s de señal + 5 s de estímulo + 0,5 s de reposo [1], [2] | 6 s | 240 x 6 = 1440 s = **24,0 min** |
| BETA S1 a S15 (15 sujetos) | 4 bloques x 40 ensayos; 0,5 s + 2 s + 0,5 s [3] | 3 s | 160 x 3 = 480 s = **8,0 min** |
| BETA S16 a S70 (55 sujetos) | 4 bloques x 40 ensayos; 0,5 s + 3 s + 0,5 s [3] | 4 s | 160 x 4 = 640 s = **10,7 min** |
| Pan *et al.* [4] | 15 bloques x 12 ensayos; 1 s de señal + 4 s de estímulo | 5 s | 180 x 5 = 900 s = **15,0 min** |

- BETA ponderado: (15 x 480 + 55 x 640) / 70 = 605,7 s = 10,1 min.
- **Promedio ponderado Benchmark + BETA:** (35 x 1440 + 70 x 605,7) / 105 = 883,8 s = **14,7 min**. Promedio simple de las tres bases (24,0; 10,1; 15,0): 16,4 min.
- Cota cualitativa: Wang *et al.* [5] indican que TRCA con 5 ensayos por clase en 40 clases puede tomar una hora o más. Es una afirmación del artículo, no un cálculo.
- El texto original decía 10 a 45 min. El máximo calculado solo con ensayos es 24 min; el resto del rango original correspondería a preparación y descansos, que ninguna fuente cuantifica.
- Aznan *et al.* (20, 21) describen su recolección en un trabajo previo no disponible; Yue *et al.* [22] repite el protocolo de Pan *et al.* con 4 s de estímulo (12,0 min sin la señal de atención).
