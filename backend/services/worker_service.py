from backend.repositories.worker_repository import get_worker_by_id
from backend.services.transformation_service import transform_to_eip

def prepare_worker_data(worker_id):

    worker = get_worker_by_id(worker_id)

    if worker is None:
        return None

    eip_data = transform_to_eip(worker)

    return eip_data