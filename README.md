# 🧵 Comparación de Hilos en Python

Una aplicación educativa interactiva que demuestra la diferencia de rendimiento entre ejecutar descargas de forma secuencial (sin hilos) y en paralelo (con hilos).

## 📋 Descripción

Este programa es una herramienta interactiva que permite visualizar cómo el uso de **hilos (threads)** puede mejorar significativamente el rendimiento cuando se ejecutan tareas I/O-bound como descargas de archivos o requests HTTP.

### ¿Qué hace?

- **Modo Sin Hilos**: Descarga recursos de forma secuencial, esperando a que cada descarga se complete antes de iniciar la siguiente.
- **Modo Con Hilos**: Descarga los mismos recursos de forma paralela usando múltiples hilos, permitiendo que varias descargas ocurran simultáneamente.

El programa mide el tiempo de ejecución en ambos modos y muestra en tiempo real el progreso de cada descarga, permitiendo comparar la mejora de rendimiento.

## 🎯 Objetivo Educativo

Este proyecto es ideal para aprender:
- Cómo funcionan los **hilos (threading)** en Python
- La diferencia entre ejecución secuencial y concurrente
- Cómo mejorar el rendimiento en operaciones I/O-bound

## 🚀 Características

- ✨ Interfaz gráfica intuitiva (GUI con Tkinter)
- 📊 Comparación lado a lado de rendimiento
- 📝 Log en tiempo real de las operaciones
- 🔗 Descargas de URLs públicas seguras (httpbin.org)
- ⏱️ Medición automática de tiempos de ejecución

## 🛠️ Requisitos

- Python 3.7 o superior
- Bibliotecas estándar de Python (tkinter, threading, urllib)

## 📥 Instalación

No se requieren instalaciones adicionales, ya que utiliza solo bibliotecas estándar de Python.

```bash
# Simplemente asegúrate de tener Python instalado
python --version
```

## ▶️ Uso

Ejecuta el programa desde la línea de comandos:

```bash
python hilos.py
```

Se abrirá una ventana con dos botones:

1. **Ejecutar SIN hilos**: Realiza 4 descargas de forma secuencial
2. **Ejecutar CON hilos**: Realiza las mismas 4 descargas en paralelo

Observa en el log de texto cómo cambia el tiempo total de ejecución en cada caso.

## 📊 Resultados Esperados

### Sin Hilos
Aprox. **8+ segundos** (cada descarga tarda ~2s)

### Con Hilos
Aprox. **2-3 segundos** (todas las descargas ocurren en paralelo)

## 📸 Capturas de Pantalla

### Ejecución Sin Hilos
![Ejecución sin hilos](cap_1.png)

### Ejecución Con Hilos
![Ejecución con hilos](cap_2.png)

## 📚 Conceptos Clave

### Threading en Python

```python
# Crear y ejecutar un hilo
thread = threading.Thread(target=funcion, args=(argumentos,))
thread.start()

# Esperar a que termine
thread.join()
```

### Ventajas de los Hilos para I/O-Bound

- 🔄 **Mejor aprovechamiento de recursos**: Mientras un hilo espera por una respuesta de red, otros pueden continuar trabajando
- ⚡ **Mejora significativa de rendimiento**: Especialmente en operaciones de I/O como descargas HTTP
- 📈 **Escalabilidad**: Permite manejar múltiples tareas concurrentes

## ⚠️ Notas Importantes

- Los hilos en Python están limitados por el **GIL (Global Interpreter Lock)**, por lo que son ideales para tareas I/O-bound pero no para CPU-bound
- Para tareas CPU-bound, considera usar `multiprocessing` en lugar de `threading`
- Este programa usa URLs seguras de prueba (httpbin.org) para las descargas

## 🔧 Personalización

Puedes modificar el programa para:
- Cambiar el número de descargas en la constante `URLS`
- Ajustar los tiempos de espera del servidor
- Agregar más funcionalidades al log
- Implementar otras tareas I/O-bound

## 📝 Licencia

Este proyecto es educativo y de código abierto.

---

**Autor**: Proyecto educativo de Tolerante a Fallas  
**Fecha**: 2026
