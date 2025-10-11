from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langserve import add_routes
import uvicorn
from langchain_community.llms import Ollama

app = FastAPI(
    title="Langchain server",
    description="Sample An API for Langchain",
    version="1.0"
)

## ollama gemma3:4b
llm = Ollama(model="gemma3:4b")

prompt1 = ChatPromptTemplate.from_template("Write an essay about {topic} with 100 words")
prompt2 = ChatPromptTemplate.from_template("Write a poem about {topic} with 100 words")

add_routes(
    app,
    prompt1|llm,
    path = "/essay"
)

add_routes(
    app,
    prompt2|llm,
    path = "/poem"
)

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)