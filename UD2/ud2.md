[Volver al índice general](../README.md)

# UD2 – Diseño técnico de la infraestructura empresarial segura y automatizada
![ud2](./img/ud2.png)

2. Diseño lógico y físico de la infraestructura
   En esta unidad se describe la arquitectura diseñada para realizar auditorías de seguridad automatizadas sobre sitios web WordPress. Aunque el proyecto está orientado a pequeñas y medianas empresas, la infraestructura está pensada para ser simple, económica y fácilmente replicable.

2.1 Diseño lógico
    El diseño lógico define los componentes principales del sistema y la relación entre ellos:
    🟦 Componentes principales
   1. Máquina de análisis (Debian 13)
    Donde se ejecutan los scripts de auditoría desarrollados en Python.

   2. Scripts de auditoría
    * Escaneo de puertos.
    * Análisis de cabeceras HTTP.
    * Comprobación de versión de WordPress.
    * Detección de archivos expuestos.
    * Auditoría avanzada (PDF + envío por correo).
  
   3. Servicios externos utilizados
    * APIs abiertas para geolocalización de IP.
    * Módulos WHOIS.
    * Herramientas locales como Nmap.

   4. Sitio WordPress a analizar
    Cliente potencial / demostración:
    [IES Rodrigo Caro ](https://fprodrigocaro.org/wp2020/)
    [WebGuard ](http://52.2.136.15)

   5. Servidor de correo Gmail (SMTP)
    Para enviar informes PDF a clientes.

    ---
🟩 Flujo lógico del sistema

   1. El analista introduce una IP o dominio.

   2. El sistema ejecuta:
    * Escaneo rápido (puertos y banners).
    * WHOIS.
    * GEO-IP.
    * Detección de WAF.
    * Análisis de elementos WordPress.
  
   3. Se genera:
    * Un informe TXT que aparece por terminal.
    * Un informe PDF que se envía automáticamente por correo.
  
   4. Todos los resultados se registran para documentación.
    📷 Captura 1 – SMTP Gmail
    ![ud2](./img/cap1-ud2.png)






## Referencias

### Documentación oficial
- Docker – https://docs.docker.com  
- Nmap – https://nmap.org/book/  
- OWASP ZAP – https://www.zaproxy.org  
- WPScan – https://wpscan.com  
- Nikto – https://cirt.net/Nikto2  
- Flask – https://flask.palletsprojects.com/

### Guías y documentación técnica
- OWASP Application Security Verification Standard – https://owasp.org/ASVS/  
- WordPress Hardening Guide – https://wordpress.org/documentation/article/hardening-wordpress/  
- Mozilla Observatory – https://observatory.mozilla.org/
