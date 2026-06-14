from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

# Lifespan event
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🚀 Starting Mintos-Analytics Backend")
    yield
    print("🛑 Shutting down Mintos-Analytics Backend")

# Initialize FastAPI app
app = FastAPI(
    title="Mintos-Analytics API",
    description="Dashboard de análisis de datos desde Excel",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "mintos-analytics-backend"}

# API root
@app.get("/api")
async def api_root():
    return {"message": "Bienvenido a Mintos-Analytics API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
