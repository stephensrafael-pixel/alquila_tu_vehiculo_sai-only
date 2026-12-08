# Alquila Tu Vehículo SAI

Aplicación web desarrollada con Python y Streamlit para registrar alquileres de vehículos y generar comprobantes en PDF.

## Funcionalidades
- Registro de datos del cliente y de la persona responsable del alquiler.
- Registro de modelo y placa del vehículo.
- Fecha y hora de entrega y devolución.
- Cálculo de tarifa estimada por días y por horas.
- Selección de modalidad de cobro y generación del comprobante PDF.

## Requisitos
- Python 3.10 o superior.
- pip.

## Instalación local

```bash
python -m venv venv
```

En Windows:
```bash
venv\Scripts\activate
```

En macOS/Linux:
```bash
source venv/bin/activate
```

Instalar dependencias:
```bash
pip install -r requirements.txt
```

Ejecutar:
```bash
python -m streamlit run app.py
```

La aplicación se abrirá en el navegador, normalmente en `http://localhost:8501`.

## Publicar en GitHub

1. Cree un repositorio vacío en GitHub.
2. Descomprima este proyecto.
3. Abra una terminal dentro de la carpeta.
4. Ejecute:

```bash
git init
git add .
git commit -m "Primera versión de Alquila Tu Vehículo SAI"
git branch -M main
git remote add origin https://github.com/USUARIO/NOMBRE-REPOSITORIO.git
git push -u origin main
```

Reemplace la URL de ejemplo por la URL real de su repositorio.

## Despliegue en Streamlit Community Cloud
1. Suba el repositorio a GitHub.
2. Ingrese a https://share.streamlit.io/
3. Conecte su cuenta de GitHub.
4. Seleccione el repositorio y el archivo principal `app.py`.
5. Pulse Deploy.

## Nota importante
Esta versión genera el comprobante PDF para descargar, pero no guarda automáticamente los registros en una base de datos. Los datos ingresados se procesan durante la sesión de la aplicación. Para uso comercial real, se recomienda añadir base de datos, autenticación, copias de seguridad, control de acceso y revisión de los términos del contrato de alquiler y tratamiento de datos personales.


## Imagen del encabezado
La fotografía `mula Can-am.jpeg` se muestra en la esquina superior derecha de la aplicación. Mantenga este archivo en la misma carpeta que `app.py` para que Streamlit pueda cargarlo.
