import os

import pytest
from ragas import SingleTurnSample
from ragas.metrics import LLMContextPrecisionWithoutReference, LLMContextRecall
import api_call

os.environ["OPENAI_API_KEY"]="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"

data =[
    "Want to learn pytest-python",
    "Want to learn python with pytest"
]


#user input : query
#response : responses
#refrerence : Ground truth
#retreive context : top k retreieved docs

# @pytest.mark.asyncio
def test_context_precision(langchain_llm,retreive_data):
    context_precision = LLMContextPrecisionWithoutReference(llm=langchain_llm)
    print(context_precision)
    ## above whole code is configuration done

    sample=SingleTurnSample(
        user_input=retreive_data[0],
        response=retreive_data[1],
        retrieved_contexts=retreive_data[2]

    )
    # get the score
    score=context_precision.single_turn_score(sample)
    print(score)



def test_context_recall(setup_config,retreive_data):
    context_recall=LLMContextRecall(llm=setup_config)

    sample=SingleTurnSample(
        user_input=retreive_data[0],
        response=retreive_data[1],
        reference="23"
    )

    score=context_recall.single_turn_ascore(sample)
    print(score)





@pytest.fixture
def retreive_data():
    li=[]
    for i in api_call.get_input():
        print("Response ---> ", i, "  ===>   ", api_call.get_input()[i])
        if i == "user_input":
            user_input = api_call.get_input()[i]
        elif i == "response":
            response = api_call.get_input()[i]
        else:
            retrieved_contexts = api_call.get_input()[i]

    li.append(user_input)
    li.append(response)
    li.append(retrieved_contexts)

    return li