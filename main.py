from input_output import Output_Response, QueryData
from fastapi import FastAPI
from llm import gpt_response
from post_processing import post_processing
from pre_processiong import pre_processing
import random
import time

app = FastAPI()
max_retry_count =3


@app.post("/query/")
async def handle_query(data: QueryData):

    data = pre_processing(data)
    if isinstance(data, Output_Response):
        return data
    else:
        retries =0
        while retries < max_retry_count :
            response = gpt_response(req=data )
            if response.status_code != "I200":
                return response
            response = post_processing(response)
            if response.status_code != "I401":
                break 
            retries +=1 

        return response

