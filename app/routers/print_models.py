from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud, schemas


router = APIRouter(
    prefix="/print-models",
    tags=["Print Models"]
)


# =========================
# GET ALL PRINT MODELS
# =========================

@router.get("/", response_model=list[schemas.PrintModelResponse])
def get_print_models(
    title: str | None = None,
    category_id: int | None = None,
    max_print_time: int | None = None,
    db: Session = Depends(get_db)
):
    return crud.get_print_models(
        db,
        title=title,
        category_id=category_id,
        max_print_time=max_print_time
    )


# =========================
# GET PRINT MODEL BY ID
# =========================

@router.get("/{print_model_id}", response_model=schemas.PrintModelResponse)
def get_print_model(
    print_model_id: int,
    db: Session = Depends(get_db)
):
    print_model = crud.get_print_model(db, print_model_id)

    if print_model is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Print model not found."
        )

    return print_model


# =========================
# CREATE PRINT MODEL
# =========================

@router.post(
    "/",
    response_model=schemas.PrintModelResponse,
    status_code=status.HTTP_201_CREATED
)
def create_print_model(
    print_model: schemas.PrintModelCreate,
    db: Session = Depends(get_db)
):
    result = crud.create_print_model(db, print_model)

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Designer not found."
        )

    if result == "category_not_found":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found."
        )

    if result is False:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="This designer already has a print model with this name."
        )

    return result


# =========================
# UPDATE PRINT MODEL
# =========================

@router.put(
    "/{print_model_id}",
    response_model=schemas.PrintModelResponse
)
def update_print_model(
    print_model_id: int,
    print_model: schemas.PrintModelUpdate,
    db: Session = Depends(get_db)
):
    result = crud.update_print_model(
        db,
        print_model_id,
        print_model
    )

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Print model not found."
        )

    if result == "designer_not_found":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Designer not found."
        )

    if result == "category_not_found":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found."
        )

    if result is False:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="This designer already has a print model with this name."
        )

    return result


# =========================
# DELETE PRINT MODEL
# =========================

@router.delete("/{print_model_id}")
def delete_print_model(
    print_model_id: int,
    db: Session = Depends(get_db)
):
    result = crud.delete_print_model(db, print_model_id)

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Print model not found."
        )

    return {"message": "Print model deleted successfully."}


# =========================
# GET MODELS BY DESIGNER
# =========================

@router.get(
    "/designer/{designer_id}",
    response_model=list[schemas.PrintModelResponse]
)
def get_print_models_by_designer(
    designer_id: int,
    db: Session = Depends(get_db)
):
    designer = crud.get_designer(db, designer_id)

    if designer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Designer not found."
        )

    return crud.get_print_models_by_designer(db, designer_id)

# =========================
# PRINT MODEL MATERIALS
# =========================

@router.get(
    "/{print_model_id}/materials",
    response_model=list[schemas.PrintModelMaterialResponse]
)
def get_print_model_materials(
    print_model_id: int,
    db: Session = Depends(get_db)
):
    result = crud.get_print_model_materials(db, print_model_id)

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Print model not found."
        )

    return result


@router.post(
    "/{print_model_id}/materials",
    response_model=schemas.PrintModelMaterialResponse,
    status_code=status.HTTP_201_CREATED
)
def add_material_to_print_model(
    print_model_id: int,
    material_data: schemas.PrintModelMaterialCreate,
    db: Session = Depends(get_db)
):
    result = crud.add_material_to_print_model(
        db,
        print_model_id,
        material_data
    )

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Print model not found."
        )

    if result == "material_not_found":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Material not found."
        )

    if result is False:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="This material is already associated with this print model."
        )

    return result


@router.put(
    "/{print_model_id}/materials/{material_id}",
    response_model=schemas.PrintModelMaterialResponse
)
def update_print_model_material(
    print_model_id: int,
    material_id: int,
    material_data: schemas.PrintModelMaterialUpdate,
    db: Session = Depends(get_db)
):
    result = crud.update_print_model_material(
        db,
        print_model_id,
        material_id,
        material_data
    )

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Print model not found."
        )

    if result is False:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Material association not found."
        )

    return result


@router.delete(
    "/{print_model_id}/materials/{material_id}"
)
def remove_material_from_print_model(
    print_model_id: int,
    material_id: int,
    db: Session = Depends(get_db)
):
    result = crud.remove_material_from_print_model(
        db,
        print_model_id,
        material_id
    )

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Print model not found."
        )

    if result is False:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Material association not found."
        )

    return {"message": "Material removed from print model successfully."}


# =========================
# CALCULATE MATERIALS
# =========================

@router.get("/{print_model_id}/calculate")
def calculate_materials_for_copies(
    print_model_id: int,
    requested_copies: int,
    db: Session = Depends(get_db)
):
    if requested_copies < 1 or requested_copies > 51:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Requested copies must be between 1 and 51."
        )

    result = crud.calculate_materials_for_copies(
        db,
        print_model_id,
        requested_copies
    )

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Print model not found."
        )

    return result