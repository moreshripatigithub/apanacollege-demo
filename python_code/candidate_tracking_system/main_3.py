from fastapi import FastAPI
from bson import ObjectId
from config import collection

app = FastAPI()

def candidate_serializer(candidate):
    return {
        "id": str(candidate["_id"]),
        "name": candidate.get("name"),
        "department": candidate.get("department"),
        "skills": candidate.get("skills"),
        "experience": candidate.get("experience"),
        "referred_by": candidate.get("referred_by"),
        "status": candidate.get("status"),
        "client": candidate.get("client"),
        "interviewers": candidate.get("interviewers"),
        "final_decision": candidate.get("final_decision"),
        "created_at": candidate.get("created_at")
    }


# ---------------------------------------
# POST /candidates
# Create Candidate
# ---------------------------------------
@app.post("/candidates")
def create_candidate(candidate: dict):

    result = collection.insert_one(candidate)

    return {
        "message": "Candidate Created Successfully",
        "id": str(result.inserted_id)
    }


# ---------------------------------------
# GET /candidates
# Get All Candidates
# ---------------------------------------
@app.get("/candidates")
def get_all_candidates():

    candidates = []

    for candidate in collection.find():
        candidates.append(candidate_serializer(candidate))

    return candidates


# ---------------------------------------
# GET /candidates/{id}
# Get Single Candidate
# ---------------------------------------
@app.get("/candidates/{id}")
def get_candidate(id: str):

    candidate = collection.find_one(
        {"_id": ObjectId(id)}
    )

    if candidate:
        return candidate_serializer(candidate)

    return {"message": "Candidate Not Found"}


# ---------------------------------------
# PUT /candidates/{id}
# Update Entire Candidate
# ---------------------------------------
@app.put("/candidates/{id}")
def update_candidate(id: str, candidate: dict):

    collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": candidate}
    )

    return {"message": "Candidate Updated Successfully"}


# ---------------------------------------
# DELETE /candidates/{id}
# Delete Candidate
# ---------------------------------------
@app.delete("/candidates/{id}")
def delete_candidate(id: str):

    collection.delete_one(
        {"_id": ObjectId(id)}
    )

    return {"message": "Candidate Deleted Successfully"}


# ---------------------------------------
# PATCH /candidates/{id}/status
# Update Status Only
# ---------------------------------------
@app.patch("/candidates/{id}/status")
def update_status(id: str, data: dict):

    collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": {"status": data["status"]}}
    )

    return {"message": "Status Updated Successfully"}