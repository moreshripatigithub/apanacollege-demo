from fastapi import FastAPI, HTTPException
from bson import ObjectId

from database import candidate_collection
from models import Candidate

app = FastAPI(title="Candidate Tracking System")


# Home API
@app.get("/")
def home():
    return {"message": "Candidate Tracking System Running"}


# Add Candidate
@app.post("/candidates")
def add_candidate(candidate: Candidate):

    result = candidate_collection.insert_one(
        candidate.model_dump()
    )

    return {
        "message": "Candidate Added Successfully",
        "candidate_id": str(result.inserted_id)
    }


# Get All Candidates
@app.get("/candidates")
def get_all_candidates():

    candidates = []

    for candidate in candidate_collection.find():

        candidate["_id"] = str(candidate["_id"])

        candidates.append(candidate)

    return candidates


# Get Candidate By ID
@app.get("/candidates/{candidate_id}")
def get_candidate(candidate_id: str):

    candidate = candidate_collection.find_one(
        {"_id": ObjectId(candidate_id)}
    )

    if not candidate:
        raise HTTPException(
            status_code=404,
            detail="Candidate Not Found"
        )

    candidate["_id"] = str(candidate["_id"])

    return candidate


# Update Candidate
@app.put("/candidates/{candidate_id}")
def update_candidate(
        candidate_id: str,
        candidate: Candidate
):

    result = candidate_collection.update_one(
        {"_id": ObjectId(candidate_id)},
        {"$set": candidate.model_dump()}
    )

    if result.matched_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Candidate Not Found"
        )

    return {
        "message": "Candidate Updated Successfully"
    }


# Delete Candidate
@app.delete("/candidates/{candidate_id}")
def delete_candidate(candidate_id: str):

    result = candidate_collection.delete_one(
        {"_id": ObjectId(candidate_id)}
    )

    if result.deleted_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Candidate Not Found"
        )

    return {
        "message": "Candidate Deleted Successfully"
    }


# Update Candidate Status
@app.patch("/candidates/{candidate_id}/status")
def update_status(
        candidate_id: str,
        status: str
):

    result = candidate_collection.update_one(
        {"_id": ObjectId(candidate_id)},
        {"$set": {"status": status}}
    )

    if result.matched_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Candidate Not Found"
        )

    return {
        "message": "Status Updated Successfully"
    }