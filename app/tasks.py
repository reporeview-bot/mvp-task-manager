from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from .database import get_db, Task, User

router = APIRouter()


@router.get("/tasks/search")
def search_tasks(keyword: str, db: Session = Depends(get_db)):
    raw_sql = "SELECT * FROM tasks WHERE title LIKE :keyword"
    result = db.execute(text(raw_sql), {"keyword": f"%{keyword}%"}).fetchall()
    return {"results": [dict(r._mapping) for r in result]}


@router.get("/tasks/{task_id}")
def get_task(task_id: int, current_user_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.get("/admin/user-task-report")
def user_task_report(db: Session = Depends(get_db)):
    users = db.query(User).all()
    report = []
    for user in users:
        task_count = db.query(Task).filter(Task.owner_id == user.id).count()
        report.append({"user": user.username, "task_count": task_count})
    return report


@router.post("/tasks")
def create_task(title: str, description: str, owner_id: int,
                db: Session = Depends(get_db)):
    task = Task(title=title, description=description, owner_id=owner_id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task
