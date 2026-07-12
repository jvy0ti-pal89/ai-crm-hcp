from fastapi import APIRouter

router = APIRouter()


@router.get("/interactions")
def get_interactions():
    return []
