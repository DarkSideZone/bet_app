from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session 
from app.db import SessionLocal
from app.models.bet import Bet 

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/bets/create")
def create_bet(creator_id: int, opponent_id: int, title: str, amount: int, db: Session = Depends(get_db)):
    bet = Bet(
        creator_id=creator_id,
        opponent_id=opponent_id,
        title=title,
        amount=amount,
        status="pending"
    )
    db.add(bet)
    db.commit()
    return bet

@router.post("/bets/{bet_id}/accept")
def accept_bet(bet_id: int, db: Session = Depends(get_db)):
    bet = db.query(Bet).filter(Bet.id == bet_id).first()
    bet.status = "active"
    db.commit()
    return bet

@router.post("/bets/{bet_id}/finish")
def finish_bet(bet_id: int, winner_id: int, db: Session = Depends(get_db)):
    bet = db.query(Bet).filter(Bet.id == bet_id).first()
    bet.status = "finished"
    db.commit()
    return {"winner": winner_id}