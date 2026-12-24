from fastapi import FastAPI
from pydantic import BaseModel

from rewriting.rewriter import rewrite

app = FastAPI()

class RewriteRequest(BaseModel):
    prompt: str
    strategy: str

@app.post("/rewrite")
def rewrite_prompt(request: RewriteRequest):
    return {"rewritten": rewrite(request.prompt, request.strategy)}