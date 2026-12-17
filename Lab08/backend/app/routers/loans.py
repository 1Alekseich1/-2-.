from fastapi import APIRouter, Depends
from app.models import Loan
from app.schemas.catalog import LoanCreate, LoanRead
from app.repositories.catalog import Repo, repository
from app.services.catalog import borrow

router = APIRouter(prefix="/loans")


@router.post("", response_model=LoanRead, status_code=201)
def issue(data: LoanCreate, repo: Repo = Depends(repository)) -> Loan:
    return borrow(repo, data.book_id, data.user_id, data.days)
