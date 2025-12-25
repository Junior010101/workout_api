from fastapi import APIRouter

from workout_api.atleta.controller import router as atleta
from workout_api.categorias.controller import router as categoria
from workout_api.centro_treinamento.controller import router as centro

router = APIRouter()
router.include_router(atleta, prefix="/atletas", tags=["atletas"])
router.include_router(categoria, prefix="/categorias", tags=["categorias"])
router.include_router(
    centro,
    prefix="/centros_treinamento",
    tags=["centros_treinamento"],
)
