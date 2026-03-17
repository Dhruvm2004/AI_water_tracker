from fastapi import FastAPI
from database import SessionLocal,create_tables
from models import WaterLog
from agent import WaterIntakeAgent
app=FastAPI()
create_tables()

@app.post("/add-water")
def add_water(user_id:int,amount:float):
    db=SessionLocal()
    new_log=WaterLog(
        user_id=user_id,
        intake_ml=amount
    )
    db.add(new_log)
    db.commit()
    db.refresh(new_log)

    return {"message":"Water added successfully"}
@app.get("/daily-intake")
def get_daily_intake(user_id:int):
    db=SessionLocal()
    logs=db.query(WaterLog).filter(WaterLog.user_id==user_id).all()
    total=sum(log.intake_ml for log in logs)
    return {
        "total_ml":total,
        "entries":len(logs)
    }

@app.get("/ai-advice")
def ai_advice(user_id:int):
   db=SessionLocal()
   logs=db.query(WaterLog).filter(WaterLog.user_id==user_id).all()
   total=sum(log.intake_ml for log in logs)
   agent=WaterIntakeAgent()
   advice=agent.analyze_intake(total)
   return {
       "total":total,
       "advice":advice
   }
