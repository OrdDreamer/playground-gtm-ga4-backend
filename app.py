"""
FastAPI додаток для GTM Server-Side container
"""
from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Dict, Any, Optional
import logging
from datetime import datetime

from config import CORS_ORIGINS, DEBUG
from gtm_handler import process_gtm_event, get_events_log, clear_events_log

# Налаштування логування
logging.basicConfig(
    level=logging.INFO if DEBUG else logging.WARNING,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="GTM Server-Side Container",
    description="Тестовий сервер для GTM Server-Side та GA4",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class GTMEvent(BaseModel):
    """Модель події від GTM"""
    event_name: str
    client_id: Optional[str] = None
    timestamp: Optional[str] = None
    # Дозволяємо додаткові поля
    class Config:
        extra = "allow"


class SimulateEvent(BaseModel):
    """Модель для симуляції події"""
    event_name: str
    data: Optional[Dict[str, Any]] = None


@app.get("/")
async def root():
    """Головна сторінка API"""
    return {
        "message": "GTM Server-Side Container API",
        "endpoints": {
            "gtm_collect": "/gtm/collect",
            "events_log": "/api/events",
            "simulate": "/api/simulate",
            "health": "/health"
        }
    }


@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}


@app.post("/gtm/collect")
async def gtm_collect(request: Request):
    """
    Endpoint для GTM Server-Side container
    Приймає події від GTM Server-Side
    """
    try:
        # Отримуємо дані з запиту
        body = await request.json()
        
        # Обробляємо подію
        result = process_gtm_event(body)
        
        if result['status'] == 'error':
            raise HTTPException(status_code=400, detail=result.get('message', 'Invalid event'))
        
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error processing GTM event: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/events")
async def get_events(limit: int = 100):
    """
    Отримати лог подій для тестування
    """
    events = get_events_log(limit=limit)
    return {
        "count": len(events),
        "events": events
    }


@app.post("/api/simulate")
async def simulate_event(event: SimulateEvent):
    """
    Симуляція server-side події
    """
    event_data = {
        'event_name': event.event_name,
        'timestamp': datetime.now().isoformat(),
        **(event.data or {})
    }
    
    result = process_gtm_event(event_data)
    return result


@app.delete("/api/events")
async def clear_events():
    """
    Очистити лог подій
    """
    clear_events_log()
    return {"message": "Events log cleared"}


if __name__ == "__main__":
    import uvicorn
    from config import SERVER_HOST, SERVER_PORT
    
    uvicorn.run(
        "app:app",
        host=SERVER_HOST,
        port=SERVER_PORT,
        reload=DEBUG
    )
