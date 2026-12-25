from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str
    answer: str


class FlashcardSet(BaseModel):
    topic: str
    flashcards: list[Flashcard] = Field(min_length=5, max_length=5)


class QuizQuestion(BaseModel):
    question: str
    options: list[str] = Field(min_length=4, max_length=4)
    correct_index: int = Field(ge=0, le=3)


class QuizQuestionSet(BaseModel):
    questions: list[QuizQuestion] = Field(min_length=3, max_length=3)