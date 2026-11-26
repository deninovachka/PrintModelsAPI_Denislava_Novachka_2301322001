from sqlalchemy.orm import Session
from app import models, schemas
from sqlalchemy import func


# DESIGNERS


def get_designers(db: Session):
    return db.query(models.Designer).all()


def get_designer(db: Session, designer_id: int):
    return db.query(models.Designer).filter(
        models.Designer.id == designer_id
    ).first()


def get_designer_by_email(db: Session, email: str):
    return db.query(models.Designer).filter(
        func.lower(models.Designer.email) == email.strip().lower()
    ).first()


def create_designer(db: Session, designer: schemas.DesignerCreate):
    db_designer = models.Designer(
        name=designer.name.strip(),
        email=str(designer.email).strip().lower()
    )

    db.add(db_designer)
    db.commit()
    db.refresh(db_designer)

    return db_designer


def update_designer(
    db: Session,
    designer_id: int,
    designer: schemas.DesignerUpdate
):
    db_designer = get_designer(db, designer_id)

    if db_designer is None:
        return None

    db_designer.name = designer.name.strip()
    db_designer.email = str(designer.email).strip().lower()

    db.commit()
    db.refresh(db_designer)

    return db_designer


def delete_designer(db: Session, designer_id: int):
    db_designer = get_designer(db, designer_id)

    if db_designer is None:
        return None

    if db_designer.print_models:
        return False

    db.delete(db_designer)
    db.commit()

    return True


# CATEGORIES


def get_categories(db: Session):
    return db.query(models.Category).all()


def get_category(db: Session, category_id: int):
    return db.query(models.Category).filter(
        models.Category.id == category_id
    ).first()


def get_category_by_name(db: Session, name: str):
    return db.query(models.Category).filter(
        func.lower(models.Category.name) == name.strip().lower()
    ).first()


def create_category(db: Session, category: schemas.CategoryCreate):
    if get_category_by_name(db, category.name):
        return False

    db_category = models.Category(
        name=category.name.strip(),
        description=category.description
    )

    db.add(db_category)
    db.commit()
    db.refresh(db_category)

    return db_category


def update_category(
    db: Session,
    category_id: int,
    category: schemas.CategoryUpdate
):
    db_category = get_category(db, category_id)

    if db_category is None:
        return None

    existing_category = db.query(models.Category).filter(
        func.lower(models.Category.name) == category.name.strip().lower(),
        models.Category.id != category_id
    ).first()

    if existing_category:
        return False

    db_category.name = category.name.strip()
    db_category.description = category.description

    db.commit()
    db.refresh(db_category)

    return db_category


def delete_category(db: Session, category_id: int):
    db_category = get_category(db, category_id)

    if db_category is None:
        return None

    db.delete(db_category)
    db.commit()

    return True


# MATERIALS


def get_materials(db: Session):
    return db.query(models.Material).all()


def get_material(db: Session, material_id: int):
    return db.query(models.Material).filter(
        models.Material.id == material_id
    ).first()


def get_material_by_name(db: Session, name: str):
    return db.query(models.Material).filter(
        func.lower(models.Material.name) == name.strip().lower()
    ).first()


def create_material(db: Session, material: schemas.MaterialCreate):
    if get_material_by_name(db, material.name):
        return False

    db_material = models.Material(
        name=material.name.strip(),
        description=material.description
    )

    db.add(db_material)
    db.commit()
    db.refresh(db_material)

    return db_material


def update_material(
    db: Session,
    material_id: int,
    material: schemas.MaterialUpdate
):
    db_material = get_material(db, material_id)

    if db_material is None:
        return None

    existing_material = db.query(models.Material).filter(
        func.lower(models.Material.name) == material.name.strip().lower(),
        models.Material.id != material_id
    ).first()

    if existing_material:
        return False

    db_material.name = material.name.strip()
    db_material.description = material.description

    db.commit()
    db.refresh(db_material)

    return db_material


def delete_material(db: Session, material_id: int):
    db_material = get_material(db, material_id)

    if db_material is None:
        return None

    if db_material.print_models:
        return False

    db.delete(db_material)
    db.commit()

    return True


# PRINT MODELS


def get_print_models(
    db: Session,
    title: str | None = None,
    category_id: int | None = None,
    max_print_time: int | None = None
):
    query = db.query(models.PrintModel)

    if title:
        query = query.filter(
            models.PrintModel.title.ilike(f"%{title.strip()}%")
        )

    if category_id is not None:
        query = query.filter(
            models.PrintModel.category_id == category_id
        )

    if max_print_time is not None:
        query = query.filter(
            models.PrintModel.print_time <= max_print_time
        )

    return query.all()


def get_print_model(db: Session, print_model_id: int):
    return db.query(models.PrintModel).filter(
        models.PrintModel.id == print_model_id
    ).first()


def get_print_models_by_designer(
    db: Session,
    designer_id: int
):
    return db.query(models.PrintModel).filter(
        models.PrintModel.designer_id == designer_id
    ).all()


def create_print_model(
    db: Session,
    print_model: schemas.PrintModelCreate
):
    designer = db.query(models.Designer).filter(
        models.Designer.id == print_model.designer_id
    ).first()

    if designer is None:
        return None

    if print_model.category_id is not None:
        category = db.query(models.Category).filter(
            models.Category.id == print_model.category_id
        ).first()

        if category is None:
            return "category_not_found"

    normalized_title = print_model.title.strip().casefold()

    existing_models = db.query(models.PrintModel).filter(
        models.PrintModel.designer_id == print_model.designer_id
    ).all()

    for existing in existing_models:
        if existing.title.strip().casefold() == normalized_title:
            return False

    db_print_model = models.PrintModel(
        title=print_model.title.strip(),
        instructions=print_model.instructions.strip(),
        print_time=print_model.print_time,
        copies=print_model.copies,
        difficulty=print_model.difficulty,
        designer_id=print_model.designer_id,
        category_id=print_model.category_id
    )

    db.add(db_print_model)
    db.commit()
    db.refresh(db_print_model)

    return db_print_model


def update_print_model(
    db: Session,
    print_model_id: int,
    print_model: schemas.PrintModelUpdate
):
    db_print_model = get_print_model(db, print_model_id)

    if db_print_model is None:
        return None

    designer = db.query(models.Designer).filter(
        models.Designer.id == print_model.designer_id
    ).first()

    if designer is None:
        return "designer_not_found"

    if print_model.category_id is not None:
        category = db.query(models.Category).filter(
            models.Category.id == print_model.category_id
        ).first()

        if category is None:
            return "category_not_found"

    normalized_title = print_model.title.strip().casefold()

    existing_models = db.query(models.PrintModel).filter(
        models.PrintModel.designer_id == print_model.designer_id,
        models.PrintModel.id != print_model_id
    ).all()

    for existing in existing_models:
        if existing.title.strip().casefold() == normalized_title:
            return False

    db_print_model.title = print_model.title.strip()
    db_print_model.instructions = print_model.instructions.strip()
    db_print_model.print_time = print_model.print_time
    db_print_model.copies = print_model.copies
    db_print_model.difficulty = print_model.difficulty
    db_print_model.designer_id = print_model.designer_id
    db_print_model.category_id = print_model.category_id

    db.commit()
    db.refresh(db_print_model)

    return db_print_model


def delete_print_model(
    db: Session,
    print_model_id: int
):
    db_print_model = get_print_model(db, print_model_id)

    if db_print_model is None:
        return None

    db.delete(db_print_model)
    db.commit()

    return True


# PRINT MODEL MATERIALS


def get_print_model_materials(
    db: Session,
    print_model_id: int
):
    print_model = get_print_model(db, print_model_id)

    if print_model is None:
        return None

    return print_model.materials


def add_material_to_print_model(
    db: Session,
    print_model_id: int,
    material_data: schemas.PrintModelMaterialCreate
):
    print_model = get_print_model(db, print_model_id)

    if print_model is None:
        return None

    material = get_material(db, material_data.material_id)

    if material is None:
        return "material_not_found"

    existing_association = db.query(
        models.PrintModelMaterial
    ).filter(
        models.PrintModelMaterial.print_model_id == print_model_id,
        models.PrintModelMaterial.material_id == material_data.material_id
    ).first()

    if existing_association:
        return False

    db_association = models.PrintModelMaterial(
        print_model_id=print_model_id,
        material_id=material_data.material_id,
        quantity=material_data.quantity,
        unit=material_data.unit
    )

    db.add(db_association)
    db.commit()
    db.refresh(db_association)

    return db_association


def update_print_model_material(
    db: Session,
    print_model_id: int,
    material_id: int,
    material_data: schemas.PrintModelMaterialUpdate
):
    print_model = get_print_model(db, print_model_id)

    if print_model is None:
        return None

    association = db.query(
        models.PrintModelMaterial
    ).filter(
        models.PrintModelMaterial.print_model_id == print_model_id,
        models.PrintModelMaterial.material_id == material_id
    ).first()

    if association is None:
        return False

    association.quantity = material_data.quantity
    association.unit = material_data.unit

    db.commit()
    db.refresh(association)

    return association


def remove_material_from_print_model(
    db: Session,
    print_model_id: int,
    material_id: int
):
    print_model = get_print_model(db, print_model_id)

    if print_model is None:
        return None

    association = db.query(
        models.PrintModelMaterial
    ).filter(
        models.PrintModelMaterial.print_model_id == print_model_id,
        models.PrintModelMaterial.material_id == material_id
    ).first()

    if association is None:
        return False

    db.delete(association)
    db.commit()

    return True


def calculate_materials_for_copies(db: Session, print_model_id: int, requested_copies: int):
    print_model = get_print_model(db, print_model_id)

    if print_model is None:
        return None

    calculated_materials = []

    for association in print_model.materials:
        quantity_per_copy = association.quantity / print_model.copies
        total_quantity = quantity_per_copy * requested_copies

        calculated_materials.append({
            "material_id": association.material_id,
            "material_name": association.material.name,
            "quantity_per_copy": quantity_per_copy,
            "unit": association.unit,
            "total_quantity": total_quantity
        })

    return {
        "print_model_id": print_model.id,
        "title": print_model.title,
        "requested_copies": requested_copies,
        "materials": calculated_materials
    }