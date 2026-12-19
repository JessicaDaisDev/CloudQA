from fastapi import FastAPI, HTTPException
from list_defects import list_defects
from retrieve_defect import retrieve_defect
from create_defect import create_defect
from pydantic import BaseModel, Field
from typing import Literal
from update_defect import update_defect
from delete_defect import delete_defect
from fastapi import Response


app = FastAPI(title="CloudQA API", version="0.1.0")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/defects")
def get_defects():
    return list_defects()


@app.get("/defects/{defect_id}")
def get_defect(defect_id: str):
    try:
        defect = retrieve_defect(defect_id)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    if defect is None:
        raise HTTPException(status_code=404, detail="Defect not found.")

    return defect



class DefectCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str = Field(min_length=1)
    severity: Literal["Low", "Medium", "High", "Critical"]


@app.post("/defects", status_code=201)
def post_defect(request: DefectCreate):
    try:
        return create_defect(
            request.title,
            request.description,
            request.severity
        )
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error))

    

class DefectUpdate(BaseModel):
    status: Literal["Open", "In Progress", "Resolved"]


@app.patch("/defects/{defect_id}")
def patch_defect(defect_id: str, request: DefectUpdate):
    try:
        defect = update_defect(defect_id, request.status)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    if defect is None:
        raise HTTPException(status_code=404, detail="Defect not found.")

    return defect


@app.delete("/defects/{defect_id}", status_code=204)
def remove_defect(defect_id: str):
    try:
        defect = delete_defect(defect_id)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    if defect is None:
        raise HTTPException(status_code=404, detail="Defect not found.")

    return Response(status_code=204)
