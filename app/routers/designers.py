from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud, schemas


router = APIRouter(
    prefix="/designers",
    tags=["Designers"]
)


@router.get("/", response_model=list[schemas.DesignerResponse])
def get_designers(db: Session = Depends(get_db)):
    return crud.get_designers(db)


@router.get("/{designer_id}", response_model=schemas.DesignerResponse)
def get_designer(designer_id: int, db: Session = Depends(get_db)):
    designer = crud.get_designer(db, designer_id)

    if designer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Designer not found."
        )

    return designer


@router.post(
    "/",
    response_model=schemas.DesignerResponse,
    status_code=status.HTTP_201_CREATED
)
def create_designer(
    designer: schemas.DesignerCreate,
    db: Session = Depends(get_db)
):
    existing = crud.get_designer_by_email(db, str(designer.email))

    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A designer with this email already exists."
        )

    return crud.create_designer(db, designer)


@router.put("/{designer_id}", response_model=schemas.DesignerResponse)
def update_designer(
    designer_id: int,
    designer: schemas.DesignerUpdate,
    db: Session = Depends(get_db)
):
    existing_designer = crud.get_designer(db, designer_id)

    if existing_designer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Designer not found."
        )

    existing_email = crud.get_designer_by_email(db, str(designer.email))

    if existing_email and existing_email.id != designer_id:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A designer with this email already exists."
        )

    return crud.update_designer(db, designer_id, designer)


@router.delete("/{designer_id}")
def delete_designer(
    designer_id: int,
    db: Session = Depends(get_db)
):
    result = crud.delete_designer(db, designer_id)

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Designer not found."
        )

    if result is False:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Designer cannot be deleted because they have print models."
        )

    return {"message": "Designer deleted successfully."}