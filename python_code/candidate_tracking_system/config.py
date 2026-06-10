from pymongo import MongoClient
from pymongo.server_api import ServerApi
import certifi

uri = "mongodb://localhost:27017"

client = MongoClient(
    uri
)

try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)

db = client["Candidate"]
collection = db["users"]