from sqlalchemy import Column,Integer,Float,DateTime
from datetime import datetime
from database import Base   
class WaterLog(Base):
    __tablename__="water_logs"
    id=Column(Integer,primary_key=True,index=True)
    user_id=Column(Integer)
    intake_ml=Column(Float)
    timestamp=Column(DateTime,default=datetime.utcnow)