# Response Validation

## Clone the repository

```bash
git clone https://bitbucket-p.shl.systems/scm/~vikash.yadav1/response_validation.git
```

## Move to repository

```bash
cd response_validation
```

## Store api credentials in api_creds.json directory
```json
    {
    "api_key":"***************",
    "model_name" :"************"
    }
```
## Create a virtual env
###
```bash
virtualenv venv
```
## Activate the virtual-enviornment 
###
    source  venv/bin/activate

## Install the dependencies
###
```bash
pip install -r requirements.txt
```
## Run Command
###
uvicorn main:app --host 192.168.56.231 --port 4041



##
Input Format :
###
    {
        question : str
        answer : str
        currentPage : str
        languageCode : str
    }
##
Output Format :
###
    {
        "if_incomprehensible": bool,
        "if_jailbreak": bool,
        "if_request_to_repeat": bool,
        "if_question": bool,
        "if_ambiguous": bool,
        "if_valid": bool
    }
##
Status Codes :
###
    I200 : Correct
    I401 : Invalid GPT Response Format
    I402 : Invalid GPT Response
    I403 : Page Not Found
    I404 : Question is Empty
    I405 : Answer is Empty

    Possible Pages 
    ['1-startGreeting',
    '2-iceBreakingIntroduction',
    '3-roleInformation',
    '4-educationalBackground.Q1',
    '4-educationalBackground.Q2', 
    '4-educationalBackground.Q3', 
    '4-educationalBackground.Q4', 
    '5-workExperience.Q1', 
    '5.2-workExperience.Q2', 
    '5.2-workExperience.Q3', 
    '5.2-workExperience.Q4', 
    '5.2-workExperience.Q5', 
    '8-screener.Q1', 
    '8-screener.Q2', 
    '8-screener.Q3', 
    '8-screener.Q4', 
    '8-screener.Q5', 
    '8-screener.Q6', 
    '8-screener.Q7']