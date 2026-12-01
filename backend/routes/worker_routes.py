from fastapi import APIRouter, HTTPException
from backend.services.worker_service import prepare_worker_data

router = APIRouter()

@router.get("/workers/{worker_id}")
def get_worker(worker_id: int):

    eip_data = prepare_worker_data(worker_id)

    if eip_data is None:
        raise HTTPException(
            status_code=404,
            detail="Worker not found"
        )

    if not eip_data.get("employeeId"):
        raise HTTPException(
            status_code=422,
            detail="EIP ID is missing"
        )

    return eip_data


@router.post("/workers/push")
def push_worker(worker: dict):

    if not worker.get("employeeId"):
        raise HTTPException(
            status_code=400,
            detail="EIP ID is missing"
        )

    return {
        "status": "success",
        "message": "Simulated EIP submission successful",
        "employeeId": worker["employeeId"],
        "simulated": True
    }