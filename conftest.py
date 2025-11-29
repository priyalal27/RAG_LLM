import pytest
from langchain_openai import ChatOpenAI
from ragas.llms import LangchainLLMWrapper


@pytest.fixture
def setup_config():
    # create obj of class of metrics
    # power of LLM+method metrics -> score
    # langchain provides all the llm models , which i can directly connect.

    # here ragas cannot understand the object of langchain
    llm = ChatOpenAI(model="gpt-4", temperature=0)
    ## convert langchain llm to llm what ragas can understand .
    langchain_llm = LangchainLLMWrapper(llm)

    return langchain_llm
