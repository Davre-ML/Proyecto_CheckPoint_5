# Proyecto_CheckPoint_5
# 🔒 Sistema de Autenticación Facial Seguro con DeepFace

Este proyecto implementa un sistema de inicio de sesión seguro utilizando **reconocimiento facial** como método de verificación biométrica, potenciado por la librería **DeepFace**.

## Características Principales:

* **Registro de Usuarios:** Captura una imagen del rostro para almacenarla en la base de datos local.
* **Inicio de Sesión Biométrico:** Compara el rostro en vivo con la imagen registrada para otorgar acceso.
* **Detector Robusto:** Utiliza el backend de detección de rostros **RetinaFace** para una mayor precisión.

---

## ⚙️ Requisitos del Sistema

Para ejecutar este proyecto, necesitarás:

1.  **Python 3.x** (Se recomienda 3.7 o superior).
2.  Una **cámara web funcional** (integrada, USB, o un *smartphone* configurado como cámara IP).
3.  Conexión a internet la primera vez que se ejecute DeepFace para descargar los modelos de IA.

---

## 🚀 Guía de Configuración e Instalación

Sigue estos pasos para configurar el proyecto en tu máquina local.

### 1. Clonar el Repositorio

Abre tu terminal y clona el proyecto:

```bash
git clone [https://github.com/tu-usuario/FaceAuthProject.git](https://github.com/tu-usuario/FaceAuthProject.git)
cd FaceAuthProject

# Crear el entorno virtual
python -m venv venv

# Activar el entorno virtual
# En Windows (PowerShell):
.\venv\Scripts\activate
# En Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt

mkdir database
touch database/.gitkeep

cap = cv2.VideoCapture(0)

# Reemplaza la URL con la dirección IP que te proporciona la aplicación de tu celular
URL_DE_CAMARA = "http://<tu-ip-local>:<puerto>/video" 
cap = cv2.VideoCapture(URL_DE_CAMARA)

python main.py
```bash
### Para cámara externa usa IP WEBCAM (android)
### Asegurate de instalar todas las librerías correctas.
