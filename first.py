# ---- SSL Fix for macOS -----------------------------------------------------
import ssl
import urllib3
import requests
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry

# Disable SSL verification
ssl._create_default_https_context = ssl._create_unverified_context
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Monkey patch requests to ignore SSL
original_get = requests.get
def patched_get(*args, **kwargs):
    kwargs['verify'] = False
    return original_get(*args, **kwargs)
requests.get = patched_get

# ---- Imports ---------------------------------------------------------------
from langchain.chains import RetrievalQA                          # the classic RAG chain
from langchain_community.vectorstores import FAISS               # in-memory vector store
from langchain_openai import OpenAIEmbeddings, ChatOpenAI        # embeddings + LLM
from langchain.prompts import PromptTemplate                      # custom prompt

# ---- 1) Tiny "corpus" (our knowledge base) -------------------------------
documents = [
    "The Eiffel Tower is in Paris and was completed in 1889.",
    "The Great Wall of China is a historic landmark spanning over 13,000 miles.",
    "Mount Everest is the tallest mountain, standing at 8,848 meters."
]

# ---- 2) Build the vector store -------------------------------------------
# Turns texts into vectors and stores them in FAISS so we can retrieve by similarity.
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vector_store = FAISS.from_texts(documents, embeddings)

# ---- 3) Make a retriever --------------------------------------------------
# The retriever fetches the top-k most relevant chunks for each query.
retriever = vector_store.as_retriever(search_kwargs={"k": 3})

# ---- 4) Write the prompt --------------------------------------------------
# RetrievalQA’s default “stuff” chain expects variables named **context** and **question**.
template = """You are a helpful assistant. Use the context to answer the question.
Context:
{context}
Question:
{question}

Answer concisely in 2–3 sentences."""
prompt = PromptTemplate(input_variables=["context", "question"], template=template)

# ---- 5) Pick the LLM ------------------------------------------------------
# temperature=0 => deterministic; swap model to what you have access to.
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
# If you must route via your own gateway, you can pass:
# llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, base_url=os.getenv("OPENAI_BASE_URL"))

# ---- 6) Build the RAG chain ----------------------------------------------
# RetrievalQA wires: query -> retriever -> prompt -> LLM.
rag_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=retriever,
    chain_type_kwargs={"prompt": prompt},
    return_source_documents=True,   # handy for debugging/explanations
)

# ---- 7) Ask a question ----------------------------------------------------
query = "Where is the Eiffel Tower and when was it completed?"
result = rag_chain.invoke({"query": query})

print("Q:", query)
print("\nAnswer:", result["result"])
print("\nSources:")
for i, doc in enumerate(result["source_documents"], start=1):
    print(f"{i}. {doc.page_content}")
