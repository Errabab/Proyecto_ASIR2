[Volver Atras ](../README.md)

# UD3 – Implementación del Sistema de Análisis de Seguridad Web

---

## 1. Creación de la máquina virtual

La infraestructura del proyecto ha sido desplegada en **Amazon Web Services (AWS)** mediante una instancia **EC2 con DEbian 13 **.

Parámetros principales:
- Tipo de instancia: t2.micro
- Sistema operativo: DEbian 13 
- Almacenamiento: 30 GB 
- Usuario: rabab
- Acceso por SSH

![img](/UD3/img/mv.png)
![img](/UD3/img/ssh.png)


---

## 2. Asociación de IP Elástica a la máquina virtual

Para asegurar que el servidor tenga siempre la misma dirección IP pública, se ha configurado una **IP Elástica** en AWS y se ha asociado a la instancia EC2.

Esta IP permite:
- Acceso permanente al servidor
- Uso de dominio fijo
- Estabilidad del servicio
  
![img](/UD3/img/gruposeguridad.png)
![img](/UD3/img/interfaz.png)
![img](/UD3/img/ipelastica.png)
---

## 3. Creación de los scripts del sistema

Los scripts del sistema se han desarrollado en **Python**, ubicados en el directorio:
[script completo ](/scripts/Interno%20(white-box)/auditoria_interna_completa.py)

## 4. Ejecución de los scripts

El script se ejecuta desde terminal solicitando  la URL a analizar: 
![img](/UD3/img/ejecucionS.png)

## 5. Conclusión de la unidad

En esta unidad se ha realizado correctamente:

✅ La creación de la máquina virtual  
✅ La asociación de la IP Elástica  
✅ El desarrollo de los scripts  
✅ La ejecución completa del sistema  

El sistema queda totalmente operativo para realizar auditorías de seguridad web.



---
