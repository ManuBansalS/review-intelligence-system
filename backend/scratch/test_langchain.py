import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

load_dotenv()

try:
    print("Testing OpenAIEmbeddings with chunk_size=1...")
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small", chunk_size=1)
    # Just embed a single small string
    vector = embeddings.embed_query("Hello world")
    print(f"Success! Embedded string. Vector length: {len(vector)}")
except Exception as e:
    print(f"Failed with chunk_size=1: {e}")
