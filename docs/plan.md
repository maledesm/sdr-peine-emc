# Plan de trabajo

Único lugar con los objetivos, las tareas y las fechas del proyecto (reemplaza al Trello de la consigna original).

El proyecto es un generador peine con una SDR (bladeRF 2.0 micro xA9) para preverificar la cadena de medición de emisiones radiadas (RE) de un laboratorio de EMC y seguir su continuidad en el tiempo.

La metodología es el Aprendizaje Basado en Proyectos (ABP): el alumno aprende investigando y resolviendo un problema real mediante un proyecto, y el docente marca el camino, supervisa y corrige. Va descripta en el paper.

## Fechas

| Qué | Cuándo |
|---|---|
| Fase 1: los cinco TPs, entregados juntos (valen como primer parcial) | semana del 26-10-2026 |
| Visita al CETEM | principios de diciembre de 2026, a coordinar |
| TP7: paper a EMC Europe 2027 | 22-02-2027 |

Plan de TPs pendiente de la confirmación de Walter Gustavo Fano. Supervisa Pablo Marino Belcaguy.

## Fase 1

Cada TP es un proyecto de Overleaf (un solo `.tex`) en su carpeta de [`TPs/`](../TPs/), y se sube al Campus Virtual con su código. TP1 a TP4 van en español y TP5 en inglés.

- [ ] Invitar a los docentes al repositorio y pasarles el enlace de Overleaf de cada TP.

### TP1 · OE1 · Procedimiento de ensayo de RE
Procedimiento normativo formal, paso a paso, para el ensayo de RE en laboratorio, con la SDR como EUT en su papel de calibrador.
- [x] Versión 2.0 del RE-TP-001 (19-10). Dos calibraciones, una conducida a bajo nivel y otra irradiada que deja cada línea sobre el límite de CISPR 11 grupo 1 clase B, peine con una línea cada 10 MHz, tres alturas de antena, solo antena Bilog Hybrid, planilla y tablas con la medición del 13-10 e incertidumbre simplificada.
- [x] Geometría de calibración en vertical, con el mayor nivel de las tres alturas. La horizontal se mide con la antena transmisora acostada, para comprobar que esa polarización funciona, sin compararla con el límite.
- [x] Sin pendientes en rojo (19-10). Distancia del 13-10 confirmada en 3 m, 7 s por línea con un barrido de unos 3 s, e incertidumbre con fórmulas y una tabla para completar.
- [x] El receptor barre de 30 MHz a 1 GHz en unos 3 s (lo verificó Martín en el CETEM, barrido en el dominio del tiempo).
- [x] Versión 2.2 (22-10): software del EXP-28, objetivo inicial plano, una sola traza en la irradiada y patrón.
- [x] Versión 2.3 (26-10): incertidumbre simplificada en dB, relativa al día de referencia (U = 3,3 dB con k = 2), verificación irradiada en ±2 dB y criterio de ±3,5 dB. Ya no hacen falta los certificados del CETEM.
- [ ] Reemplazar la reposición del montaje estimada (1,5 dB) con el resultado de la prueba de repetibilidad.
- [x] Repeticiones recortadas (22-10): de 16 a 12 páginas, con una planilla de niveles en una página. La separación de la portadora pasó al TP2.
- [x] Revisión de los docentes. Versión 3.1 (26-11) con las correcciones de Pablo: objeto, distancias de CISPR y MIL-STD-461, fotos, figura 3 de CISPR 11, ejemplos de lo esperado y as run como checklist.
- [ ] Imagen de ejemplo de la pasada de verificación irradiada (anexo E), después de la medición de diciembre.

### TP2 · OE2 · Manual y procedimiento funcional de la SDR
- [x] Versión 1.0 (26-10), pensada para usarse en cualquier laboratorio, cámara o facultad: requerimientos de la consigna, equipos e instalación, cuidados, arquitectura del peine, la ventana, procedimientos de cada botón, versiones y archivos, uso en otro laboratorio, problemas frecuentes, recepción, valores preliminares y limitaciones. Versión 1.1 (26-10), corta: 7 carillas con la carátula.
- [x] Versión 2.0 (26-10): manual de la xA9 como instrumento, sin repetir el TP1 (la placa, instalación, uso desde GNU Radio, defectos, nivel y calibración, cuidados y aplicaciones), con tres gráficos de mediciones propias. 6 carillas con la carátula.
- [ ] Medir por cable con 20 y 30 MSPS y completar los valores preliminares.
- [ ] Recepción para RS, junto con el TP4. La autocalibración por lazo TX→RX quedó descartada (EXP-18).
- [x] Revisión de los docentes. Versión 3.1 (26-11), sin nombrar la tinySA y con el anexo F de la corrida de ejemplo armado.
- [ ] Corrida de ejemplo del anexo F, hecha por alguien que no haya escrito el manual (Federico del CETEM, Pablo o el LACEM), con la planilla completa y figuras de cada etapa. Es lo que falta para los 2,5 puntos de la nota.

### TP3 · OR3 · Reporte de mediciones de RE
Con los datos del CETEM del 13-10 y las mediciones que se hagan en casa o en la facultad.
- [x] Versión 1.0 (26-10): campañas de casa (12-10) y del CETEM (13-10), emisión propia, comparación con el Comb generator, repetibilidad (altura, giro de la mesa, portadoras y picos sueltos) y medición en casa, con cuatro gráficos y tres fotos. 6 carillas con la carátula.
- [ ] Comparación con CISPR 11 grupo 1 clase A, con las mediciones de diciembre de 2026 (queda como sección sin terminar). Las del 13-10 fueron con el peine a 0 dBm y no sirven para eso.
- [ ] Explicar las portadoras casi al nivel de su línea con la antena a 1 y 2 m y los picos sueltos, cuando se confirme la causa.
- [ ] Correcciones de Pablo (26-11), todas para después de diciembre: sección 5 contra CISPR 11 grupo 1 clase A con el peine calibrado, conclusiones, y confirmar si el silencio entre saltos estaba activado. Con eso se suman los 5 puntos que faltan.

### TP4 · OE4 · Procedimiento de calibración de RS
Master Procedure RS-TP-001, solo escrito (no se va a probar). La SDR es un receptor de referencia que verifica el campo de un ensayo según IEC 61000-4-3 sin tocar nada de la cadena del laboratorio. Diseño acordado con Martín el 29-11:
- Cruz de madera fija con cuatro antenas paralelas, a 25 cm del centro (los cuatro puntos del medio de la grilla de 16 del IEC). La cruz gira entera 90° con un pasador solo para cambiar de polarización.
- La xA9 lee dos antenas a la vez (RX1 y RX2). La forma del campo sale de la diferencia entre ellas, y cruzando los conectores en la caja se cancela la diferencia entre canales. El nivel (promedio) se controla con una tolerancia gruesa. Las antenas libres van a una carga de 50 Ω.
- Atenuadores de 50 dB de 2 W en cada canal (aguanta 30 V/m), caja de metal con ferrita por dentro, USB óptico y PC afuera.
- La SDR barre la banda más rápido que la permanencia del laboratorio (0,5 s) y guarda la diferencia en cada captura. Pasadas en CW, al nivel de calibración.
- Bloques: montaje, ruido de fondo, calibración del plano por el laboratorio con su sonda y patrón de la cruz (sin patrón válido), verificación (con patrón), evaluación.
- [x] Escribir el RS-TP-001 con el modelo del TP1 versión 3.1 y los pedidos de Pablo. Versión 1.0 (29-11), con 6 bloques, desvíos, incertidumbre de la forma (U = 1,3 dB) y del nivel (U = 3,7 dB), figuras 3 y 4 de la norma, maqueta de la ventana con datos simulados (`maqueta_ventana.py`) y as run en checklist.
- [ ] Pendientes del RS-TP-001: modelo de antena y cómo se alimenta la SDR con el USB óptico, tasa por canal y duración de la pasada de la SDR, ganancia de RX, variación de la ganancia entre encendidos (medir por cable) e imágenes de ejemplo después de una primera medición.

Plan original del TP4, reemplazado por este diseño el 29-11 (Martín pidió no perderlo, por si Pablo lo vuelve a pedir):
- Metodología, instrumental y secuencia: campo contra distancia (433 MHz), campo contra potencia y ensayo simplificado sobre un DUT, como en la consigna original.
- Sensores de campo cercano de la facultad: modelos, niveles de salida y frecuencias. Las puntas de campo magnético quedaron descartadas porque la SDR necesitaría un mezclador.
- Blindaje de la SDR para irradiarla con campo fuerte (idea: cubo de ferritas del CETEM). Quedó como caja de metal con ferrita por dentro.

### TP5 · OE5 · Paper, versión 1
Título tentativo: "Preverificaciones de RE con comb generator a base de SDR". En inglés, con el formato de EMC Europe (IEEE de congreso en A4, decidido el 14-11). Como parcial no tiene límite de páginas (Pablo, 26-11), y el recorte a 6 carillas queda para el TP7. Autor único, Martín, porque es su parcial, con los docentes y el CETEM en el Acknowledgment. Modelo de estilo: Romero Espinoza et al., en [`bibliografia/2_Generadores_Peine/`](../bibliografia/2_Generadores_Peine/). Modelo de formato: Solé-Lloveras et al., EMC Europe 2023, en [`bibliografia/6_Extra/`](../bibliografia/6_Extra/). Se escribe dando por hecha una última medición con todo el Master Procedure, y lo que dependa de ella queda en un cuadro rojo vacío.
- [ ] Integrar todo lo hecho: propuesta, teoría, metodología, cuidados e innovación (los tres ejercicios de la fase 2 como trabajo en curso), con la metodología ABP.
- [ ] Al menos 20 referencias de valor ([bibliografia.md](bibliografia.md)): normas (CISPR 11, CISPR 16, IEC 61000-4-3, MIL-STD-461, ECSS-E-ST-20), artículos, datasheets (bladeRF 2.0 micro, AD9361) y manuales (tinySA, receptor R&S).
- [ ] Confirmar en IEEE Xplore que no hay trabajos iguales y consultar al INTI el alcance de su calibración en EMC.
- [x] Correcciones de Pablo (26-11) que no dependen de la medición: autoría, la raíz de la incertidumbre en un solo renglón y más figuras (ventana del software, peine por cable y nivel a tres alturas).
- [ ] Correcciones de Pablo que dependen de la medición de diciembre: abstract, V.C con las 96 líneas y la comparación con el Comb generator, conclusión con la incertidumbre alcanzada, la fila de dos iteraciones de la tabla II, y aclarar en la V.B si los picos sueltos desaparecieron con el corte de 0,5 s. Con eso se suman los 5 puntos que faltan.

### EXP-27 y EXP-28 · Peine cada 10 MHz calibrado hacia CISPR 11 clase A
- [x] Flujo con 96 líneas de 50 MHz a 1 GHz, una cada 10 MHz (EXP-27, 20-10). Rehecho en el EXP-28 (22-10) con Reiniciar, conducida, irradiada con una sola traza, guardar y cargar patrón, más una versión de casa (irradiada con la tinySA) y una demo sin placa.
- [x] Nivel conducido: objetivo plano de −33 dBm, que la irradiada corrige línea por línea. Se baja con la ganancia de TX (la mínima que muestra la ventana) y la amplitud digital corrige cada línea.
- [x] Tope de corrección irradiada en 15 dB (22-10). Con 10 dB, 1 o 2 de cada 24 líneas del 13-10 no se corregían.
- [ ] Calibración conducida real con la tinySA, irradiada y verificación en casa, y patrón para la prueba de repetibilidad.
- [ ] Calibración irradiada en el CETEM con el límite de CISPR 11 como objetivo.
- [ ] Verificar con el modo de línea fija que ninguna repetición de otra línea tape a una línea débil.
- [ ] Próximo experimento en casa, por cable con la tinySA: emitir cada línea con el tono en 0 Hz, o sea justo sobre el oscilador, en lugar de corrido S (idea de Martín del 14-11). Si funciona, la imagen desaparece (la de 0 Hz cae sobre sí misma) y las copias en los armónicos impares (3C, 5C...) caen sobre líneas del peine, como con S = 10 MHz. Lo que hay que medir es si la fuga del oscilador (−37 a −51 dBc según la ganancia) y la corrección de continua de la placa vuelven inestable o incontrolable el nivel de la línea: repetir la misma línea varias veces y a varias ganancias, y comparar con el tono corrido. Si la suma de la línea y la fuga es estable en el tiempo, la calibración conducida la corrige igual que cualquier otra variación de nivel (observación de Martín). Lo único que la calibración no corrige es que cambie de una vez a otra, por ejemplo si la fase entre el tono y la fuga cambia en cada salto o si la corrección de continua de la placa ataca a la propia línea. La regla de no emitir sobre el oscilador viene de la x40 y nunca se probó en la xA9. Con nivel alto por cable, 30 dB de atenuación manual en la tinySA.

## Fase 2

### TP6 · OE7 · Medición con punta de corriente
Con Alejandro Catonar. Versión 1.0 (26-11) con las correcciones de Pablo: control de versiones, cita del método del lazo, comportamiento típico de la cuadrada y no típico de la circular, pérdida del RG58 sin descontar, escala de los gráficos, citas de las tablas y anexo A con el procedimiento como checklist.
- [ ] Foto de un JIG normalizado y curva de $Z_t$ de una punta Fischer medida con él (pedido de Pablo). Queda un recuadro de pendiente en la sección 1.2.

### TP7 · Integrador: paper para EMC Europe 2027
Evolución del TP5 para revisión de pares: resultados, pros y contras, simulación contra medición y conclusiones.

#### Antes de la visita al CETEM
- [ ] Estabilidad del peine: calentamiento, deriva y efecto de la alimentación o la batería.
- [ ] Antena y plano de tierra, para que el ensayo sea repetible (el monopolo del Comb generator no tiene plano de tierra).
- [ ] CST: la antena, el peine con la antena y los niveles de campo para RS.
- [ ] Conexión entre la SDR y la PC. En el CETEM hay una sola conexión Ethernet hecha (podría usarse un conversor de USB a Ethernet, a analizar), y pasar el USB por debajo de la puerta deja unos 10 m entre el EUT y la PC.
- [ ] Conseguir un atenuador y un divisor.

#### En la visita
- [ ] Primero un peine hasta 1 GHz con las mejoras. Si anda bien, más ancho de banda, y si no, volver a 1 GHz.
- [ ] Un RBW menor que 120 kHz, más acorde a CISPR 11, aunque la medición tarde más.
- [ ] Piso de ruido en horizontal y polarización horizontal con el monopolo de costado (el fabricante desaconseja acostar el peine).
- [ ] Mediciones estandarizadas de la variación con la altura y la frecuencia.
- [ ] Confirmar si el silencio estaba activado el 13-10 y cómo toma las trazas el receptor.
- [ ] Volver a medir el Comb generator (líneas cada 10 MHz, como el peine nuevo) en la misma geometría que la SDR y comparar solo lo irradiado: la desviación de cada línea respecto de la media irradiada de cada fuente, no el nivel. Decisión de Martín del 14-11, para la sección V.C del paper. No se mide el Comb generator por cable, porque quien verifica la cadena con un peine usa lo irradiado, y el factor de antena es inevitable con una antena barata sin caracterizar. Justamente eso es lo que la calibración irradiada de la SDR absorbe y un peine fijo no puede.

#### Ejercicios para el paper
- [ ] Calibración in situ minimizando el error cuadrático medio, guardada para seguir su variación, y repetibilidad en la misma instalación con el canal de control.
- [ ] "Teletransportación": medir un comb físico y reproducir su firma con la SDR, para que sirva de patrón.
- [ ] Emitir con potencia constante para ver qué atenúa más en el camino.

#### Factor de antena e incertidumbre
- [ ] El procedimiento de RE verifica la cadena inyectando en el cable, sin la antena, así que el factor de antena tiene que estar bien medido y ser repetible. Explorar un método alternativo al de las tres antenas.
- [ ] Incertidumbres y errores sistemáticos del ensayo y de los factores de antena, y cómo entran en el perfil del analizador.

## Hecho
- Repositorio en GitHub y búsqueda bibliográfica, con 47 papers en [`bibliografia/`](../bibliografia/) (16-10-2026).
- Repositorio reorganizado por TPs (19-10-2026).
