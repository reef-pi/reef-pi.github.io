---
title: Instalación y descargas
linktitle: Instalación
highlight: true
weight: 2
---

Este resumen en español corresponde a [reef-pi 7.0 RC1](https://github.com/reef-pi/reef-pi/releases/tag/7.0-rc1). **6.0 sigue siendo la versión estable**; RC1 es una versión candidata para pruebas de laboratorio, no una recomendación para actualizar un acuario en funcionamiento ni para usar relleno automático sin supervisión. Consulte las [instrucciones detalladas de instalación y verificación (en inglés)](/guides/install/).

## Preparar el controlador de pruebas

Use [Raspberry Pi Imager](https://www.raspberrypi.com/software/) con una tarjeta de repuesto (la grabación borra su contenido). Seleccione el modelo y el sistema operativo apropiados, un nombre de host y una cuenta únicos, la red Wi-Fi si procede y SSH con su clave pública. Verifique la identidad del servidor SSH antes de conectarse. Actualice los paquetes del sistema y habilite solo las interfaces necesarias según la [documentación de Raspberry Pi](https://www.raspberrypi.com/documentation/computers/configuration.html).

## Elegir un paquete RC1

Compruebe la arquitectura del sistema operativo con `dpkg --print-architecture` y el modelo de CPU con `uname -m`. Ambos paquetes ARM de 32 bits tienen arquitectura Debian `armhf`; no son intercambiables en todos los modelos.

| Paquete publicado | Destino |
| --- | --- |
| [pi0](https://github.com/reef-pi/reef-pi/releases/download/7.0-rc1/reef-pi-7.0-rc1-pi0.deb) | ARMv6, Pi Zero/Zero W original, 32 bits |
| [pi3](https://github.com/reef-pi/reef-pi/releases/download/7.0-rc1/reef-pi-7.0-rc1-pi3.deb) | ARMv7 o CPU compatible posterior, 32 bits |
| [piarm64](https://github.com/reef-pi/reef-pi/releases/download/7.0-rc1/reef-pi-7.0-rc1-piarm64.deb) | ARM64, Raspberry Pi OS de 64 bits compatible |
| [x86](https://github.com/reef-pi/reef-pi/releases/download/7.0-rc1/reef-pi-7.0-rc1-x86.deb) | AMD64, Debian/Ubuntu de 64 bits |

Descargue [SHA256SUMS](https://github.com/reef-pi/reef-pi/releases/download/7.0-rc1/SHA256SUMS) de la misma versión y compruebe la suma y los metadatos del paquete siguiendo el [ejemplo completo (en inglés)](/guides/install/). La versión Debian es `7.0~rc1`. Las pruebas publicadas en Pi Zero W y Pi 3 A+ (Trixie) usaron paquetes extraídos y bases de datos separadas; no acreditan una actualización real, la seguridad de las salidas físicas ni todos los modelos Pi.

Antes de instalar sobre un sistema existente, lea [actualización y recuperación](/es-es/additional-documentation/upgrade/). No conecte equipos reales; siga [seguridad y validación de laboratorio](/es-es/additional-documentation/safety/).

Después de una instalación de pruebas, compruebe el servicio y acceda desde su red privada. Cambie las credenciales predeterminadas y use la [guía breve de interfaz](/es-es/guides/quickstart/).
