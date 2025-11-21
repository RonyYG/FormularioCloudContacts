# CloudContacts App

## Arquitectura
- **EC2-WEB**: Servidor donde corre Flask.
- **EC2-DB**: Servidor MariaDB (puede ser otra instancia o la misma EC2 para pruebas).
- Flask se conecta a MariaDB mediante IP local o pública según configuración de AWS Security Groups.

## Grupos de Seguridad
1. **EC2-WEB**
   - Puerto 22 (SSH) desde tu IP
   - Puerto 5000 (Flask dev server) desde cualquier IP (0.0.0.0/0) para pruebas
2. **EC2-DB**
   - Puerto 3306 (MariaDB) desde IP de EC2-WEB

## Instalación y Configuración de MySQL
```bash
sudo mysql
CREATE DATABASE cloudcontacts;
CREATE USER 'webuser'@'localhost' IDENTIFIED WITH mysql_native_password BY 'ronywawalu';
GRANT ALL PRIVILEGES ON cloudcontacts.* TO 'webuser'@'localhost';
FLUSH PRIVILEGES;

