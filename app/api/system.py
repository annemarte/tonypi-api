from fastapi import APIRouter
import socket

router = APIRouter()

@router.get("/status")
def status():
    return {
        "hostname": socket.gethostname(),
        "status": "ok"
    }
