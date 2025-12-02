from fastapi import FastAPI
from app.routers import students, recommendation

app = FastAPI(
    title="Course Recommendation API",
    version="1.0.0"
)

# Register all routers
app.include_router(students.router)
app.include_router(recommendation.router)

@app.get("/")
def root():
    return {"message": "API is working!"}
