# Frontend Structure
frontend/
├── Dockerfile
├── package.json
├── public/
│   └── index.html
├── src/
│   ├── index.js (Punto de entrada)
│   ├── index.css
│   ├── App.js
│   ├── App.css
│   ├── pages/ (Páginas)
│   │   ├── Login.js
│   │   ├── Dashboard.js
│   │   └── UploadExcel.js
│   ├── components/ (Componentes reutilizables)
│   │   ├── Header.js
│   │   ├── Sidebar.js
│   │   └── ExcelUpload.js
│   ├── services/ (Llamadas API)
│   │   ├── api.js (Configuración Axios)
│   │   ├── authService.js
│   │   └── excelService.js
│   ├── context/ (Context API para estado global)
│   │   └── AuthContext.js
│   └── styles/
│       └── globals.css

Próximos pasos:
1. Crear página de Login (autenticación JWT)
2. Crear página de Upload Excel
3. Crear página de Dashboards
4. Integrar con API del backend
