import json
rv_json_path = '/home/vikash.yadav/Response_Validation/response_validation_prompt.json'
with open(rv_json_path, 'r') as all_prompts:
    all_prompts = json.load(all_prompts)
    

def create_prompt(page ):
    page_vals = all_prompts[page]
    general_instruction = page_vals['instructional_prompt']
    examples = page_vals['examples']
    examples_heading = 'A few examples below:'
    question = page_vals['Question']
    final_prompt = general_instruction + '\n' + examples_heading + "\n"
    example_num =0
    
    for item in examples:
        example_num +=1
        final_prompt = final_prompt + 'Example ' +str(example_num) +"\n"
        final_prompt += "Input \n"
        final_prompt += "Question: " + question +"\n" + "Answer: " +item['answer'] +"\n"
        final_prompt += "Output \n"
        output_dict_string = json.dumps(item['output_json'], indent=4)
        final_prompt += output_dict_string + "\n"
        final_prompt += "Reason: " + "\"" + item["reason"] + "\"" +"\n"
        final_prompt += "### \n"
        
    return final_prompt
    
page = "1-startGreeting"
print(create_prompt(page))