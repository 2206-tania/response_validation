from json import tool
import time
import random
    
from input_output import Output_Response

from Prompts_RV import all_prompts
from constants import chain_validation
from constants import model
from constants import parser_validation
from constants import model_type
import os 
from dotenv import load_dotenv


from langsmith import traceable
from langchain import hub
import json


load_dotenv()
os.environ["LANGCHAIN_TRACING_V2"] = "true" 
os.environ["LANGCHAIN_API_KEY"] = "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"
os.environ["LANGCHAIN_PROJECT"] = "friday_session"

model_type_config = model_type

prompt = None
prompts_url_json_path ="/home/vikash.yadav/Response_Validation/langsmith_prompt_url.json"
with open(prompts_url_json_path, 'r') as file:
    prompts_url = json.load(file)
    
all_pages = []
for page in prompts_url:
    all_pages.append(page)


def get_all_prompts(all_pages):
    all_prompts = {}
    for page in all_pages :
        prompt_url = get_prompt_url(page)
        current_page_prompt  = hub.pull(prompt_url)
        all_prompts[page] = current_page_prompt
    return all_prompts

def get_prompt_url(page_name):
    return prompts_url[page_name]
    
all_prompts = get_all_prompts(all_pages)

@traceable
def call_llm (question , answer):
    chain = prompt | model | parser_validation
    response = chain.invoke({"question" :question,"answer" : answer})
    print(response)
    return response

def parse_response_string(res_str):
    pre_idx = 0
    while pre_idx < len(res_str) and res_str[pre_idx]!= "{":
        pre_idx +=1
    if pre_idx == len(res_str):
        return ""
    
    post_idx = len(res_str) -1 
    while post_idx > pre_idx and res_str[post_idx] !="}":
        post_idx -= 1
    if post_idx <= pre_idx :
        return ""
    return res_str[pre_idx:post_idx] 
     

def get_azure_response(page,input_question, input_answer):
    global prompt 
    prompt = all_prompts[page]
    response = call_llm(input_question , input_answer)
    response = response.content
    if isinstance(response, str):
        response = parse_response_string(response)
    if isinstance(response, dict):
        return response
    output_text = response
    response = parser_validation.parse(output_text)
    return response 


def process_validation_request(input_question, input_answer, session_id, page, model_type='azure'):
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
                response = get_azure_response(page,input_question , input_answer)
                return Output_Response("I200", response)
            elif model_type == 'gpt' :
                DEPENDENCY_PROMPT_responsevalidation = all_prompts[page]
                start_time = time.time()
                response = chain_validation.invoke({"input": f"System Information: {DEPENDENCY_PROMPT_responsevalidation}\nInterview Question: {input_question}\Candidate Response: {input_answer}"})
                end_time = time.time()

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
    res = process_validation_request(input_question=req.question, input_answer= req.answer, page=req.currentPage, session_id="0000", model_type =model_type)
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
