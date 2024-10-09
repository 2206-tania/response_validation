from input_output import Output_Response
from pydantic import BaseModel
from fastapi import FastAPI
from llm_new import gpt_response
from post_processing import post_processing
from pre_processiong import pre_processing
import time


app = FastAPI()
max_retry_count =3
class QueryData(BaseModel):
    languageCode: str
    question: str
    answer : str 
    currentPage : str
    


@app.post("/query")
async def handle_query(data: QueryData):
    start_time = time.time()
    
    data = pre_processing(data)
    if isinstance(data, Output_Response):
        return data
    else:
        retries =0
        # Retries if we gets invalid format of GPT Response
        while retries < max_retry_count :
            print(time.time()-start_time)
            response = gpt_response(req=data )
            if response.status_code != "I200":
                return response
            response = post_processing(response)
            if response.status_code != "I401":
                break 
            retries +=1 
        
        end_time = time.time()
        print(end_time-start_time)
        return response


@app.get("/")
async def dummygetreq():
    return {"connectionStatus": "Connected"}