---
title: "7.0 RC1: guía breve de interfaz"
linktitle: Interfaz 7.0
highlight: true
weight: 2
---

Este resumen complementa la [guía completa con ejemplos visuales (en inglés)](/guides/quickstart/), basada en la versión publicada [7.0 RC1](https://github.com/reef-pi/reef-pi/releases/tag/7.0-rc1). Las imágenes de esa guía son capturas públicas anteriores de desarrollo con datos de ejemplo, no una nueva prueba física de la versión RC1. Utilice solo un controlador de repuesto y una carga inerte; lea primero la [seguridad de laboratorio](/es-es/additional-documentation/safety/).

## Inicio y panel

- Inicie sesión desde una red privada y cambie las credenciales. En Configuration → Settings puede elegir el nombre del controlador y activar solo los módulos que vaya a probar. Después de cambiar las capacidades, guarde y recargue el controlador de pruebas desde Admin.
- En RC1 el nombre configurado no sustituye todas las etiquetas: puede seguir apareciendo Reef Tank y la marca reef-pi. Los cambios posteriores del nombre en navegación no están incluidos en RC1.
- En escritorio se navega con la barra lateral; en el móvil, con la barra inferior y More (puede aparecer traducido). Existen paneles automáticos, el panel Finish setup para funciones sin configurar y una cuadrícula de gráficos guardada por separado.
- Abra el menú del sistema, seleccione Configure y elija filas, columnas, tamaño y gráficos. Use Unassigned (Blank) para celdas vacías. Guarde y compruebe el resultado. Reset dashboard config borra la configuración local de los paneles automáticos, no la cuadrícula guardada en el servidor.

## Módulos de prueba

| Función | Primer paso en un banco aislado |
| --- | --- |
| Equipos | Elija una salida conocida; pruebe ON/OFF con una carga inerte y mida el estado real. |
| Temperaturas | Configure un sensor compatible y la frecuencia de lectura; empiece sin control activo y compare con una referencia independiente. |
| ATO | Empiece con solo sensor; verifique estados bajo/lleno. Para One Shot use un límite de tiempo positivo y mida el apagado. Vea la [guía de automatización (en inglés)](/guides/automation/). |
| Luces | Use un canal PWM conocido, no un número de pin supuesto. Empiece con un perfil fijo y medición de la salida. RC1 no incluye las mejoras posteriores de arranque y apagado del PCA9685. |
| Dosificación | Deje la bomba deshabilitada al configurar. Una calibración real requiere una prueba separada, líquido inocuo y medida independiente. |
| pH | Seleccione la entrada analógica correcta y calibre con soluciones adecuadas, esperando una lectura estable, siguiendo las instrucciones del fabricante. Mantenga el control deshabilitado. |
| Cámara | Compruebe la herramienta `libcamera-jpeg` que espera RC1. Use una escena de prueba no privada y capture localmente, sin subidas externas. |

Para instrucciones de cada formulario, capturas de escritorio/móvil y fuentes de la implementación, siga la [guía completa (en inglés)](/guides/quickstart/). No tome los estados de la interfaz como evidencia de seguridad física.
