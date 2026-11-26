from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud, schemas


router = APIRouter(
    prefix="/materials",
    tags=["Materials"]
)


@router.get("/", response_model=list[schemas.MaterialResponse])
def get_materials(db: Session = Depends(get_db)):
    return crud.get_materials(db)


@router.get("/{material_id}", response_model=schemas.MaterialResponse)
def get_material(material_id: int, db: Session = Depends(get_db)):
    material = crud.get_material(db, material_id)

    if material is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Material not found."
        )

    return material


@router.post(
    "/",
    response_model=schemas.MaterialResponse,
    status_code=status.HTTP_201_CREATED
)
def create_material(
    material: schemas.MaterialCreate,
    db: Session = Depends(get_db)
):
    existing = crud.get_material_by_name(db, material.name)

    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A material with this name already exists."
        )

    result = crud.create_material(db, material)

    if result is False:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A material with this name already exists."
        )

    return result


@router.put("/{material_id}", response_model=schemas.MaterialResponse)
def update_material(
    material_id: int,
    material: schemas.MaterialUpdate,
    db: Session = Depends(get_db)
):
    existing_material = crud.get_material(db, material_id)

    if existing_material is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Material not found."
        )

    existing_name = crud.get_material_by_name(db, material.name)

    if existing_name and existing_name.id != material_id:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A material with this name already exists."
        )

    result = crud.update_material(db, material_id, material)

    if result is False:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A material with this name already exists."
        )

    return result


@router.delete("/{material_id}")
def delete_material(
    material_id: int,
    db: Session = Depends(get_db)
):
    result = crud.delete_material(db, material_id)

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Material not found."
        )

    if result is False:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Material cannot be deleted because it is used by print models."
        )

    return {"message": "Material deleted successfully."}