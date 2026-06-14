# Mintos-Analytics Setup Guide

## ✅ Pasos Completados

La estructura completa del proyecto está lista:

```
mintos-analytics/
├── docker-compose.yml      ✅ Levanta Backend + Frontend + MariaDB
├── .env.example            ✅ Plantilla de variables de entorno
├── .gitignore              ✅ Archivos excluidos de git
├── README.md               ✅ Documentación del proyecto
│
├── backend/
│   ├── Dockerfile          ✅ Image con FastAPI
│   ├── requirements.txt     ✅ Dependencias Python
│   ├── main.py             ✅ FastAPI app
│   ├── config.py           ✅ Configuraciones
│   ├── database.py         ✅ Conexión a MariaDB
│   └── STRUCTURE.md        ℹ️ Guía de carpetas
│
└── frontend/
    ├── Dockerfile          ✅ Multi-stage React build
    ├── package.json        ✅ Dependencias Node.js
    ├── public/index.html   ✅ HTML base
    ├── src/
    │   ├── index.js        ✅ Punto de entrada React
    │   ├── App.js          ✅ Componente principal
    │   └── App.css         ✅ Estilos básicos
    └── STRUCTURE.md        ℹ️ Guía de carpetas
```

## 🚀 Próximos Pasos

### 1. Crear Repositorio en GitHub

```bash
# 1. Ir a GitHub → New Repository
# - Nombre: mintos-analytics
# - Descripción: Dashboard de análisis de datos desde Excel
# - Private o Public (tu elección)
# - NO inicializar con README (ya lo tenemos)

# 2. Una vez creado, notar la URL. Será algo como:
# https://github.com/apereziba-gmail/mintos-analytics.git
```

### 2. Inicializar Git Localmente y hacer Push

```bash
cd mintos-analytics

# Inicializar git
git init

# Agregar archivos
git add .

# Primer commit
git commit -m "Initial commit: Proyecto Mintos-Analytics con estructura completa"

# Conectar con GitHub (reemplazar URL)
git remote add origin https://github.com/apereziba-gmail/mintos-analytics.git

# Cambiar branch a main (GitHub usa main por defecto)
git branch -M main

# Push
git push -u origin main
```

### 3. Levantar el Proyecto Localmente

```bash
# Clonar (opcional, ya tienes los archivos locales)
# git clone https://github.com/apereziba-gmail/mintos-analytics.git

cd mintos-analytics

# Crear archivo .env (copiar desde .env.example)
cp .env.example .env

# Levantar servicios
docker compose up --build

# En otra terminal, ver logs
docker compose logs -f
```

**URLs disponibles:**
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Frontend: http://localhost:3000
- MariaDB: localhost:3306

### 4. Verificar que Todo Funciona

```bash
# Test Backend
curl http://localhost:8000/api

# Respuesta esperada:
# {"message":"Bienvenido a Mintos-Analytics API"}
```

Abre http://localhost:3000 en el navegador. Deberías ver la página principal.

## 📋 Checklist

- [ ] Crear repositorio en GitHub
- [ ] Hacer git init + push
- [ ] Levantar con `docker compose up --build`
- [ ] Verificar http://localhost:8000/api
- [ ] Verificar http://localhost:3000
- [ ] Ver logs del backend: `docker compose logs backend`

## ❓ Dudas Comunes

**¿Cómo cambio la contraseña de la BD?**
Editar `.env`: `DB_PASSWORD=`

**¿Cómo cambio el JWT_SECRET_KEY?**
Editar `.env`: `JWT_SECRET_KEY=`

**¿Cómo veo los datos en MariaDB?**
```bash
docker exec -it mintos-mariadb mysql -u mintos_user -p mintos_db
# Contraseña: mintos_password (o la que hayas configurado)
```

**¿Cómo acceso a los logs?**
```bash
docker compose logs -f backend     # Backend
docker compose logs -f frontend    # Frontend
docker compose logs -f mariadb     # Base de datos
```

## 🎯 Desarrollo Frontend + Backend

El proyecto está configurado con hot-reload:
- Backend: Cambios en `backend/` se reflejan automáticamente
- Frontend: Cambios en `frontend/src/` se reflejan automáticamente

Solo edita los archivos y guarda. El contenedor se recarga automáticamente.

---

¡Listo para empezar a desarrollar! 🚀
