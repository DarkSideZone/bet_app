from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from app.db import Base 

class Bet(Base):
    __tablename__= "bets"

    id = Column(Integer, primary_key=True)
    creator_id = Column(Integer, ForeignKey("users.id"))
    opponent_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String)
    amount = Column(Integer)
    status = Column(String)