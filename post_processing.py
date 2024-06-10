from input_output import Output_Response

def post_processing(req):
    # Checking for already rejected request
    if req.status_code != "I200":
        return req
    res = req.res 
    arr = ["if_incomprehensible", "if_jailbreak","if_request_to_repeat", "if_question", "if_ambiguous"]
    
    # Checking for entities available in the output of the output
    for item in arr :
        if item  not in res :
            continue
        if ( isinstance(res[item] , str)) and (res[item].lower() not in ["true","false"]):
            return Output_Response("I401")
        elif ( isinstance(res[item] , str)) :
            if res[item].lower() == "true":
                res[item] = True
            else :
                res[item] = False
        elif not isinstance(res[item] ,bool ):
            return Output_Response("I401")
        
    # Adding if_valid entity in the output response
    ans = {}
    if_valid = True 
    for item in arr :
        if item not in res :
            continue
        ans[item] = res[item]
        if ans[item] == True:
            if_valid = False
    ans["if_valid"] = if_valid
    response = Output_Response("I200", res=ans)
    return response


    