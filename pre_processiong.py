from input_output import Output_Response
from Prompts_RV_10_07 import all_prompts

def pre_processing(req):
    # Checking for page is present in prompts 
    if req.currentPage not in all_prompts :
        return Output_Response("I403")
    # Checking for empty question
    if req.question.strip() == "":
        return Output_Response("I404")
    return req