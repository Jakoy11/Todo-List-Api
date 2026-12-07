from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from database import get_db
from models import Todo, User
from schemas import TodoCreate, TodoUpdate, TodoResponse
from dependencies import get_current_user


router = APIRouter(
    prefix="/todos",
    tags=["Todos"]
)



# CREATE: Menambahkan tugas baru
@router.post(
    "/",
    response_model=TodoResponse,
    status_code=status.HTTP_201_CREATED
)
def create_todo(
    todo_data: TodoCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_todo = Todo(
        title=todo_data.title,
        description=todo_data.description,
        user_id=current_user.id
    )

    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)

    return new_todo


# Read: Melihat semua tugas milik pengguna
@router.get("/", response_model=list[TodoResponse])
def get_todos(
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1, le=100),
    is_completed: bool | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # Mengambil data todo milik pengguna yang login
    query = db.query(Todo).filter(Todo.user_id == current_user.id)

    # filtering berdasarkan status tugas
    if is_completed is not None:
        query = query.filter(
            Todo.is_completed == is_completed
        )
    
    # Menghitung posisi awal data
    skip = (page - 1) * limit

    # Pagination
    todos = query.order_by(Todo.id.asc()).offset(skip).limit(limit).all()

    return todos


# READ melihat detail satu tugas
@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(
    todo_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    todo = db.query(Todo).filter(
        Todo.id == todo_id,
        Todo.user_id == current_user.id
    ).first()

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo tidak ditemukan"
        )

    return todo


# UPDATE: Mengubah tugas
@router.put("/{todo_id}", response_model=TodoResponse)
def update_todo(
    todo_id: int,
    todo_data: TodoUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    todo = db.query(Todo).filter(
        Todo.id == todo_id,
        Todo.user_id == current_user.id
    ).first()

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo tidak ditemukan"
        )

    update_data = todo_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(todo, key, value)


    db.commit()
    db.refresh(todo)

    return todo


# DELETE menghapus tugas
@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(
    todo_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    todo = db.query(Todo).filter(
        Todo.id == todo_id,
        Todo.user_id == current_user.id
    ).first()

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo tidak ditemukan"
        )

    db.delete(todo)
    db.commit()

    return None