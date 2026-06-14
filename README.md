# Mintos-Analytics

Dashboard de análisis de datos extraídos desde archivos Excel con autenticación JWT.

## 🚀 Tecnologías

- **Backend**: FastAPI (Python 3.11)
- **Frontend**: React 18
- **Base de datos**: MariaDB
- **Autenticación**: JWT
- **Containerización**: Docker & docker-compose

## 📋 Requisitos Previos

- Docker & Docker Compose instalados
- Git
- Cuenta en GitHub

## 🛠️ Setup Local

### 1. Clonar el repositorio
```bash
git clone https://github.com/apereziba-gmail/mintos-analytics.git
cd mintos-analytics
```

### 2. Configurar variables de entorno
```bash
cp .env.example .env
```

**Cambiar en .env para desarrollo local:**
```
JWT_SECRET_KEY=tu-clave-secreta-super-segura
```

### 3. Levantar los servicios
```bash
docker compose up --build
```

Esto levanta:
- **Backend**: http://localhost:8000
- **Frontend**: http://localhost:3000
- **MariaDB**: localhost:3306
- **API Docs**: http://localhost:8000/docs

### 4. Ver logs
```bash
docker compose logs -f backend
docker compose logs -f frontend
docker compose logs -f mariadb
```

### 5. Parar servicios
```bash
docker compose down
```

## 📁 Estructura del Proyecto

```
mintos-analytics/
├── backend/          # FastAPI + SQLAlchemy
├── frontend/         # React + Axios
├── docker-compose.yml
├── .env.example
└── .gitignore
```

## 📚 Documentación API

Una vez levantado, accede a:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔐 Autenticación

El sistema usa **JWT (JSON Web Tokens)**:
1. Usuario se registra/login
2. Obtiene token JWT
3. Incluye token en headers de requests: `Authorization: Bearer <token>`

## 📤 Próximas Features

- [ ] Autenticación completa (Register/Login)
- [ ] Upload de archivos Excel
- [ ] Extracción y validación de datos
- [ ] Almacenamiento en MariaDB
- [ ] Dashboards visuales
- [ ] Filtros y búsquedas
- [ ] Exportación de datos
- [ ] Tests unitarios
- [ ] CI/CD con GitHub Actions
- [ ] Deploy a producción

## 📝 Licencia

MIT

## 👤 Autor

Tu Nombre

---

**Nota**: Este es un proyecto en desarrollo. Para cambios importantes, crear un branch.
