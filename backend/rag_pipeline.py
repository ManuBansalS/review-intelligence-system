# import json
# import os
# from dotenv import load_dotenv
# from langchain_core.documents import Document
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_openai import OpenAIEmbeddings
# from langchain_community.vectorstores import Chroma

# # Load the .env file so LangChain can find your OPENAI_API_KEY
# load_dotenv()

# # Setup paths
# CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
# DATA_DIR = os.path.join(CURRENT_DIR, '..', 'data')
# INPUT_FILE = os.path.join(DATA_DIR, 'raw_reviews.json')
# CHROMA_PATH = os.path.join(DATA_DIR, 'chroma_db')

# def load_and_chunk_data():
#     # Loads the JSON reviews and splits them into manageable chunks.
#     print("Loading reviews from data folder...")
    
#     with open(INPUT_FILE, 'r', encoding='utf-8') as f:
#         reviews = json.load(f)
        
#     # Step 1: Convert JSON into LangChain Document objects
#     # We include the author and rating in the metadata so we don't lose that context!
#     documents = []
#     for review in reviews:
#         doc = Document(
#             page_content=review['text'],
#             metadata={"author": review['author'], "rating": review['rating']}
#         )
#         documents.append(doc)
        
#     print(f"Loaded {len(documents)} total reviews.")

#     # Step 2: Chunking
#     # 500 characters is a good sweet spot for reviews. 
#     # The 50 character overlap ensures we don't cut a sentence in half and lose its meaning.
#     print("Chunking text...")
#     text_splitter = RecursiveCharacterTextSplitter(
#         chunk_size=500,
#         chunk_overlap=50,
#         length_function=len,
#     )
    
#     chunks = text_splitter.split_documents(documents)
#     print(f"Split reviews into {len(chunks)} smaller chunks.")
#     return chunks

# def build_vector_database(chunks):
#     """Embeds the chunks and saves them locally using ChromaDB."""
#     print("Generating embeddings and building Vector DB... (This might take a few seconds)")
    
#     # Initialize the OpenAI Embedding model
#     # Note: This will cost a tiny fraction of a cent per run.
#     embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    
#     # Create the Chroma vector database and save it to our data/chroma_db folder
#     db = Chroma.from_documents(
#         chunks, 
#         embeddings, 
#         persist_directory=CHROMA_PATH
#     )
    
#     print(f"Success! Vector database built and saved to {os.path.abspath(CHROMA_PATH)}")
#     return db

# if __name__ == "__main__":
#     print("Starting RAG Pipeline Setup...")
    
#     if not os.path.exists(INPUT_FILE):
#         print(f"Error: Could not find {INPUT_FILE}. Run your data extractor first!")
#     else:
#         # 1. Load and split the text
#         review_chunks = load_and_chunk_data()
        
#         # 2. Embed and store
#         vector_db = build_vector_database(review_chunks)


import json
import os
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
# --- UPDATED IMPORT ---
from langchain_community.embeddings import OllamaEmbeddings 
from langchain_community.vectorstores import Chroma

# Load the .env file (Optional now if you aren't using OpenAI at all)
load_dotenv()

# Setup paths
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(CURRENT_DIR, '..', 'data')
INPUT_FILE = os.path.join(DATA_DIR, 'raw_reviews.json')
CHROMA_PATH = os.path.join(DATA_DIR, 'chroma_db_local') # Changed name to avoid conflicts

def load_and_chunk_data():
    """Loads the JSON reviews and splits them into manageable chunks."""
    print("Loading reviews from data folder...")
    
    if not os.path.exists(INPUT_FILE):
        raise FileNotFoundError(f"Could not find {INPUT_FILE}")

    with open(INPUT_FILE, 'r', encoding='utf-8') as f:
        reviews = json.load(f)
        
    documents = []
    for review in reviews:
        doc = Document(
            page_content=review['text'],
            metadata={"author": review['author'], "rating": review['rating']}
        )
        documents.append(doc)
        
    print(f"Loaded {len(documents)} total reviews.")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        length_function=len,
    )
    
    chunks = text_splitter.split_documents(documents)
    print(f"Split reviews into {len(chunks)} smaller chunks.")
    return chunks

def build_vector_database(chunks):
    """Embeds the chunks locally using Ollama and saves them to ChromaDB."""
    print("Generating local embeddings via Ollama... (Ensure Ollama is running)")
    
    # --- UPDATED EMBEDDING MODEL ---
    # 'nomic-embed-text' is highly recommended for Ollama RAG.
    # Make sure you have run: ollama pull nomic-embed-text
    embeddings = OllamaEmbeddings(
        model="nomic-embed-text",
        base_url="http://localhost:11434"
    )
    
    # Create the Chroma vector database
    db = Chroma.from_documents(
        documents=chunks, 
        embedding=embeddings, 
        persist_directory=CHROMA_PATH
    )
    
    print(f"Success! Local Vector database built at {os.path.abspath(CHROMA_PATH)}")
    return db

if __name__ == "__main__":
    print("Starting Local Ollama RAG Pipeline Setup...")
    
    try:
        # 1. Load and split the text
        review_chunks = load_and_chunk_data()
        
        # 2. Embed and store
        vector_db = build_vector_database(review_chunks)
        
    except Exception as e:
        print(f"An error occurred: {e}")