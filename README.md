# Proyecto Final: Catálogo de Productos con Docker y Persistencia (Equipo 7)

Aplicación web desarrollada en Python (Flask) conectada a MariaDB 11.4 mediante contenedores Docker y Docker Compose sobre Ubuntu Server 24.04 LTS.

## Requisitos Previos
* Docker Engine y Docker Compose Plugin instalados.

## 1. Configuración Inicial
Clona el repositorio y crea tu archivo de variables de entorno `.env` a partir de la plantilla:

ls
exit
ext
exit
cat << 'EOF' > README.md
# Proyecto Final: Catálogo de Productos con Docker y Persistencia (Equipo 7)

Aplicación web desarrollada en Python (Flask) conectada a MariaDB 11.4 mediante contenedores Docker y Docker Compose sobre Ubuntu Server 24.04 LTS.

## Requisitos Previos
* Docker Engine y Docker Compose Plugin instalados.

## 1. Configuración Inicial
Clona el repositorio y crea tu archivo de variables de entorno `.env` a partir de la plantilla:

    cp .env.example .env
    nano .env

## 2. Construcción y Despliegue
Construye la imagen personalizada y levanta los servicios en segundo plano:

    docker compose up -d --build

## 3. Verificación y Acceso
Comprueba que ambos contenedores estén activos y saludables:

    docker compose ps

Abre en tu navegador: `http://<IP-DEL-SERVIDOR>:8080`

## 4. Detener el Sistema
* Detener conservando los datos (recomendado): `docker compose down`
* Detener y eliminar también el volumen de base de datos: `docker compose down -v`
