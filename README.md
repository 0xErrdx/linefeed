# Linefeed

Herramienta de procesamiento de archivos para dividir contenido en bloques de tamaño específico y generar archivos estructurados con saltos de línea.

## Descripción

Linefeed es una utilidad de línea de comandos diseñada para procesar archivos de texto dividiéndolos en bloques de caracteres de tamaño definido. Esta herramienta es especialmente útil para:

- Procesar archivos grandes de manera controlada
- Estructurar contenido para sistemas que requieren bloques de tamaño específico
- Preparar datos para migraciones o transformaciones de formato
- Normalizar archivos con codificaciones variadas

La herramienta incluye detección automática de codificación de caracteres para manejar archivos en diferentes formatos (UTF-8, Windows-1252, Latin-1, ISO-8859-1, etc.).

## Características

- **Detección automática de codificación**: Utiliza la librería `chardet` para identificar la codificación del archivo de entrada
- **Mecanismo de fallback**: Si `chardet` no está disponible, prueba con codificaciones comunes
- **División flexible**: Permite especificar el tamaño de bloque según las necesidades del proyecto
- **Manejo robusto de errores**: Incluye reemplazo de caracteres cuando no se puede detectar la codificación exacta
- **Salida estructurada**: Genera bloques separados por saltos de línea para fácil lectura

## Requisitos

- Python 3.x
- chardet (opcional, pero recomendado para mejor detección de codificación)

## Instalación

1. Clonar o descargar el repositorio
2. Instalar la dependencia opcional:

```bash
pip install chardet
```

## Uso

### Sintaxis básica

```bash
python linefeed.py <archivo_entrada> <tamaño_bloque> <archivo_salida>
```

### Parámetros

| Parámetro | Descripción | Ejemplo |
|-----------|-------------|---------|
| `archivo_entrada` | Ruta del archivo de entrada a procesar | `datos.txt` |
| `tamaño_bloque` | Número de caracteres por bloque (entero positivo) | `1000` |
| `archivo_salida` | Ruta del archivo de salida generado | `resultado.txt` |

### Ejemplos

#### Ejemplo 1: Procesar un archivo con bloques de 1000 caracteres

```bash
python linefeed.py entrada.txt 1000 salida.txt
```

#### Ejemplo 2: Bloques más pequeños para archivos con formato específico

```bash
python linefeed.py datos.csv 500 procesado.csv
```

#### Ejemplo 3: Bloques grandes para archivos de texto plano

```bash
python linefeed.py documento.txt 5000 documento_procesado.txt
```

## Comportamiento

### Detección de codificación

El script sigue este orden para detectar la codificación:

1. **Detección automática con chardet**: Si la librería está instalada, analiza el archivo y detecta la codificación más probable
2. **Prueba de codificaciones comunes**: Si chardet no está disponible, prueba con: UTF-8, Windows-1252, Latin-1, ISO-8859-1, CP1252
3. **Fallback con reemplazo**: Si ninguna codificación funciona, usa UTF-8 con reemplazo de caracteres problemáticos

### Salida

El archivo de salida contiene:
- Cada bloque de caracteres en una línea separada
- Los bloques mantienen el orden original del archivo
- El archivo de salida siempre se codifica en UTF-8

### Mensajes de consola

Durante la ejecución, el script muestra:
- Codificación detectada y nivel de confianza (si usa chardet)
- Codificación utilizada (si usa el método de fallback)
- Número de bloques procesados
- Rutas de archivos de entrada y salida

## Salida de ejemplo

```
Detectada codificación: utf-8 (confianza: 99.50%)
Se procesaron 156 bloques de 1000 caracteres
Archivo de entrada: datos.txt
Archivo de salida: resultado.txt
--------------------------------------------------------------------
```

## Casos de uso

1. **Migración de datos**: Preparar archivos grandes para sistemas de migración
2. **Procesamiento por lotes**: Dividir contenido para procesamiento paralelo
3. **Normalización de formato**: Estandarizar archivos con diferentes codificaciones
4. **Preparación para APIs**: Formatear datos para servicios que requieren bloques específicos

## Estructura del proyecto

```
linefeed/
├── linefeed.py       # Script principal de procesamiento
└── README.md         # Esta documentación
```

## Notas importantes

- El tamaño de bloque debe ser un número entero positivo
- El archivo de entrada debe existir y ser legible
- El archivo de salida se sobrescribe si ya existe
- Se recomienda usar `chardet` para mejor detección de codificación en archivos con formatos desconocidos

## Manejo de errores

El script valida:
- Presencia de argumentos de línea de comandos
- Existencia del archivo de entrada
- Validez del tamaño de bloque (debe ser convertible a entero)

Si no se proporcionan los argumentos necesarios, el script se cancela con un mensaje de error.

## Licencia

MIT License - Copyright (c) 2026
Este proyecto es de código abierto y está disponible para uso personal y comercial.

## Autor

Desarrollado por Rodrigo Gonza como herramienta de utilidad para procesamiento de archivos.


