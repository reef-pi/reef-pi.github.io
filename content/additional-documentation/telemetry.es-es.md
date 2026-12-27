---
title: Telemetría, métricas y alertas
linktitle: Telemetría
highlight: true
weight: 5
---

Resumen en español de la [guía detallada de telemetría (en inglés)](/additional-documentation/telemetry/) para la versión publicada 7.0 RC1.

## Prometheus

En Configuration → Settings → Advanced, active Enable Prometheus (la opción está desactivada por defecto), guarde y recargue el controlador aislado. La ruta `/x/metrics` no exige autenticación de sesión en RC1. Manténgala en una red privada con acceso restringido; no exponga la interfaz ni las métricas directamente a Internet.

Configure Prometheus con `metrics_path: /x/metrics` y la dirección y puerto reales del controlador, siguiendo el [ejemplo completo (en inglés)](/additional-documentation/telemetry/). Compruebe el estado de los objetivos. Si la ruta responde 404, compruebe la versión exacta, la opción guardada y la recarga del servicio. No publique credenciales ni toda la configuración.

Algunas métricas de salud, con la función habilitada, son `system_load5` (carga media de cinco minutos, no porcentaje de CPU), `system_mem_used` (porcentaje de memoria) y `system_cpu_temp` (temperatura de CPU en °C cuando la lectura es válida).

**Una consulta Prometheus correcta no demuestra una lectura reciente del sensor.** RC1 conserva el último valor de sus gauges sin añadir la hora del evento del productor; compruebe las marcas de tiempo de la fuente, los errores, el intervalo previsto y mediciones independientes. Las entradas digitales autónomas publican inicialmente y al cambiar de estado; un valor constante no demuestra un fallo ni que el sensor siga respondiendo.

## MQTT, alertas y diagnóstico

Las opciones MQTT, Adafruit IO y correo están en la sección Telemetry. Active solo los servicios necesarios, con credenciales específicas y acceso privado. El cliente MQTT de RC1 no verifica los certificados TLS del servidor, por lo que no se debe confiar en dicha configuración TLS en una red no fiable. Compruebe la recepción real de las alertas.

Enable profiling en Settings → Advanced activa la ruta autenticada de diagnóstico `/debug/pprof/` al recargar; está desactivada inicialmente, puede revelar detalles internos y añadir carga. Manténgala desactivada normalmente y utilícela solo durante ensayos privados y autenticados.

La [guía completa (en inglés)](/additional-documentation/telemetry/) contiene el ejemplo de Prometheus, nombres/unidades de métricas, diagnóstico y fuentes. Las [pruebas de seguridad](/es-es/additional-documentation/safety/) requieren verificar la salida física de forma independiente.
