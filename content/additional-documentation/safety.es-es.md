---
title: Seguridad y validación de laboratorio
linktitle: Seguridad
highlight: true
weight: 4
---

El agua, la electricidad, la calefacción y la dosificación sin control pueden causar lesiones y daños materiales o a los seres vivos. No trabaje con cableado de red eléctrica bajo tensión ni improvise protecciones. Use equipos cerrados y de especificación adecuada y solicite ayuda eléctrica cualificada.

**7.0 RC1 es una versión candidata de pruebas, no un controlador con certificación de seguridad.** Las [notas publicadas](https://github.com/reef-pi/reef-pi/releases/tag/7.0-rc1) describen pruebas de software y de paquetes extraídos, no mediciones físicas independientes de una bomba ATO.

## Antes de probar

Mantenga el acuario fuera del ensayo. Use un controlador de repuesto, sensores compatibles y una carga inerte de baja tensión protegida. No conecte bombas, calentadores, equipos de red eléctrica ni otros equipos reales del acuario. Supervise la prueba y disponga de un corte de alimentación independiente. Compruebe el estado real de la salida con un instrumento adecuado, no solo con la interfaz.

## Pruebas propuestas

- Compruebe los estados del sensor normal y lleno de forma independiente. Para un ATO de una sola ejecución (One Shot) use un tiempo límite positivo adecuado al ensayo, teniendo en cuenta el muestreo y el antirrebote. Cero desactiva el límite.
- Verifique que la carga se activa solo en la condición prevista y se apaga de verdad al completarse el llenado, al vencer el límite de tiempo, al deshabilitar o detener limpiamente el servicio.
- Use una simulación segura de fallo de sensor compatible con la instalación de laboratorio; no provoque cortocircuitos ni modifique cables con tensión. Registre la lectura, el error, la medida física y el tiempo hasta el apagado.
- Verifique la interrupción y el reinicio solo en el banco aislado. Un proceso detenido no puede garantizar que una salida física quede apagada.
- Si una salida se activa de forma inesperada, no se apaga o no se puede identificar el estado, interrumpa el ensayo mediante el corte independiente. No cuente la limpieza posterior como una prueba de apagado superada.

En RC1 una orden OFF a una macro no cancela ni ejecuta la macro en sentido inverso: no la use como interbloqueo de apagado de una bomba. Las alertas son ayudas, no protección independiente.

La [guía completa de seguridad y matriz de ensayos (en inglés)](/additional-documentation/safety/) y la [guía de automatización y ATO (en inglés)](/guides/automation/) detallan el procedimiento y las limitaciones exactas de RC1. No recomendamos usar la versión candidata para un acuario desatendido.
