from langchain_groq import ChatGroq
from pydantic import BaseModel

from app.core.config import settings


class LLMClient:
    def __init__(self) -> None:
        self.model = ChatGroq(
            model=settings.groq_model,
            api_key=settings.groq_api_key,
            temperature=0,
            timeout=60,
            max_retries=3,
        )

    # Send instructions + text, get back an object of the given shape
    def extract[T: BaseModel](self, prompt: str, text: str, schema: type[T]) -> T:
        structured = self.model.with_structured_output(
            schema, method="json_schema", strict=True
        )
        return structured.invoke([("system", prompt), ("human", text)])