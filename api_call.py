from http.client import responses

import requests
import urllib3
import ssl
import json

ssl._create_default_https_context = ssl._create_unverified_context
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)



def get_input():
    result_map ={}
    retrieved_contexts_list = []
    header={
    "Accept":"",
    "Accept-Language":"en-GB,en-US;q=0.9,en;q=0.8",
    "Access-Control-Allow-Origin":"*",
    "Content-Type":"application/json"
    }
    payload={"question":"Want to learn pytest-python","chat_history":[]}

    repsonse=requests.post(url="https://rahulshettyacademy.com/rag-llm/ask",
              headers=header,
              json=payload,
              verify=False
              )
    print(json.dumps(repsonse.json(), indent=4, sort_keys=True))

    #print("------------------------------------------------------------------------------")
    result_map["user_input"] = "how many articles and downloadable resources are there in Selenium webdriver python course ?"
    result_map["response"]=repsonse.json()["answer"]

    for j in  repsonse.json()["retrieved_docs"]:
        #print(j["page_content"])
        retrieved_contexts_list.append(j["page_content"])
    result_map["retrieved_contexts"]=retrieved_contexts_list

    return result_map


print(get_input())