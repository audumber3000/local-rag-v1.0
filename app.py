
from fastapi import FastAPI
import chromadb
from ollama import Client

app = FastAPI()
chroma = chromadb.PersistentClient(path="./db")
collection = chroma.get_or_create_collection("docs")

client = Client(host="http://host.docker.internal:11434")
#client = Client(host="http://localhost:11434")

@app.post("/query")
def query(q: str):
    results = collection.query(query_texts=[q], n_results=1)
    context = results["documents"][0][0] if results["documents"] else ""
        

    answer = client.generate(
        model="tinyllama",
        prompt=f"Context:\n{context}\n\nQuestion: {q}\n\nAnswer clearly and concisely:"

    )

    return {"answer": answer["response"]}

