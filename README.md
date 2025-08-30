# evento-bogota-2025-invitaciones

Script en Python para **enviar invitaciones masivas por correo electrónico** en el marco de la **Ruta de Laboratorios de Medios Educativos 2025 – Bogotá**.  
El sistema usa un directorio en Excel con correos y adjunta automáticamente una **ecard** en los mensajes.

---

## 📂 Estructura del proyecto

```
Evento_Bogota/
├── Directorio.xlsx          # Base de datos con correos de destinatarios
├── ecard.jpg                # Imagen principal de invitación
├── ecard1.jpg               # Alternativa de ecard
├── enviopy.py               # Script de envío masivo
```

---

## ⚙️ Requisitos

- Python 3.9+
- Librerías necesarias:
  - pandas
  - openpyxl
  - Librerías estándar (smtplib, ssl, email)

Instalación:
```bash
pip install pandas openpyxl
```

---

## 🚀 Uso

1. Edita el archivo `Directorio.xlsx` asegurando que tenga al menos la columna:
   - **CORREO** → destinatarios de las invitaciones.

2. Configura en `enviopy.py`:
   ```python
   sender_email = "tu_correo@gmail.com"
   password = "tu_contraseña_app"
   excel_file = "Directorio.xlsx"
   sheet_name = "directorio"
   ecard_path = Path("ecard.jpg")
   ```

3. Ajusta el asunto y cuerpo del correo si lo deseas:
   ```python
   subject = "🌟 Invitación al evento..."
   link = "https://www.youtube.com/..."
   ```

4. Ejecuta el script:
   ```bash
   python enviopy.py
   ```

Cada destinatario recibirá:
- Un correo personalizado con el asunto definido.
- La imagen `ecard.jpg` incrustada en el cuerpo del mensaje.

---

## ⚠️ Notas importantes

- Es obligatorio usar una **contraseña de aplicación** si trabajas con Gmail (no tu clave personal).
- Si el Excel tiene filas sin correo, esas serán omitidas.
- El log de salida se mostrará en consola, indicando errores o confirmación de envío.

---

## 🔮 Roadmap

- [ ] Registrar en CSV los correos enviados y fallidos.
- [ ] Plantillas dinámicas de mensajes con variables (nombre, institución).
- [ ] Compatibilidad con múltiples imágenes por correo.

---

## 📜 Licencia

Uso interno para la **Secretaría de Educación de Bogotá – Medios Educativos 2025**.  
Ajustar la licencia según políticas de la entidad.

---

*Generado automáticamente el 2025-08-30*
