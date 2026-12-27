---
title: Actualización y recuperación
linktitle: Actualización
highlight: true
weight: 2
---

Resumen en español de las [instrucciones completas (en inglés)](/additional-documentation/upgrade/).

**No actualice un acuario en funcionamiento a 7.0 RC1.** Ensaye en un controlador de repuesto con salidas aisladas, mientras el acuario mantiene sus cuidados independientes.

- Registre la versión instalada, el sistema operativo y la arquitectura. Detenga el servicio en el dispositivo de pruebas antes de copiar su base de datos. Verifique las rutas reales; para el paquete RC1 las predeterminadas son `/etc/reef-pi/config.yaml` y `/var/lib/reef-pi/reef-pi.db`.
- Conserve la tarjeta original o una imagen fuera de línea verificada, la configuración y el directorio de datos. Una copia puede contener credenciales: guárdela de forma segura, nunca en un foro público. El procedimiento detallado de [copia y restauración está en inglés](/additional-documentation/backup/).
- Compruebe la suma del paquete de prueba y la arquitectura con la [guía de instalación](/es-es/guides/install/). No cambie a la vez la versión principal del sistema operativo y la de reef-pi.
- Compruebe después del ensayo la versión, el servicio, la configuración, los temporizadores, las macros, los sensores y las alarmas. Mida las salidas con una carga inerte; una orden aceptada no demuestra el apagado real.
- Si falla, aísle las salidas, detenga el ensayo y restaure el soporte de arranque original o la imagen verificada. No abra una base de datos migrada con la versión anterior solamente porque pueda instalar un paquete antiguo.

La validación publicada de RC1 no incluye todas las migraciones y cambios de paquete in situ. Consulte la [seguridad de laboratorio](/es-es/additional-documentation/safety/) antes de cualquier ensayo.
