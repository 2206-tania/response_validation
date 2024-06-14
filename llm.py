from json import tool
import time
import random
    
from input_output import Output_Response

from Prompts_RV import all_prompts
from constants import chain_validation
from constants import functions_validation
from constants import pages_mapping
from constants import prompt_validation
from constants import model
from constants import parser_validation
from constants import model_type
model_type_config = model_type

def process_validation_request(input_question, input_answer, session_id, DEPENDENCY_PROMPT_responsevalidation, model_type='gpt'):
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
                input_text = f"System Information: {DEPENDENCY_PROMPT_responsevalidation}\nInterview Question: {input_question}\Candidate Response: {input_answer}"
                prompt = prompt_validation.format(input=input_text)
                response = model.chat.completions.create(
                    model="gpt-4o",
                    messages=[
                                {"role": "system", "content": f"{prompt}\n"},
                                {"role": "user", "content": f"Input\n\n   {input_text}\n\nOutput\n\n"}
                            ]
                )
                output_text = response.choices[0].message.content.strip()
                response = parser_validation.parse(output_text)
                end_time = time.time()
                print(response)
                return Output_Response("I200", response)
            elif model_type == 'gpt' :

                start_time = time.time()
                response = chain_validation.invoke({"input": f"System Information: {DEPENDENCY_PROMPT_responsevalidation}\nInterview Question: {input_question}\Candidate Response: {input_answer}"})
                end_time = time.time()
            
            # elif model_type=='claude':
            #     start_time = time.time()
                
            #     user_messages = [{'role': 'user', 'content': f"Interview Question: {input_question}\Candidate Response: {input_answer}"}]
                
            #     response = tool(model=model_name, messages=user_messages, tools=functions_validation,
            #                   tool_choice=None, multiple_tools=True, attach_system=DEPENDENCY_PROMPT_responsevalidation,
            #                   max_tokens=500,)
                
            #     end_time = time.time()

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
    res = process_validation_request(input_question=req.question, input_answer= req.answer, DEPENDENCY_PROMPT_responsevalidation=all_prompts[pages_mapping[req.currentPage]]['Prompt'], session_id="0000", model_type =model_type)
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
