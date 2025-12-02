from fastapi import APIRouter
from app.models.schemas import StudentInput
from app.logic.rules import rule_based_recommendation

router = APIRouter(
    prefix="/recommendation",
    tags=["Course Recommendation"]
)

@router.post("/")
def get_recommendation(student: StudentInput):
    course = rule_based_recommendation(student.strand, student.grade)
    return {
        "strand": student.strand,
        "grade": student.grade,
        "recommended_course": course
    }
