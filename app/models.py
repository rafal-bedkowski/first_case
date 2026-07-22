from typing import Literal, Optional

from pydantic import BaseModel

Category = Literal["consumer", "b2b", "ai_llm", "growth"]


class Case(BaseModel):
    id: str
    category: Category
    difficulty: str
    prompt_text: str
    hints: list[str]


class EventIn(BaseModel):
    event_type: Literal["new_case_click", "category_filter", "feedback_submit"]
    case_id: Optional[str] = None
    category: Optional[Category] = None
    meta: Optional[dict] = None


class FeedbackIn(BaseModel):
    case_id: str
    rating: int
    comment: Optional[str] = None
