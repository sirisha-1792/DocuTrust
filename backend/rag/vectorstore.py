import chromadb
import uuid


client = chromadb.PersistentClient(
    path="./chroma_db"
)


collection = client.get_or_create_collection(
    name="documents"
)


def save_vectors(chunks, vectors):

    for chunk, vector in zip(chunks, vectors):

        collection.add(

            ids=[str(uuid.uuid4())],

            documents=[chunk],

            embeddings=[vector.tolist()]

        )