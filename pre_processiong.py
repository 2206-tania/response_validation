from input_output import Output_Response
from constants import pages_mapping

def pre_processing(req):
    # Checking for page is present in prompts 
    if req.currentPage not in pages_mapping :
        return Output_Response("I403")
    # Checking for empty question
    if req.question.strip() == "":
        return Output_Response("I404")
    return req