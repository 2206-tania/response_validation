import csv 
import json

rv_json_path = '/home/vikash.yadav/Response_Validation/response_validation_prompt.json'
with open(rv_json_path, 'r') as rv_prompts_json:
    rv_prompts_json = json.load(rv_prompts_json)

def create_examples_prompt(page):
    page_vals = rv_prompts_json[page]
    examples = page_vals['examples']
    examples_heading = 'A few examples below:'
    question = page_vals['Question']
    example_num =0
    
    examples_prompt =  examples_heading + "\n"
    for item in examples:
        example_num +=1
        examples_prompt += 'Example ' +str(example_num) +"\n"
        examples_prompt += "Input \n"
        examples_prompt += "Question: " + question +"\n" + "Answer: " +item['answer'] +"\n"
        examples_prompt += "Output \n"
        output_dict_string = json.dumps(item['output_json'], indent=4)
        examples_prompt += output_dict_string + "\n"
        examples_prompt += "Reason: " + "\"" + item["reason"] + "\"" +"\n"
        examples_prompt += "### \n"
    return examples_prompt

csv_data = []
for page in rv_prompts_json :
    obj = {}
    question = rv_prompts_json[page]["Question"]
    examples_prompt= create_examples_prompt(page)
    all_examples = rv_prompts_json[page]["examples"]
    for example in all_examples:
        answer = example["answer"]
        output = example["output_json"]
        csv_data.append({"question":question, "answer":answer, "examples":examples_prompt})
        for key in output :
            csv_data[-1][key] = output[key]
        break
    break 

# Specify the file name
filename = "rv_dataset.csv"

# Create and write to the CSV file
with open(filename, mode='w', newline='') as file:
    # Get the fieldnames from the keys of the first object
    fieldnames = csv_data[0].keys()
    
    # Create a writer object
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    
    # Write the header (column names)
    writer.writeheader()
    
    # Write the data rows
    writer.writerows(csv_data)

print(f"CSV file '{filename}' created successfully!")