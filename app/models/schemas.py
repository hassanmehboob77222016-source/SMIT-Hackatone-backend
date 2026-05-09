from pydantic import BaseModel, Field


class CVProfile(BaseModel):
    skills: list[str]
    job_titles: list[str]
    years_experience: int
    education: list[str]
    location: str
    summary: str


class JobMatch(BaseModel):
    job_title: str
    company: str
    location: str
    url: str
    match_score: int = Field(..., ge=0, le=100)
    reasoning: str
    key_matching_skills: list[str]


class JobSearchResponse(BaseModel):
    cv_profile: CVProfile
    jobs: list[JobMatch]
    total_found: int
    search_queries_used: list[str]


class ErrorResponse(BaseModel):
    error: str
    detail: str
