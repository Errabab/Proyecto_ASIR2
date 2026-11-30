# UD2 – Diseño Técnico de la Infraestructura Empresarial

---

## 2.1 Arquitectura General del Sistema

- Clientes aporta su ip 
- AWS región Irlanda
- IP elástica
- EC2 Debian 13 
- Apache + MariaDB + Python

---

## 2.2 Estructura del Proyecto

### 🔹 Área de desarrollo `/home/rabab/`

 
**Directorio: venv/**
- Entorno virtual Python aislado
- Contiene todas las dependencias instaladas
- Activación: `source ~/venv/bin/activate`

**Directorio: data/**
![estructura](/UD2/img/estrcutura1.png)
**Directorio: scripts/**
![estructura](/UD2/img/estr2.png)
![estructura](/UD2/img/requirements.png)


---

## 2.2.1 Sistema de Auditoría `auditor-web/`

- Módulos de análisis
- Generador de informes PDF
- Sistema de logs
- Conexión a BD
  
[script completo ](/scripts/Interno%20(white-box)/auditoria_interna_completa.py)
---

## 2.2.2 Seguridad `seguridad/`

- Cabeceras HTTP
- SSL/TLS
- Puertos
- WordPress


---

## 2.2.3 Web `web/`
- WordPress
- Autenticación
- Solicitudes de análisis
![img](/UD2/img/wdp.png)
---


## 2.2.4 Base de datos `db/`
- Esquemas
- Backups


---

## 2.2.5 Monitorización `monitoring/`
- Logs
- Métricas
- Alertas (correo)
![img](/UD2/img/correo.png)
---




