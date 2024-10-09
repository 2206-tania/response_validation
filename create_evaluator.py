
import os 
from dotenv import load_dotenv
from langchain import hub
from langsmith import Client

from Prompts_RV import all_prompts

from constants import model 
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, SystemMessage
from constants import parser_validation    

load_dotenv()
os.environ["LANGCHAIN_TRACING_V2"] = "true" 
os.environ["LANGCHAIN_API_KEY"] = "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"
os.environ["LANGCHAIN_PROJECT"] = "friday_session"

client = Client()
# exps = client.list_examples(dataset_name="testing")

# print(runs)
# for dataset in datasets:
#     print(dataset)
#     print("\n")

# dataset = client.list_datasets(dataset_name = "testing")
# print(list(dataset))

runs = client.list_runs(project_name="rv_new")
for run in runs :
    print(run)

client.list_runs()

