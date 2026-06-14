# Backend Structure
backend/
├── Dockerfile
├── requirements.txt
├── main.py (FastAPI app - punto de entrada)
├── config.py (Configuraciones)
├── database.py (Conexión BD)
├── models/ (Modelos SQLAlchemy)
│   ├── __init__.py
│   └── user.py
│   └── excel_data.py
├── schemas/ (Schemas Pydantic)
│   ├── __init__.py
│   ├── user.py
│   └── excel_data.py
├── routers/ (Endpoints)
│   ├── __init__.py
│   ├── auth.py (Login, JWT)
│   ├── users.py (CRUD usuarios)
│   └── excel.py (Upload, extracción, dashboards)
├── services/ (Lógica de negocio)
│   ├── __init__.py
│   ├── auth_service.py
│   ├── excel_service.py (Procesamiento Excel)
│   └── dashboard_service.py
├── utils/ (Utilitarios)
│   ├── __init__.py
│   └── jwt_utils.py
└── .env (Copiar desde .env.example)

Próximos pasos:
1. Implementar modelos de BD (User, ExcelData)
2. Crear routers para autenticación
3. Crear router para upload y procesamiento de Excel
4. Crear servicios de extracción y dashboards
