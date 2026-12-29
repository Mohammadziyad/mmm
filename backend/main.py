from pathlib import Path
from fastapi import FastAPI, Depends, HTTPException, Request, status
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from .models import Issue
from .schemas import IssueCreate, IssueUpdate, IssueResponse

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
Base.metadata.create_all(bind=engine)

app = FastAPI(title="DevInsight AI Lite")
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")


@app.get("/", response_class=HTMLResponse)
def ui_home(request: Request):
    return templates.TemplateResponse(request, "index.html", {"request": request})


@app.get("/issues/ui/{issue_id}", response_class=HTMLResponse)
def ui_issue_detail(request: Request, issue_id: int):
    return templates.TemplateResponse(
        request,
        "issue_detail.html",
        {"request": request, "issue_id": issue_id},
    )
@app.post("/issues", response_model=IssueResponse, status_code=status.HTTP_201_CREATED)
def create_issue(payload: IssueCreate, db: Session = Depends(get_db)):
    issue = Issue(title=payload.title.strip(), priority=payload.priority, status="OPEN")
    try:
        db.add(issue)
        db.commit()
        db.refresh(issue)
        return issue
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Database error while creating issue")

@app.get("/issues", response_model=list[IssueResponse])
def list_issues(db: Session = Depends(get_db)):
    return db.query(Issue).order_by(Issue.id.desc()).all()

@app.get("/issues/{issue_id}", response_model=IssueResponse)
def get_issue(issue_id: int, db: Session = Depends(get_db)):
    issue = db.query(Issue).filter(Issue.id == issue_id).first()
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    return issue

@app.patch("/issues/{issue_id}", response_model=IssueResponse)
def update_issue(issue_id: int, payload: IssueUpdate, db: Session = Depends(get_db)):
    issue = db.query(Issue).filter(Issue.id == issue_id).first()
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")

    if payload.title is not None:
        issue.title = payload.title.strip()
    if payload.priority is not None:
        issue.priority = payload.priority
    if payload.status is not None:
        issue.status = payload.status

    try:
        db.commit()
        db.refresh(issue)
        return issue
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Database error while updating issue")

@app.delete("/issues/{issue_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_issue(issue_id: int, db: Session = Depends(get_db)):
    issue = db.query(Issue).filter(Issue.id == issue_id).first()
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    try:
        db.delete(issue)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Database error while deleting issue")
@app.get("/health")
def health_check():
    return {"status": "ok"}    