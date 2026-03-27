import os
import shutil
import random

# Configuración de rutas
ORIGEN = 'train'  # Carpeta donde tienes todas las fotos actualmente
DESTINO_BASE = 'dataset/images'
TRAIN_DIR = os.path.join(DESTINO_BASE, 'train')
VAL_DIR = os.path.join(DESTINO_BASE, 'val')


def realizar_split(split_ratio=0.8):
    # 1. Crear estructura de carpetas
    for carpeta in [TRAIN_DIR, VAL_DIR]:
        os.makedirs(carpeta, exist_ok=True)

    # 2. Listar y clasificar archivos actuales
    todos_los_archivos = [f for f in os.listdir(ORIGEN) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]

    fotos_basura = [f for f in todos_los_archivos if f.startswith('basura')]
    fotos_limpia = [f for f in todos_los_archivos if f.startswith('limpia')]

    print(f"Detectadas: {len(fotos_basura)} basura y {len(fotos_limpia)} limpias.")

    def mover_archivos(lista_fotos, categoria_nombre):
        # Desordenar aleatoriamente
        random.shuffle(lista_fotos)

        # Calcular punto de corte
        limite = int(len(lista_fotos) * split_ratio)

        train_set = lista_fotos[:limite]
        val_set = lista_fotos[limite:]

        # Mover a Train
        for f in train_set:
            shutil.move(os.path.join(ORIGEN, f), os.path.join(TRAIN_DIR, f))

        # Mover a Val
        for f in val_set:
            shutil.move(os.path.join(ORIGEN, f), os.path.join(VAL_DIR, f))

        print(f"Categoría '{categoria_nombre}': {len(train_set)} a Train, {len(val_set)} a Val.")

    # 3. Ejecutar el movimiento para ambas clases
    print("Iniciando distribución...")
    mover_archivos(fotos_basura, "Basura")
    mover_archivos(fotos_limpia, "Limpia")

    print("\n--- SPLIT FINALIZADO ---")
    print(f"Estructura creada en: {os.path.abspath(DESTINO_BASE)}")


if __name__ == "__main__":
    realizar_split()