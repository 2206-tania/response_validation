from constants import chain_validation
from constants import functions_validation
from constants import prompt_validation
from constants import model
from constants import parser_validation
from constants import model_type
import os 
from dotenv import load_dotenv


from langsmith.wrappers import wrap_openai
from langsmith import traceable
from langchain import hub
from langchain.prompts import PromptTemplate
from langchain.prompts import SystemMessagePromptTemplate
from langchain.prompts import HumanMessagePromptTemplate


from langchain_core.prompts import ChatPromptTemplate

from langchain.chains import LLMChain

from langsmith import client

from Prompts_RV import all_prompts

# from langsmith.client import LangSmithClient

load_dotenv()
os.environ["LANGCHAIN_TRACING_V2"] = "true" 
os.environ["LANGCHAIN_API_KEY"] = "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"
os.environ["LANGCHAIN_PROJECT"] = "friday_session"

prompt = hub.pull("yadavikash7171/ice_breaking")
print(type(prompt))

def parse_string(prompt):
    ans = ""
    for item in prompt["Prompt"] :
        ans += item
        if item in ["{" ,"}"]:
            ans += item 
    return ans
            



page = "1-startGreeting"

# system_prompt = SystemMessagePromptTemplate.from_template(PromptTemplate(
#     template = parse_string(all_prompts[page]),
#     input_variables=[]
# ))
system_prompt =SystemMessagePromptTemplate.from_template( parse_string(all_prompts[page]))
user_prompt = HumanMessagePromptTemplate.from_template("Input\n\n   Interview Question: {question}\nCandidate Response: {answer}\n\nOutput\n\n")
# user_prompt = PromptTemplate(
#     template="Input\n\n   Interview Question: {question}\nCandidate Response: {answer}\n\nOutput\n\n",
#     input_variables=["question","answer"],
#     role = "user"
# )
print(user_prompt)
final_prompt = ChatPromptTemplate.from_template([
    system_prompt, 
    user_prompt
])


# url = hub.push_prompt(page, object=final_prompt)


