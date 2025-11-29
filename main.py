# main.py

import cv2
import os
from deepface import DeepFace
import time
import numpy as np

# Configuración
DATABASE_PATH = "database"
# Puedes cambiar el modelo y la métrica según prefieras (por ejemplo, model_name="Facenet")
MODEL_NAME = "VGG-Face"
METRIC_NAME = "cosine"
DISTANCE_THRESHOLD = 0.6  # Distancia límite para considerar que las caras coinciden (ajustable)

def initialize_database():
    """Asegura que la carpeta de base de datos exista."""
    if not os.path.exists(DATABASE_PATH):
        os.makedirs(DATABASE_PATH)

def capture_image(user_id, prompt="Presiona 's' para tomar la foto..."):
    """
    Inicia la cámara, muestra el feed y captura una imagen al presionar 's'.
    Retorna la imagen (NumPy array) o None si falla.
    """
    URL_DEL_CELULAR = "http://192.168.100.55:8080/video"  # Reemplaza con la URL correcta si usas IP Webcam u otra app
    cap = cv2.VideoCapture(URL_DEL_CELULAR)
    if not cap.isOpened():
        print("Error: No se pudo abrir la cámara.")
        return None

    print(f"\n--- {prompt} ---")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error al leer el frame de la cámara.")
            break

        # Mostrar el feed de la cámara
        cv2.putText(frame, prompt, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.imshow(f'Capturando Imagen para {user_id}', frame)

        # Esperar la pulsación de una tecla
        key = cv2.waitKey(1) & 0xFF
        if key == ord('s'):
            # Imagen capturada
            img_capture = frame
            break
        elif key == ord('q'):
            print("Captura cancelada.")
            img_capture = None
            break

    # Liberar el objeto de captura y cerrar la ventana
    cap.release()
    cv2.destroyAllWindows()
    return img_capture

def register_user(user_id):
    """Registra un nuevo usuario tomando una foto de su rostro."""
    initialize_database()
    
    # Intenta capturar la imagen
    img_array = capture_image(user_id, prompt=f"REGISTRO: Apunta tu rostro y presiona 's' para registrar a {user_id}")

    if img_array is not None:
        try:
            # DeepFace puede usarse para verificar si hay un rostro en la imagen antes de guardar
            # Esto es opcional, pero mejora la calidad del registro.
            faces = DeepFace.extract_faces(img_array, detector_backend='retinaface', enforce_detection=True)
            if faces:
                # Guardar la imagen en la carpeta 'database'
                filename = os.path.join(DATABASE_PATH, f"{user_id}.jpg")
                # Se guarda la imagen original, DeepFace se encargará de la alineación después
                cv2.imwrite(filename, img_array)
                print(f"✅ Usuario {user_id} registrado exitosamente en: {filename}")
            else:
                print("❌ No se detectó un rostro en la imagen. Inténtalo de nuevo.")
        except Exception as e:
            print(f"❌ Error durante la detección/guardado: {e}")

def login_user(user_id):
    """Verifica si el rostro capturado coincide con el rostro registrado del usuario."""
    initialize_database()

    # Verificar si el usuario está registrado
    registered_file = os.path.join(DATABASE_PATH, f"{user_id}.jpg")
    if not os.path.exists(registered_file):
        print(f"⚠️ El usuario {user_id} no está registrado. Por favor, regístrese primero.")
        return False

    # Capturar la imagen para el inicio de sesión
    img_login = capture_image(user_id, prompt=f"INICIO DE SESIÓN: Apunta tu rostro y presiona 's' para iniciar sesión como {user_id}")
    
    if img_login is None:
        print("❌ Inicio de sesión cancelado.")
        return False
    
    TEMP_FILE = "temp_login.jpg"
    cv2.imwrite(TEMP_FILE, img_login)

    try:
        # Intenta verificar el rostro
        result = DeepFace.verify(
            img1_path=TEMP_FILE,
            img2_path=registered_file,
            model_name=MODEL_NAME,
            detector_backend='retinaface',
            distance_metric=METRIC_NAME,
            enforce_detection=True # Forzar la detección de rostro
        )
        if os.path.exists(TEMP_FILE):
            os.remove(TEMP_FILE)

        distance = result["distance"]
        is_verified = result["verified"]
        
        print("\n--- Resultado de la Verificación ---")
        print(f"Modelo: {MODEL_NAME}, Métrica: {METRIC_NAME}")
        print(f"Distancia calculada: {distance:.4f} (Umbral: {DISTANCE_THRESHOLD:.4f})")
        print(f"¿Verificado?: {is_verified}")

        # Comprobación de la distancia para un control más estricto
        if is_verified and distance < DISTANCE_THRESHOLD:
            print(f"✅ ¡Inicio de sesión exitoso! Bienvenido, {user_id}.")
            return True
        else:
            print("❌ Fallo en la verificación facial. Acceso Denegado.")
            return False

    except ValueError as e:
        # DeepFace lanza ValueError si no detecta rostro en alguna de las imágenes
        print(f"❌ Error de detección de rostro: {e}")
        return False
    except Exception as e:
        print(f"❌ Error inesperado durante la verificación: {e}")
        return False

# --- Menú Principal ---
if __name__ == "__main__":
    print("Sistema de Inicio de Sesión Seguro con Verificación Facial")
    
    while True:
        print("\n--- MENÚ ---")
        print("1. Registrar Usuario")
        print("2. Iniciar Sesión (Verificación Facial)")
        print("3. Salir")
        
        choice = input("Selecciona una opción (1/2/3): ")
        
        if choice == '1':
            user_id = input("Introduce el ID de usuario para registrar (ej: 'juanperez'): ")
            if user_id:
                register_user(user_id)
        
        elif choice == '2':
            user_id = input("Introduce tu ID de usuario para iniciar sesión: ")
            if user_id:
                if login_user(user_id):
                    # Aquí iría el código para acceder al sistema (ej: mostrar un panel)
                    pass 
        
        elif choice == '3':
            print("Saliendo del sistema. ¡Adiós!")
            break
        
        else:
            print("Opción no válida. Inténtalo de nuevo.")