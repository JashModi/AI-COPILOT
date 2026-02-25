# memory
import os
import pandas as pd
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

load_dotenv()

DB = "db"

embed = OpenAIEmbeddings(model="text-embedding-3-large")

# create memory
def create_vector_store():

    if os.path.exists(DB):
        return

    df = pd.read_csv("data/tickets.csv")

    Chroma.from_texts(
        texts=df["ticket_text"].tolist(),
        embedding=embed,
        metadatas=[{"resolution": r} for r in df["resolution"]],
        persist_directory=DB
    ).persist()

# load memory
def load_vector_store():

    return Chroma(
        persist_directory=DB,
        embedding_function=embed
    )

# search memory
def search_similar(ticket, k=3):

    db = load_vector_store()

    return db.similarity_search(ticket, k=k)