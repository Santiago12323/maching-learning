import json
import os

# Configuración de rutas
CARPETA = 'train'
RUTA_JSON = os.path.join(CARPETA, '_annotations.coco.json')

def renombrar_dataset():
    # 1. Cargar el archivo JSON
    if not os.path.exists(RUTA_JSON):
        print(f"Error: No se encontró el archivo JSON en {RUTA_JSON}")
        return

    with open(RUTA_JSON, 'r') as f:
        data = json.load(f)

    # 2. Identificar qué imágenes tienen anotaciones (son 'basura')
    # Creamos un set con los IDs de las imágenes que aparecen en la lista de annotations
    ids_con_anotaciones = {ann['image_id'] for ann in data.get('annotations', [])}

    count_basura = 0
    count_limpia = 0
    errores = 0

    print("Iniciando proceso de renombrado...")

    # 3. Iterar sobre las imágenes y renombrar
    for img in data['images']:
        img_id = img['id']
        nombre_original = img['file_name']
        ruta_antigua = os.path.join(CARPETA, nombre_original)

        # Determinar el prefijo
        if img_id in ids_con_anotaciones:
            prefijo = "basura"
            count_basura += 1
        else:
            prefijo = "limpia"
            count_limpia += 1

        nuevo_nombre = f"{prefijo}_{nombre_original}"
        ruta_nueva = os.path.join(CARPETA, nuevo_nombre)

        # Renombrar físicamente el archivo
        try:
            if os.path.exists(ruta_antigua):
                os.rename(ruta_antigua, ruta_nueva)
            else:
                print(f"⚠️ No se encontró la imagen: {nombre_original}")
                errores += 1
        except Exception as e:
            print(f"❌ Error al renombrar {nombre_original}: {e}")
            errores += 1

    print("\n--- RESUMEN FINAL ---")
    print(f"✅ Imágenes marcadas como BASURA: {count_basura}")
    print(f"✅ Imágenes marcadas como LIMPIA: {count_limpia}")
    if errores > 0:
        print(f"⚠️ Archivos no encontrados o errores: {errores}")
    print("----------------------")

if __name__ == "__main__":
    renombrar_dataset()