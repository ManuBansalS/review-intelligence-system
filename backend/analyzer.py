import os
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate

# Setup paths to point to your new local database
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(CURRENT_DIR, '..', 'data')
CHROMA_PATH = os.path.join(DATA_DIR, 'chroma_db_local')

def analyze_reviews(business_name: str):
    """Retrieves relevant chunks and summarizes them using a local LLM."""
    
    # 1. Connect to the existing local Chroma database
    print("Connecting to local ChromaDB...")
    embeddings = OllamaEmbeddings(
        model="nomic-embed-text",
        base_url="http://localhost:11434"
    )
    db = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)

    # 2. Set up the Retriever
    # We ask it to pull the top 10 most relevant chunks of text
    retriever = db.as_retriever(search_kwargs={"k": 10})

    # 3. Initialize the Local LLM
    print("Waking up Llama 3...")
    llm = Ollama(model="llama3", base_url="http://localhost:11434")

    # 4. Design the Prompt Template
    # This strictly commands the LLM to only use the retrieved context, preventing hallucinations.
    system_prompt = (
        "You are an expert business analyst. Based ONLY on the following retrieved reviews, "
        "provide a concise summary of the top 3 Pros and top 3 Cons for this business. "
        "Do not invent any information. If there is not enough data for 3 cons, list what you can.\n\n"
        "Format your output with clear 'Pros:' and 'Cons:' headings.\n\n"
        "Context:\n{context}"
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}")
    ])

    # 5. Build the RAG Chain
    # Combine the LLM, the prompt, and the database retriever into one seamless pipeline
    question_answer_chain = create_stuff_documents_chain(llm, prompt)
    rag_chain = create_retrieval_chain(retriever, question_answer_chain)

    # 6. Execute!
    query = f"What are the general pros and cons of {business_name}?"
    print(f"Analyzing reviews for: '{business_name}'...")
    
    response = rag_chain.invoke({"input": query})
    return response["answer"]

if __name__ == "__main__":
    # Change this to whatever business you downloaded the Yelp data for!
    target = "Starbucks" 
    
    print(f"Starting RAG Synthesis Pipeline...")
    try:
        final_report = analyze_reviews(target)
        
        print(f"FINAL REVIEW INTELLIGENCE REPORT: {target.upper()}\n")
        print(final_report)
        
    except Exception as e:
        print(f"An error occurred: {e}")