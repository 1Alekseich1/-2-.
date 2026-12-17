from app.core.security import get_current_user, owned
from app.models import User
from app.services.catalog import give_back
from fastapi import APIRouter, Depends
from app.models import Loan
from app.schemas.catalog import LoanCreate, LoanRead
from app.repositories.catalog import Repo, repository
from app.services.catalog import borrow

router = APIRouter(prefix="/loans")


@router.post("", response_model=LoanRead, status_code=201)
def issue(data: LoanCreate, user: User = Depends(get_current_user), repo: Repo = Depends(repository)) -> Loan:
    return borrow(repo, data.book_id, user.id, data.days)


@router.get("", response_model=list[LoanRead], status_code=200)
def listing(user: User = Depends(get_current_user), repo: Repo = Depends(repository)) -> list[Loan]:
    return repo.loans(None if user.role == "librarian" else user.id)


@router.get("/{id}", response_model=LoanRead, status_code=200)
def detail(loan: Loan = Depends(owned)) -> Loan:
    return loan


@router.patch("/{id}", response_model=LoanRead, status_code=200)
def close(loan: Loan = Depends(owned), repo: Repo = Depends(repository)) -> Loan:
    return give_back(repo, loan.id)
