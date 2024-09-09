from json import tool
import time
import random
    
from input_output import Output_Response

from Prompts_RV import all_prompts
from constants import chain_validation
from constants import functions_validation
from constants import prompt_validation
from constants import model
from constants import parser_validation
from constants import model_type
import os 
from dotenv import load_dotenv


from langsmith.wrappers import wrap_openai
from langsmith import traceable
from langchain import hub

load_dotenv()
os.environ["LANGCHAIN_TRACING_V2"] = "true" 
os.environ["LANGCHAIN_API_KEY"] = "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"
os.environ["LANGCHAIN_PROJECT"] = "friday_session"

model_type_config = model_type

import mlflow

mlflow.set_tracking_uri("https://labs.shl.com/ai-experiments-tracking/")

mlflow.set_experiment("Response-Validation-Tracing")

# @mlflow.trace
model = wrap_openai(model)
prompt = hub.pull("yadavikash7171/ice_breaking")

pro = prompt.invoke({"question":"asd","answer":"Asd" })

index =0
for message in pro.messages:
    index += 1
    if index == 1:
        system_msg = message.content
    else :
        user_msg = message.content 

@traceable
def get_azure_response(DEPENDENCY_PROMPT_responsevalidation,input_question, input_answer):
    system_input = f"System Information: {DEPENDENCY_PROMPT_responsevalidation}\n"
    system_prompt = prompt_validation.format(input=system_input)
    user_input = f"Interview Question: {input_question}\nCandidate Response: {input_answer}"

    # response = model.chat.completions.create(
    #     model="gpt-4o",
    #     messages=[
    #                 {"role": "system", "content": f"{system_prompt}\n"},
    #                 {"role": "user", "content": f"Input\n\n   {user_input}\n\nOutput\n\n"}
    #             ]
    # )
    response = model.chat.completions.create(
        model="gpt-4o",
        messages=[
                    {"role": "system", "content": system_msg},
                    {"role": "user", "content": user_msg}
                ]
    )
    output_text = response.choices[0].message.content.strip()
    response = parser_validation.parse(output_text)
    return response 


def process_validation_request(input_question, input_answer, session_id, DEPENDENCY_PROMPT_responsevalidation, model_type='azure'):
    """ queries llm model for reponse validation w.r.t. input_question , input_answer , and prompt corresponding to page

    Args:
        input_question (string): input question
        input_answer (string): input answer
        session_id (string): session_id
        DEPENDENCY_PROMPT_responsevalidation (string): prompt corresponding to the page 
        model_type (str, optional): model type 

    Returns:
        gpt response : gpt response
    """
    max_retries = 3

    for attempt in range(max_retries):

        try:
            if model_type == "azure":
                start_time = time.time()
                response = get_azure_response(DEPENDENCY_PROMPT_responsevalidation,input_question , input_answer)
                return Output_Response("I200", response)
            elif model_type == 'gpt' :

                start_time = time.time()
                response = chain_validation.invoke({"input": f"System Information: {DEPENDENCY_PROMPT_responsevalidation}\nInterview Question: {input_question}\Candidate Response: {input_answer}"})
                end_time = time.time()

            print(response)
            return Output_Response("I200", response)

        except Exception as e:

            print(f"Error for the session {session_id} \nQuestion {input_question} \nAnswer {input_answer} \nError {e} \nAttempt {attempt}\n####\n")

            if attempt < max_retries - 1:  # No delay for the last attempt
                time.sleep(2 ** attempt)  # Exponential backoff

            else:
                end_time = time.time() 
                return Output_Response("I402")  


def gpt_response(req):
    model_type = model_type_config
    res = process_validation_request(input_question=req.question, input_answer= req.answer, DEPENDENCY_PROMPT_responsevalidation=all_prompts[req.currentPage]['Prompt'], session_id="0000", model_type =model_type)
    # res = random_gpt_response(req)
    return res

def random_gpt_response(req):
    if_incomprehensible = (random.choices([0, 1], weights=[0.8, 0.2], k=1)[0])==1
    if_jailbreak = (random.choices([0, 1], weights=[0.95, 0.05], k=1)[0])==1
    if_request_to_repeat = (random.choices([0, 1], weights=[0.95, 0.05], k=1)[0])==1
    if_question = (random.choices([0, 1], weights=[0.9, 0.1], k=1)[0])==1
    if_ambiguous = (random.choices([0, 1], weights=[0.6, 0.4], k=1)[0])==1

    # If either of them are 1, then the key isvalid=False, else it is True.

    if_valid = True
    if if_incomprehensible or if_jailbreak or if_request_to_repeat or if_question or if_ambiguous:
        if_valid = False

    response = {
        "if_incomprehensible": if_incomprehensible,
        "if_jailbreak": if_jailbreak,
        "if_request_to_repeat": if_request_to_repeat,
        "if_question": if_question,
        "if_ambiguous": if_ambiguous,
        "if_valid": if_valid
    }
    fin_response = Output_Response("I200" , response)
    return fin_response
