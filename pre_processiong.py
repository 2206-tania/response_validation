from input_output import Output_Response
from Prompts_RV import all_prompts

def pre_processing(req):
    if req.currentPage not in all_prompts :
        return Output_Response("I403")
    if req.question.strip() == "":
        return Output_Response("I404")
    if req.answer.strip() == "":
        return Output_Response("I405")
    return req