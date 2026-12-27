---
author: "reef-pi contributors"
title: "Aplicación reef-pi para iOS"
linktitle: Aplicación iOS
highlight: true
weight: 11
---

reef-pi iOS es una aplicación nativa para iPhone que muestra y controla un controlador reef-pi. Se conecta directamente al controlador por la red local, con la misma API HTTP que la interfaz web. No usa servicios en la nube ni cuentas.

La aplicación es de código abierto, en [reef-pi/reef-pi-iOS](https://github.com/reef-pi/reef-pi-iOS). Todavía no está en la App Store, así que por ahora se compila con Xcode.

- Panel con lecturas de temperatura, pH y ATO, alertas, y una pantalla para cada función (iluminación, dosificación, equipos, temporizadores, macros, diario y cámara).
- Encuentra controladores por Bonjour, por código QR o por dirección. Face ID opcional antes de encender o apagar equipos. Widgets y Live Activities.
- Funciona con `http://` y una dirección IP privada o un nombre `.local`, o con `https://` después de confirmar la huella del certificado propio de reef-pi.
- No recoge datos: la dirección y la contraseña quedan en el llavero de iOS.

Instrucciones completas, en inglés: [reef-pi iOS app](/guides/ios/) y la [guía de desarrollo](https://github.com/reef-pi/reef-pi-iOS/blob/main/docs/development.md).
