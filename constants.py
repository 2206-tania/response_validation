import os
import json
from langchain_openai import AzureChatOpenAI
    
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from input_output import Response_Validation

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
    model = AzureChatOpenAI(azure_endpoint = azure_endpoint ,api_key = api_key,api_version = api_version , deployment_name ="gpt-4o")
    parser_validation = JsonOutputParser(pydantic_object=Response_Validation)
    
    prompt_validation = PromptTemplate(
    template="You are an advanced language model tasked with validating user inputs in conversational contexts and providing a structured JSON output based on specific criteria. Your role is to analyze the given input, identify its language, and any potential issues or concerns, and generate the appropriate output according to the predefined structure.\n{format_instructions}\n{input}\n",
    input_variables=["input"],
    partial_variables={"format_instructions": parser_validation.get_format_instructions()},)


