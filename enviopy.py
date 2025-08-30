import smtplib
import ssl
import time
from email.message import EmailMessage
from email.utils import make_msgid
import pandas as pd
from pathlib import Path
import mimetypes

# Configuración del correo
sender_email = "medioseducativos@redacademica.edu.co"
password = "ojwn oghx gpss vypq"  # Contraseña de aplicación

# Archivo de Excel y hoja
excel_file = "Directorio.xlsx"
sheet_name = "directorio"

# Imagen ecard
ecard_path = Path("ecard.jpg")

# Validación de la imagen
if not ecard_path.exists():
    raise FileNotFoundError("No se encontró la imagen 'ecard.jpg'")

# Leer Excel
df = pd.read_excel(excel_file, sheet_name=sheet_name, engine='openpyxl')

# Contexto seguro
context = ssl.create_default_context()

# Asunto del correo
subject = "🌟 1.ª clase maestra de la Ruta de Laboratorios de Medios: Transforma tu aula en un entorno transmedia"

# Enlace común
link = "https://www.youtube.com/watch?v=TW85PKXoIu4"

# Cuerpo del correo
for index, row in df.iterrows():
    email_destino = row["CORREO"]
    if pd.isna(email_destino):
        print(f"No hay correo en la fila {index}. Se omite.")
        continue

    # ID para incrustar imagen
    image_cid = make_msgid(domain="edu.co")[1:-1]

    html = f"""\
    <html>
        <body>
            <p>📣 <strong>¡Hoy inicia el ciclo Imaginarium: clases maestras para narradores escolares!</strong></p>

            <p>En el marco de la Ruta de Laboratorios de Medios Educativos 2025, abrimos un nuevo capítulo: <strong>Imaginarium</strong>, el ciclo de clases maestras para narradores escolares.</p>

            <p>Un espacio donde expertos y expertas comparten saberes que amplían la mirada, fortalecen conceptos clave y conectan a docentes y estudiantes con nuevas formas de aprender, crear y contar.</p>

            <p>Serán tres clases maestras diseñadas para inspirar, despertar ideas y aportar herramientas que enriquezcan los proyectos educomunicativos que hacen parte de la Ruta.</p>

            <p><strong>Y hoy nos encontraremos en la primera:</strong></p>

            <p><strong>Sesión 1: Aulas expandidas: crea tu ambiente de aprendizaje transmedia</strong><br>
            En esta sesión descubrirás cómo la educomunicación, desde una perspectiva transmedia, puede transformar el aula en un entorno de aprendizaje creativo.<br>
            Exploraremos herramientas y ejemplos para diseñar experiencias donde se aprende contando, creando y conectando saberes a través de múltiples plataformas.</p>

            <p>📅 <strong>Fecha:</strong> jueves 31 de julio<br>
            🕒 <strong>Hora:</strong> 3:00 p.m. a 4:00 p.m.<br>
            🔗 <strong>Conéctate a través del canal de YouTube de Red Académica:</strong> <a href="{link}">{link}</a></p>

            <p><strong>Invitada especial:</strong> Paula Colorado<br>
            Profesora de la Escuela de Artes y Humanidades de la Universidad EAFIT.<br>
            Magíster en Comunicación Transmedia, con una trayectoria enfocada en la planeación y producción de contenidos hipermediales y transmediales, siempre desde un enfoque centrado en el usuario. Ha trabajado en co-creación con comunidades, liderando estrategias de diseño y comunicación adaptadas a contextos específicos, e impulsando proyectos de innovación educativa con tecnología y metodologías de aprendizaje activo.</p>

            <p><strong>Prepárate para imaginar nuevas formas de narrar y aprender.</strong></p>

            <p>Si conoces a alguien que disfrute de estos espacios donde se cruzan la narración, la creatividad y la educación, invítale a sumarse.<br>
            <strong>¡Imaginarium es un viaje que se enriquece con más voces a bordo!</strong></p>

            <p><strong>¡Te esperamos!</strong></p>

            <div style="text-align:center; margin-top:20px;">
                <a href="{link}">
                    <img src="cid:{image_cid}" alt="Invitación" style="max-width:400px; width:100%; height:auto;">
                </a>
            </div>
        </body>
    </html>
    """

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = email_destino
    msg.set_content("Este correo requiere un cliente que soporte HTML.")
    msg.add_alternative(html, subtype='html')

    # Adjuntar imagen ecard
    with open(ecard_path, "rb") as img:
        img_data = img.read()
        mime_type = mimetypes.guess_type(str(ecard_path))[0]
        if mime_type:
            maintype, subtype = mime_type.split("/")
            msg.get_payload()[1].add_related(img_data, maintype=maintype, subtype=subtype, cid=image_cid)
        else:
            print("No se pudo determinar el tipo MIME de 'ecard.jpg'")
            continue

    # Envío con reintentos
    enviado = False
    intentos = 0
    while not enviado and intentos < 3:
        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
                server.login(sender_email, password)
                server.send_message(msg)
            print(f"Correo enviado a {email_destino}")
            enviado = True
        except Exception as e:
            intentos += 1
            print(f"Error al enviar a {email_destino} (intento {intentos}): {e}")
            time.sleep(30)

    # Espera entre correos
    time.sleep(30)

print("Todos los correos han sido procesados.")
