import sys
import os

# Verificar si se proporcionaron los argumentos de línea de comandos
if len(sys.argv) >= 4:
    archivo_entrada = sys.argv[1]
    tamano_bloque = int(sys.argv[2])
    archivo_salida = sys.argv[3]

else:
    print(f"CANCELADO: No se especificaron los argumentos de entrada del archivo")
    sys.exit(1)


# Función para detectar y leer el archivo con la codificación correcta
def leer_archivo_con_codificacion(archivo):
    # Intentar usar chardet para detectar la codificación automáticamente
    try:
        import chardet
        with open(archivo, 'rb') as f:
            raw_data = f.read()
            result = chardet.detect(raw_data)
            encoding = result['encoding']
            confidence = result['confidence']
            print(f"Detectada codificación: {encoding} (confianza: {confidence:.2%})")
            contenido = raw_data.decode(encoding)
            return contenido
    except ImportError:
        print("chardet no disponible, probando codificaciones comunes...")
    
    # Fallback: probar múltiples codificaciones comunes
    codificaciones = ['utf-8', 'windows-1252', 'latin-1', 'iso-8859-1', 'cp1252']
    
    for encoding in codificaciones:
        try:
            with open(archivo, 'r', encoding=encoding) as f:
                contenido = f.read()
            print(f"Codificación exitosa: {encoding}")
            return contenido
        except UnicodeDecodeError:
            continue
    
    # Si ninguna codificación funciona, intentar con errors='replace'
    print("Advertencia: No se pudo detectar la codificación exacta. Usando UTF-8 con reemplazo de errores.")
    with open(archivo, 'r', encoding='utf-8', errors='replace') as f:
        contenido = f.read()
    return contenido


# Leer el archivo de entrada con detección automática de codificación
contenido = leer_archivo_con_codificacion(archivo_entrada)

# Dividir el contenido en bloques del tamaño especificado
bloques = []
for i in range(0, len(contenido), tamano_bloque):
    bloque = contenido[i:i+tamano_bloque]
    bloques.append(bloque)

# Generacion de archivo de salida
with open(archivo_salida, 'w', encoding='utf-8') as f:
    for bloque in bloques:
        f.write(bloque + '\n')

print(f"Se procesaron {len(bloques)} bloques de {tamano_bloque} caracteres")
print(f"Archivo de entrada: {archivo_entrada}")
print(f"Archivo de salida: {archivo_salida}")
print("--------------------------------------------------------------------")
