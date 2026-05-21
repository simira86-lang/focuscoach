from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import models
from datetime import datetime

router = APIRouter()

@router.post("/events/activity")
def log_activity(data: dict, db: Session = Depends(get_db)):
    event = models.ActivityEvent(
        child_id=data.get("child_id", 1),
        event_type=data.get("event_type", "TAB_SWITCH_AWAY"),
        app_name=data.get("app_name", "Unknown")
    )
    db.add(event)
    db.commit()
    db.refresh(event)
    return {
        "status": "saved",
        "event_id": event.id,
        "app": event.app_name,
        "type": event.event_type
    }

@router.post("/events/heartbeat")
def heartbeat(data: dict, db: Session = Depends(get_db)):
    return {"status": "alive", "child_id": data.get("child_id")}

@router.get("/health")
def health_check():
    return {"status": "ok"}

@router.get("/children/{child_id}/alerts")
def get_alerts(child_id: int, db: Session = Depends(get_db)):
    events = db.query(models.ActivityEvent).filter(
        models.ActivityEvent.child_id == child_id,
        models.ActivityEvent.event_type == "TAB_SWITCH_AWAY"
    ).order_by(models.ActivityEvent.id.desc()).all()

    return {
        "child_id": child_id,
        "total_alerts": len(events),
        "alerts": [
            {
                "id": e.id,
                "app": e.app_name,
                "time": str(e.timestamp)
            } for e in events
        ]
    }