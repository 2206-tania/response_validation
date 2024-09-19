
import os 
from dotenv import load_dotenv
from langchain import hub
from langsmith import Client


from Prompts_RV import all_prompts

load_dotenv()
os.environ["LANGCHAIN_TRACING_V2"] = "true" 
os.environ["LANGCHAIN_API_KEY"] = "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"
os.environ["LANGCHAIN_PROJECT"] = "friday_session"



def parse_string(prompt):
    ans = ""
    for item in prompt :
        ans += item
        if item in ["{" ,"}"]:
            ans += item 
    return ans
            

# prompt nomenclature 
# "rv" + page name in lowercase
#  "." is replaced by _


all_pages =['1-startGreeting', '2-iceBreakingIntroduction', '3-roleInformation', '4-educationalBackground.Q1', '4-educationalBackground.Q2', '4-educationalBackground.Q3', '4-educationalBackground.Q4', '5-workExperience.Q1', '5.2-workExperience.Q2', '5.2-workExperience.Q3', '5.2-workExperience.Q4', '5.2-workExperience.Q5', '8-screener.Q1', '8-screener.Q2', '8-screener.Q3', '8-screener.Q4', '8-screener.Q5', '8-screener.Q6', '8-screener.Q7', 'agencyName', 'candidateAge', 'candidateCity', 'candidateDocuments', 'candidateHobbies', 'candidateName', 'candidateQualification', 'employeeID', 'fatherName', 'higherEducation', 'joiningDate', 'officePresence', 'previousOrganization', 'previousSalary', 'previousTenure', 'reasonForLeaving', 'referralName', 'rolePreference', 'rotationalShift', 'salaryExpectation', 'totalWorkExperience', 'willingToRelocate']


# all_pages =['1-startGreeting']
def get_all_prompts(all_pages):
    all_prompts = {}
    for page in all_pages :
        prompt_url = get_prompt_url(page)
        current_page_prompt  = hub.pull(prompt_url)
        all_prompts[page] = current_page_prompt
    return all_prompts

def get_prompt_url(page_name):
    page_name = page_name.lower()
    ans = ""
    for item in page_name:
        if item == "." :
            item = "_"
        ans += item 
    return "yadavikash7171/" +"rv"+ ans 

def get_all_prompts_url(all_pages):
    dict ={}
    for page in all_pages:
        dict[page] = get_prompt_url(page)
    return dict 

# print(get_all_prompts_url(all_pages))


client = Client()
# print(client)
prompts = client.list_prompts()
print(prompts)
