import os
import json
from openai import AzureOpenAI

from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from input_output import Response_Validation

pages_mapping= { "candidateName":"2-iceBreakingIntroduction", "referralName":"3-roleInformation", "candidateCity": "2-iceBreakingIntroduction", "candidateHobbies":"2-iceBreakingIntroduction", "candidateQualification":"4-educationalBackground.Q1", "higherEducation":"4-educationalBackground.Q3", "previousOrganization":"5-workExperience.Q1", "previousTenure":"5-workExperience.Q1", "reasonForLeaving":"5.2-workExperience.Q3", "previousSalary":"5.2-workExperience.Q5", "candidateDocuments":"4-educationalBackground.Q4", "rolePreference":"8-screener.Q1", "rotationalShift":"8-screener.Q5", "willingToRelocate":"8-screener.Q4", "officePresence":"8-screener.Q6", "salaryExpectation":"5.2-workExperience.Q4", "joiningDate":"8-screener.Q7" }

config = open('config.json')
config = json.load(config)
open_ai_creds_file = open('api_creds.json')
open_ai_creds = json.load(open_ai_creds_file)

chain_validation = None
functions_validation = None
prompt_validation = None
parser_validation = None
model= None
model_type = config["model-type"]

if config["model-type"] == "gpt":
    os.environ['OPENAI_API_KEY']=open_ai_creds["api_key"]
    model_name = open_ai_creds["model_name"]
    model = ChatOpenAI(temperature=0, model=model_name)
    parser_validation = JsonOutputParser(pydantic_object=Response_Validation)
    prompt_validation = PromptTemplate(
    template="You are an advanced language model tasked with validating user inputs in conversational contexts and providing a structured JSON output based on specific criteria. Your role is to analyze the given input, identify its language, and any potential issues or concerns, and generate the appropriate output according to the predefined structure.\n{format_instructions}\n{input}\n",
    input_variables=["input"],
    partial_variables={"format_instructions": parser_validation.get_format_instructions()},)
    chain_validation = prompt_validation | model | parser_validation
elif config["model-type"] == "azure":
    azure_endpoint=open_ai_creds["endpoint"]
    api_key = open_ai_creds["api_key"]
    api_version = open_ai_creds["api_version"]
    model = AzureOpenAI(azure_endpoint = azure_endpoint ,api_key = api_key,api_version = api_version)
    parser_validation = JsonOutputParser(pydantic_object=Response_Validation)
    
    prompt_validation = PromptTemplate(
    template="You are an advanced language model tasked with validating user inputs in conversational contexts and providing a structured JSON output based on specific criteria. Your role is to analyze the given input, identify its language, and any potential issues or concerns, and generate the appropriate output according to the predefined structure.\n{format_instructions}\n{input}\n",
    input_variables=["input"],
    partial_variables={"format_instructions": parser_validation.get_format_instructions()},)

# elif config["model-type"] == "claude":
#     model_name = open_ai_creds["model_name"]
#     functions_validation = [{
#         "name": "Response_Validation",
#         "description": "Process the given input and generate a structured JSON output containing comprehensive information about the input's validity.",
#         "parameters": Response_Validation.model_json_schema()
#     }]

