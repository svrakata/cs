from app.config import settings
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_messages(
    [("system", "You are a helpful assistant."), ("human", "{message}")]
)

model = ChatAnthropic(model=settings.model, api_key=settings.anthropic_api_key)

chain = prompt | model | StrOutputParser()
