#!/usr/bin/env python3
import nmap
import whois
import requests
import socket
import os
import smtplib
from fpdf import FPDF
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

# ============================
# MAPA DE PUERTOS
# ============================
PUERTOS_INFO = {
    21: ("FTP", "Transferencia de archivos", "ALTO", "Usar SFTP, deshabilitar FTP"),
    22: ("SSH", "Acceso remoto seguro", "MEDIO", "Usar claves, desactivar login por contraseña"),
    23: ("Telnet", "Acceso remoto sin cifrar", "CRITICO", "Cerrar inmediatamente, usar SSH"),
    25: ("SMTP", "Envio de correo", "MEDIO", "Usar autenticacion y TLS"),
    53: ("DNS", "Servidor de nombres", "MEDIO", "Restringir consultas recursivas"),
    80: ("HTTP", "Web sin cifrar", "MEDIO", "Forzar HTTPS"),
    110: ("POP3", "Recepcion de correo", "MEDIO", "Usar version segura (POP3S)"),
    143: ("IMAP", "Acceso a correo", "MEDIO", "Usar IMAPS"),
    443: ("HTTPS", "Web cifrada", "BAJO", "Mantener certificados actualizados"),
    445: ("SMB", "Compartir archivos Windows", "ALTO", "Restringir por IP o cerrar"),
    1433: ("MSSQL", "Base de datos SQL Server", "ALTO", "No exponer a Internet"),
    3000: ("WebApp/Node", "Servicios Express/NodeJS", "ALTO", "Proteger con firewall y autenticacion"),
    3306: ("MySQL", "Base de datos", "ALTO", "No exponer a Internet, usar firewall"),
    3389: ("RDP", "Escritorio remoto Windows", "ALTO", "Usar VPN, restringir IPs"),
    5432: ("PostgreSQL", "Base de datos", "ALTO", "Restringir por IP"),
    5900: ("VNC", "Control remoto", "ALTO", "Usar autenticacion fuerte y tunel SSH"),
    8080: ("HTTP-Alt", "Web alternativo", "MEDIO", "Aplicar mismas reglas que puerto 80"),
    9100: ("JetDirect", "Servicio de impresion", "MEDIO", "Cerrar si no se usa"),
}

# ============================
# 1. ENVÍO DE CORREO (NO TOCAR - FUNCIONA)
# ============================
def enviar_informe(ruta_informe):
    remitente = "esalahr535@g.educaand.es"
    contraseña = "lqdj uhid csff cjfd"  # contraseña de aplicación Gmail
    destinatario = "rababsalecahrayam@gmail.com"

    asunto = "Informe de Auditoría Interna"
    cuerpo = "Adjunto encontrarás el informe generado automáticamente."

    mensaje = MIMEMultipart()
    mensaje["From"] = remitente
    mensaje["To"] = destinatario
    mensaje["Subject"] = asunto
    mensaje.attach(MIMEText(cuerpo, "plain"))

    # Adjuntar archivo
    with open(ruta_informe, "rb") as adjunto:
        parte = MIMEBase("application", "octet-stream")
        parte.set_payload(adjunto.read())
        encoders.encode_base64(parte)
        parte.add_header("Content-Disposition", f"attachment; filename={os.path.basename(ruta_informe)}")
        mensaje.attach(parte)

    # Enviar con SMTP
    servidor = smtplib.SMTP("smtp.gmail.com", 587)
    servidor.starttls()
    servidor.login(remitente, contraseña)
    servidor.send_message(mensaje)
    servidor.quit()

    print("📧 Informe enviado correctamente.")

# ============================
# 2. ESCANEO RÁPIDO Y EFICIENTE
# ============================
def escanear(objetivo):
    print(f"\n🔍 Iniciando escaneo rápido sobre {objetivo}...\n")
    nm = nmap.PortScanner()

    # Escaneo rápido (-T4 reduce el tiempo, --top-ports 100 evita bloqueos)
    nm.scan(hosts=objetivo, ports=None, arguments="-T4 --top-ports 100 --open")

    resultados = {
        "objetivo": objetivo,
        "puertos": []
    }

    for host in nm.all_hosts():
        for proto in nm[host].all_protocols():
            puertos = nm[host][proto].keys()
            for p in puertos:
                estado = nm[host][proto][p]["state"]
                servicio = nm[host][proto][p]["name"]
                resultados["puertos"].append((p, estado, servicio))

    return resultados

# ============================
# 3. INFORMACIÓN WHOIS
# ============================
def obtener_whois(objetivo):
    """Obtiene información WHOIS del dominio/IP"""
    print("📡 Obteniendo información WHOIS...")
    try:
        data = whois.whois(objetivo)
        return str(data)
    except Exception as e:
        return f"No disponible (Error: {str(e)})"

# ============================
# 4. GEOLOCALIZACIÓN IP
# ============================
def obtener_geoip(objetivo):
    """Obtiene geolocalización de la IP"""
    print("🌍 Obteniendo geolocalización...")
    try:
        # Resolver dominio a IP si es necesario
        ip = socket.gethostbyname(objetivo)
        r = requests.get(f"http://ip-api.com/json/{ip}", timeout=5).json()
        return r
    except Exception as e:
        return {"error": str(e)}

# ============================
# 5. DETECCIÓN DE BANNERS
# ============================
def obtener_banner(ip, puerto):
    """Intenta obtener el banner del servicio"""
    try:
        s = socket.socket()
        s.settimeout(2)
        s.connect((ip, puerto))
        banner = s.recv(1024).decode(errors="ignore").strip()
        s.close()
        return banner if banner else "Sin banner"
    except:
        return "No accesible"

# ============================
# 6. ENRIQUECER PUERTOS
# ============================
def enriquecer_puertos(puertos, ip_objetivo):
    """Añade información detallada a cada puerto"""
    print("\n📊 Analizando puertos detectados...")
    puertos_enriquecidos = []

    for puerto, estado, servicio in puertos:
        print(f"  Analizando puerto {puerto}...")
        banner = obtener_banner(ip_objetivo, puerto)

        # Obtener info del puerto
        if puerto in PUERTOS_INFO:
            nombre, descripcion, riesgo, recomendacion = PUERTOS_INFO[puerto]
        else:
            nombre = servicio
            descripcion = "Servicio desconocido"
            riesgo = "MEDIO"
            recomendacion = "Investigar y cerrar si no es necesario"

        puertos_enriquecidos.append({
            'puerto': puerto,
            'estado': estado,
            'servicio': nombre,
            'banner': banner,
            'riesgo': riesgo,
            'descripcion': descripcion,
            'recomendacion': recomendacion
        })

    return puertos_enriquecidos

# ============================
# 7. GENERAR INFORME PDF
# ============================
def limpiar_texto_pdf(texto):
    """Limpia texto para que sea compatible con Latin-1"""
    if isinstance(texto, (int, float)):
        texto = str(texto)
    return texto.encode('latin-1', 'replace').decode('latin-1')

def generar_informe_pdf(objetivo, puertos_enriquecidos, geo, whois_info):
    """Genera informe completo en formato PDF"""
    nombre_archivo = f"informe_auditoria_{objetivo.replace('.', '_')}.pdf"

    pdf = FPDF()
    pdf.add_page()

    # Título
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, limpiar_texto_pdf(f"INFORME DE AUDITORIA INTERNA"), ln=True, align="C")
    pdf.ln(3)

    pdf.set_font("Arial", size=11)
    pdf.cell(0, 6, limpiar_texto_pdf(f"Objetivo: {objetivo}"), ln=True)
    pdf.cell(0, 6, limpiar_texto_pdf(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"), ln=True)
    pdf.ln(5)

    # Geolocalización
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 8, "GEOLOCALIZACION", ln=True)
    pdf.set_font("Arial", size=10)
    if geo and "error" not in geo:
        for k, v in list(geo.items())[:10]:
            texto = limpiar_texto_pdf(f"{k}: {v}")
            pdf.cell(0, 5, texto, ln=True)
    else:
        pdf.cell(0, 5, "No disponible", ln=True)
    pdf.ln(5)

    # Puertos detectados
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 8, "PUERTOS DETECTADOS Y ANALISIS DE RIESGO", ln=True)
    pdf.set_font("Arial", size=9)

    if puertos_enriquecidos:
        for p in puertos_enriquecidos:
            texto = (f"Puerto {p['puerto']} ({p['servicio']}) - {p['estado']} - Riesgo: {p['riesgo']}\n"
                    f"Descripcion: {p['descripcion']}\n"
                    f"Banner: {p['banner'][:80]}\n"
                    f"Recomendacion: {p['recomendacion']}")
            pdf.multi_cell(0, 5, limpiar_texto_pdf(texto))
            pdf.ln(2)
    else:
        pdf.cell(0, 6, "No se detectaron puertos abiertos.", ln=True)

    pdf.ln(5)

    # WHOIS
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 8, "INFORMACION WHOIS (resumen)", ln=True)
    pdf.set_font("Arial", size=8)
    whois_truncado = whois_info[:1000] + "..." if len(whois_info) > 1000 else whois_info
    pdf.multi_cell(0, 4, limpiar_texto_pdf(whois_truncado))

    pdf.output(nombre_archivo)
    print(f"\n📄 Informe PDF generado: {nombre_archivo}")
    return nombre_archivo

# ============================
# 8. MAIN
# ============================
if __name__ == "__main__":
    print("=" * 60)
    print("AUDITORIA INTERNA COMPLETA (WHITE-BOX)")
    print("=" * 60)

    objetivo = input("\nIntroduce la IP o dominio a escanear: ").strip()

    # Resolver IP
    try:
        ip_objetivo = socket.gethostbyname(objetivo)
        print(f"✓ IP resuelta: {ip_objetivo}")
    except:
        ip_objetivo = objetivo

    # Fase 1: Escaneo de puertos
    print("\n" + "=" * 60)
    print("FASE 1: ESCANEO DE PUERTOS")
    print("=" * 60)
    resultados = escanear(objetivo)
    print(f"✓ Se encontraron {len(resultados['puertos'])} puertos abiertos")

    # Fase 2: Enriquecer información de puertos
    print("\n" + "=" * 60)
    print("FASE 2: ANALISIS DETALLADO")
    print("=" * 60)
    puertos_enriquecidos = enriquecer_puertos(resultados['puertos'], ip_objetivo)

    # Fase 3: Obtener información adicional
    print("\n" + "=" * 60)
    print("FASE 3: INFORMACION ADICIONAL")
    print("=" * 60)
    geo = obtener_geoip(objetivo)
    whois_info = obtener_whois(objetivo)

    # Fase 4: Generar informe PDF
    print("\n" + "=" * 60)
    print("FASE 4: GENERACION DE INFORME PDF")
    print("=" * 60)
    informe = generar_informe_pdf(objetivo, puertos_enriquecidos, geo, whois_info)

    # Fase 5: Enviar por correo
    print("\n" + "=" * 60)
    print("FASE 5: ENVIO POR CORREO")
    print("=" * 60)
    enviar_informe(informe)

    print("\n" + "=" * 60)
    print("✅ AUDITORIA FINALIZADA CON EXITO")
    print("=" * 60)
    print()