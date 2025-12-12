from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import users, milestones, rewards, points, businesses, weather

app = FastAPI(
    title="Walk & Earn API",
    description="Backend API for Walk & Earn - Step tracking rewards app",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router)
app.include_router(milestones.router)
app.include_router(rewards.router)
app.include_router(points.router)
app.include_router(businesses.router)
app.include_router(weather.router)


@app.get("/")
async def root():
    return {"message": "Walk & Earn API", "status": "running"}
