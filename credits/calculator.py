from dataclasses import dataclass


@dataclass(frozen=True)
class CourseGrade:
    code: str
    credits: int
    grade_point: float


def compute_gpa(courses: list[CourseGrade]) -> dict[str, float | int]:
    if not courses:
        return {"total_credits": 0, "gpa": 0.0}
    total_credits = sum(c.credits for c in courses)
    if total_credits <= 0:
        raise ValueError("total_credits must be positive")
    weighted = sum(c.credits * c.grade_point for c in courses)
    return {
        "total_credits": total_credits,
        "gpa": round(weighted / total_credits, 2),
    }
