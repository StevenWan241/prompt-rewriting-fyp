from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from rewriting.rewriter import rewrite

app = FastAPI()

class RewriteRequest(BaseModel):
    prompt: str
    strategy: str

@app.post("/rewrite")
def rewrite_prompt(request: RewriteRequest):
    try:
        return {"rewritten": rewrite(request.prompt, request.strategy)}
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))