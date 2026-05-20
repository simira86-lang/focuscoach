from fastapi import APIRouter

router = APIRouter()

@router.post("/events/activity")
def log_activity(data: dict):
    print(f"Activity received: {data}")
    return {"status": "received", "data": data}

@router.post("/events/heartbeat")
def heartbeat(data: dict):
    print(f"Heartbeat from device: {data}")
    return {"status": "alive"}

@router.get("/health")
def health_check():
    return {"status": "ok"}