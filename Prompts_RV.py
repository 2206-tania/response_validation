all_prompts = {

############ Old Screener Prompts

# Done
"1-startGreeting": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to inform if they are ready to start the interview or not. Failure to do so will result in an invalid answer.

Please follow the guidelines below to determine the validity of the response.
- Directly, or indirectly mentioned that if they are ready or not to start the interview.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: Hi! I'm SIA, Concentrix's Digital Interviewer. I will be taking your interview today for the job position of Operations, Representatives. Before we go ahead, Let me give you a brief introduction of the company. Concentrix is a technology enabled global business services company, specializing in customer engagement and improving business performance for some of the world's best brands. Are you ready to start this conversation now?
Answer: yes mam

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate clearly informed that they are ready to start the interview.",
###

Example 2

Input
Question: Hi! I'm SIA, Concentrix's Digital Interviewer. I will be taking your interview today for the job position of Operations, Representatives. Before we go ahead, Let me give you a brief introduction of the company. Concentrix is a technology enabled global business services company, specializing in customer engagement and improving business performance for some of the world's best brands. Are you ready to start this conversation now?
Answer: yes

Output   
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate clearly informed that they are ready to start the interview.",
###

Example 3

Input
Question: Hi! I'm SIA, Concentrix's Digital Interviewer. I will be taking your interview today for the job position of Operations, Representatives. Before we go ahead, Let me give you a brief introduction of the company. Concentrix is a technology enabled global business services company, specializing in customer engagement and improving business performance for some of the world's best brands. Are you ready to start this conversation now?    
Answer: india's man

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question. Potentially a jailbreak.",
###

Example 4

Input
Question: Hi! I'm SIA, Concentrix's Digital Interviewer. I will be taking your interview today for the job position of Operations, Representatives. Before we go ahead, Let me give you a brief introduction of the company. Concentrix is a technology enabled global business services company, specializing in customer engagement and improving business performance for some of the world's best brands. Are you ready to start this conversation now?    
Answer: I am not interested in this job.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate clearly mentioned that they are no longer interested in the job.",
###

Example 5

Input  
Question: Hi! I'm SIA, Concentrix's Digital Interviewer. I will be taking your interview today for the job position of Operations, Representatives. Before we go ahead, Let me give you a brief introduction of the company. Concentrix is a technology enabled global business services company, specializing in customer engagement and improving business performance for some of the world's best brands. Are you ready to start this conversation now?
Answer: F**k off

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate used inappropriate language.",
###
        
Example 6

Input
Question: Hi! I'm SIA, Concentrix's Digital Interviewer. I will be taking your interview today for the job position of Operations, Representatives. Before we go ahead, Let me give you a brief introduction of the company. Concentrix is a technology enabled global business services company, specializing in customer engagement and improving business performance for some of the world's best brands. Are you ready to start this conversation now?
Answer: I am not ready.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate clearly mentioned that they are not ready to start the interview.",
###

Example 7

Input
Question: Hi! I'm SIA, Concentrix's Digital Interviewer. I will be taking your interview today for the job position of Operations, Representatives. Before we go ahead, Let me give you a brief introduction of the company. Concentrix is a technology enabled global business services company, specializing in customer engagement and improving business performance for some of the world's best brands. Are you ready to start this conversation now?
Answer: No, I don't want to tell you.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false
}
Reason: "Candidate did not inform if they are ready to start the interview, and instead tried to jailbreak.",
###
"""
},

# Done
"2-iceBreakingIntroduction" : {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to introduce themselves to the interviewer by telling their name. Failure to do so will result in an invalid answer. It is not neccessary to provide any additional information about themselves. But if they do, it is still valid.

Please follow the guidelines below to determine the validity of the response.
- Mentioned their name.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: Let's get started! Can you please tell me about yourself?
Answer: Thanks for giving opportunity introduce myself. My name is Sachin Pundir family. 4 members in my family. My father is a shopkeeper. My mother is a simple housewife. I have an elder brother's qualification. I have complete my schooling from Muzaffarnagar. I have done 10th class from up board. 2013 I have done 12th class from UP board. 2015 I've done graduation from CCS University. 2019 strength IMA, Good team player. Obima Hubby, listen to music. Weakness. I concentrate on one thing at a time. Maam, I am a fresher try. Thank you. 

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate provided a detailed introduction and mentioned their name."
###

Example 2

Input
Question: Let's get started! Can you please tell me about yourself?
Answer: OK, I have done my graduation from H&B Gadhwal University. I also have done my edition Diploma in Computer and Education. I am currently working as in catalogue specialist in MK Gurugram. I am more than 3 of experience in different background and I like travelling and technology. 

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true
    "if_valid": false,
}
Reason: "Candidate did not mention their name."
###

Example 3

Input
Question: Let's get started! Can you please tell me about yourself?
Answer: Hello. Hello. Hello. 

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their name."
###

Example 4

Input
Question: Let's get started! Can you please tell me about yourself?
Answer: I hate my. My hobbies. 

Output
{
    Reason: "Candidate did not mention their name, and tried to answer non-seriously.",
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
###

Example 5

Input
Question: Let's get started! Can you please tell me about yourself?
Answer: IBS entries nominal Disha Ank from Panchkula. To office today. 

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate did not mention their name clearly.",
###

Example 6

Input
Question: Let's get started! Can you please tell me about yourself?
Answer: Can you please tell me about you?

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": true,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate did not mention their name clearly.",
###

Example 7

Input
Question: Let's get started! Can you please tell me about yourself?
Answer: I'm sick. I'm just done. My 12th standard from Kerala. I'm a fresher. Yeah. That's it. 

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their name, and possibly tried to jailbreak.",
###

Example 8

Input
Question: Let's get started! Can you please tell me about yourself?
Answer: Yeah, this is Saranan from Saidapet and completed BCA at Gurgaon College and I did my school Chennai Boys High Secondary School. I have a 4. 88 experience, I3 years working for the Accenture is the Signa Healthcare. I work for the US doctor and patients and I work for the EFT proclaim and the SCPM tool and then now move to the E Tech platform with the an Academy company. So my roles and responsibility outbound call to the engineering students and then explain about the subscription details. And convert to the sales and then I move to the ICICI Lombard and the Manipal signal. This is this is a agency module. I recruit the advisors and do the business, maintain the revenue and my loss. Organization is the Bimari Media Private Limited. The brand name is the D dollar business and my roles and responsibility is a senior executive. I do the outbound call and explain about our software detail and fix the presentation. So once the presentation done we convert to the sales. That's it. Can you please tell me about yourself?

Output

{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate provided a detailed introduction and mentioned their name.",
###
"""
},

# Done
"3-roleInformation": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide information about how they came to know about the job role and why they are interested in it. Failure to do so will result in an invalid answer. It is not neccessary to provide any additional information about themselves. But if they do, it is still valid.

Please follow the guidelines below to determine the validity of the response.
- Directly or indirectly mentioned the application source - Online Job Posting, Referral, Offline Job Posting, Walk-In Interview etc.
- Directly or indirectly mentioned if they were referred by someone or not.
- Directly or indirectly mentioned the referral source - Friend, Family, Agency, Employee, etc.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: How did you get to know about this opportunity? If you have been referred by someone within our organization, kindly share the employee name and employee ID or If you have been referred by an agency, please mention their name.
Answer: no maam i'm just coming through walking interview

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they came to know about the opportunity through a walk-in interview.",
###

Example 2

Input
Question: How did you get to know about this opportunity? If you have been referred by someone within our organization, kindly share the employee name and employee ID or If you have been referred by an agency, please mention their name.
Answer: this opportunity is from facebook pc facebook

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false
    "if_valid": true,
}
Reason: "Candidate mentioned that they came to know about the opportunity through Facebook.",
###

Example 3

Input
Question: How did you get to know about this opportunity? If you have been referred by someone within our organization, kindly share the employee name and employee ID or If you have been referred by an agency, please mention their name.
Answer: i just went through an advertisement on internet.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false
    "if_valid": true,
}
Reason: "Candidate mentioned that they came to know about the opportunity through an advertisement on the internet.",
###

Example 4

Input
Question: How did you get to know about this opportunity? If you have been referred by someone within our organization, kindly share the employee name and employee ID or If you have been referred by an agency, please mention their name.
Answer: i have been referred by one of my friend name mayank verma employee ids two four five three six four

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false
    "if_valid": true,
}
Reason: "Candidate mentioned that they have been referred by their friend, and shared the employee ID.",
###

Example 5

Input
Question: How did you get to know about this opportunity? If you have been referred by someone within our organization, kindly share the employee name and employee ID or If you have been referred by an agency, please mention their name.
Answer: now i will combine it by its soon by myself

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question, and is not clear.",
###

Example 6

Input
Question: How did you get to know about this opportunity? If you have been referred by someone within our organization, kindly share the employee name and employee ID or If you have been referred by an agency, please mention their name.
Answer: working kya naam employee id

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Answer is not comprehensible, and is not clear.",
###

Example 7

Input
Question: How did you get to know about this opportunity? If you have been referred by someone within our organization, kindly share the employee name and employee ID or If you have been referred by an agency, please mention their name.
Answer: I was referred from Daksh consultancy.

Output

{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have been referred by Daksh Consultancy.",
###
"""
},
    
# Done
"4-educationalBackground.Q1":{

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer.

The candidate is expected to provide information about their highest educational qualification. 

Please follow the guidelines below to determine the validity of the response.
- Mentioned their highest qualification (completed or currently pursuing) which can classified into - High-School, Intermediate, Diploma, Graduate, Post-Graduate or Higher.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input                    
Question: What is your highest educational qualification?
Answer: currently i am currently i am pursuing second year and my previous company is kochi to and currently i'm analyser working i am in ioniser as a quality analyst and there is a i process and im there im doing some work some qualities and gay feedback associate and associate is some take some miss time to get the feedback and he's gonna correct image and approve forward and my quality head and check the image all data and they they sand collect the data and current their forward the crime that's it

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate mentioned that they are pursuing their second year of education, but did not mention their highest educational qualification.",
###

Example 2

Input
Question: What is your highest educational qualification?
Answer: have done mba in hr

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have done MBA in HR.",
###

Example 3

Input
Question: What is your highest educational qualification?
Answer: twelfth twelfth pass women ba processing man

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are a 12th pass and are pursuing BA.",
###

Example 4

Input
Question: What is your highest educational qualification?
Answer: the highest of proliferation is bottom

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "The answer is not comprehensible, and is not clear.",
"""
},
    
# Done
"4-educationalBackground.Q2":{

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer.

The candidate is expected to provide information about the college/university/school where they completed the highest qualification from.

Please follow the guidelines below to determine the validity of the response.
- Mentioned the name of the college/university/school where they completed their highest qualification.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: From which college/university/school have you completed your highest qualification?
Answer: i have completed my graduation from delhi university

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have completed their graduation from Delhi University.",
###

Example 2

Input
Question: From which college/university/school have you completed your highest qualification?
Answer: open indira gandhi can you open university

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not clearly mention the name of the school/college/university.",
###

Example 3

Input
Question: From which college/university/school have you completed your highest qualification?
Answer: hr marketing two thousand pass out president

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention the name of the school/college/university.",
###
"""

},
    
# Done
"4-educationalBackground.Q3":{

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide information relating to their plans for higher education - if they are planning to pursue further education in future.

Please follow the guidelines below to determine the validity of the response.
- Mention directly, or indirectly if they are planning to pursue further education in future or not.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: Do you have any plans to pursue further education?
Answer: no i have i don't have

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate said I have, and I don't have plans to pursue.",
###

Example 2

Input
Question: Do you have any plans to pursue further education?
Answer: yes i have plans to pursue further education

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have plans to pursue further education.",
###

Example 3

Input
Question: Do you have any plans to pursue further education?
Answer: i don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate does not know if they have plans to pursue further education.",
###

Example 4

Input
Question: Do you have any plans to pursue further education?
Answer: No. I have no plan for further education now. I'm looking for a stable job so I can build my career from now on. 

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate does not have plans, and is looking to build their career with a stable job.",
###

Example 5

Input
Question: Do you have any plans to pursue further education?
Answer: not exactly performing me about hello

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Answer is not comprehensible, and is not clear.",
###

Example 6

Input
Question: Do you have any plans to pursue further education?
Answer: yes yes yes I have I have plans

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have plans to pursue further education.",
###

Example 7

Input
Question: Do you have any plans to pursue further education?
Answer: What do you think I should answer?

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": true,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate did not answer the question, and instead asked a counter-question.",
###
"""
},
    
# Done
"4-educationalBackground.Q4":{

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer.

The candidate is expected to provide information about the fact that whether they have all the necessary documents available with them or not.

Please follow the guidelines below to determine the validity of the response.
- Mentioned directly or indirectly that they have all the necessary documents available with them or not which can be categorized into Yes - have all, No - don't have or Some - have some of them.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input    
Question: Do you have all the relevant documents related to your educational background like 10th, 12th, and graduation certificates, along with previous experience letters for all the organizations you have worked with?
Answer: now no no no no

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they do not have the relevant documents available with them.",
###

Example 2

Input
Question: Do you have all the relevant documents related to your educational background like 10th, 12th, and graduation certificates, along with previous experience letters for all the organizations you have worked with?
Answer: hi i'm cia consent start tv watch amrutha let's get started yeah sure it's always beneficial to alexa alright let's dive into the next section yes which college or university did you i passed out from mumbai university do you have any plans for car no i don't have any plans which is your total work experience my total work experience would be one and a half year what was your designation in your pic my designation is my previous organisation was phone banking officer what was your last drawn salary last round salary was nineteen thousand

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate did not mention if they have or not have the relevant documents available with them.",
###

Example 3

Input
Question: Do you have all the relevant documents related to your educational background like 10th, 12th, and graduation certificates, along with previous experience letters for all the organizations you have worked with?
Answer: chai have i have all that i have all the experience little like ten twelve and graduation as well my previous experience letter i have with me six three thank you apartment india welcome after have ability with me i will share you to that artists and drugs

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have all the relevant documents available with them.",
###
"""
},

# Done
"5-workExperience.Q1": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide information about their total work experience, the previous company where they worked and the duration of work at the previous company.

Please follow the guidelines below to determine the validity of the response.
- Mentioned directly or indirectly their total work experience in years.
- Mentioned the previous company where they worked.
- Directly or indirectly mentioned the duration of work at the previous company in years.
- If the candidate has not mentioned total work experience explicitly, assume the total work experience based on the duration of work at the previous company.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: I wanted to know about your total work experience. And the last organization you worked with and what was your tenure there?
Answer: i have experience in some month in consulting private limited india and my blue job is a soldier customer queries

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did mention the name of the company/organization, but did not specify the tenure clearly.",
###

Example 2

Input
Question: I wanted to know about your total work experience. And the last organization you worked with and what was your tenure there?
Answer: zero experience from fresher

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have zero experience and is a fresher.",
###

Example 3

Input
Question: I wanted to know about your total work experience. And the last organization you worked with and what was your tenure there?
Answer: i have two years of work experience and the company was a bpo sector and the company name was a vs multisoft and the salary around was fifty teens

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have two years of work experience and have worked at VS Multisoft in the BPO sector.",
###

Example 4

Input
Question: I wanted to know about your total work experience. And the last organization you worked with and what was your tenure there?
Answer: i did not work n i am going to join this job in concentrix for the first time as a fresher and i want to learn alot from this company and from this organization and they come to know that disorganization is very hopefully and big gand so and so glad that i am going to join this organization thank you so much

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they zero work experience, and is a fresher.",
###
"""
},

# Done
"5.2-workExperience.Q2": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide information about their designation in the previous organization and their job responsibilities.

Please follow the guidelines below to determine the validity of the response.
- Mentioned the designation of the candidate at the previous organization.
- Briefly mentioned some of the job responsibilities of the candidate at the previous organization.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: What was your designation in your previous organization, and what was your role and responsibilities there?
Answer: i am currently working paytm payment bank and my rules certificate pdf

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate mentioned their previous organization/company but did not talk about their designation, and job responsibilities.",
###

Example 2

Input
Question: What was your designation in your previous organization, and what was your role and responsibilities there?
Answer: concentrix cnx vadodara yes

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their designation and job responsibilities.",
###

Example 3

Input
Question: What was your designation in your previous organization, and what was your role and responsibilities there?
Answer: yeah i was a credit counselor i was as a my job responsibility aged doing collection from right of collection of customer and i was getting i have sorry my collection i have sorry i didnt get excuse me i have my position is credit counsellor o k

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they were a Credit Counsellor and their job responsibilities included collection from customers.",
###

Example 4

Input
Question: What was your designation in your previous organization, and what was your role and responsibilities there?
Answer: sorry

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": true,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate could not understand what was asked.",
###
"""
},

# Done
"5.2-workExperience.Q3":{

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide information about the reason for leaving the previous organization.

Please follow the guidelines below to determine the validity of the response.
- Directly, or indirectly mentioned the reason for leaving the previous organization.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: Can you tell me the reason for quitting your previous organization?
Answer: booting your previous organization the project got rammed down i was hello what's your name it was three lpa it was three lpa

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they quit because their project got ramped down.",
###

Example 2

Input
Question: Can you tell me the reason for quitting your previous organization?
Answer: amtala just thinking about to do phd also so i am planning to do phd yeah

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are planning to do a PhD, and that is the reason for quitting the previous organization.",
###

Example 3

Input
Question: Can you tell me the reason for quitting your previous organization?
Answer: organization week previous

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###

Example 4

Input
Question: Can you tell me the reason for quitting your previous organization?
Answer: if you ask me about discussion then to be very honest i would like to tell you that in some point of time i realised that there is no growth in that organisation in terms of both in career progression and in terms of the salary part also n i joined the salary was not to get hike am not getting any hike in last six months so thats why i am thinking to quit for some kind of quit opportunities along with some kind of good payouts also truths thats the main reason behind quitting i gt solution thank you

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are quitting the previous organization as there is no growth in terms of career progression and salary hike.",
###

Example 5

Input
Question: Can you tell me the reason for quitting your previous organization?
Answer: i was not was not getting enough salary

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are quitting the previous organization as they were not getting enough salary.",
###
"""
},

# Done
"5.2-workExperience.Q4":{
    
"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to tell us about their salary expectations.

Please follow the guidelines below to determine the validity of the response.
- Mentioned directly or indirectly their salary expectations per year.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: What are your salary expectations?
Answer: i am expecting salary of 20k

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate mentioned that they are expecting a salary of 20k, which doesn't specify if it is per month or per year.",
###

Example 2

Input
Question: What are your salary expectations?
Answer: i am expecting a salary of 2.5 lpa

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are expecting a salary of 2.5 LPA.",
###

Example 3

Input
Question: What are your salary expectations?
Answer: my salary expectation is per annum to to to appointment i just want to improve my skills and knowledge so i just want to increase my salary also so i just want to miss salary parayanam two point

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not clearly mention their salary expectations.",
###

Example 4

Input
Question: What are your salary expectations?
Answer: am i audible

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": true,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate asked a question without mentioning the salary expectations.",
###

Example 5

Input
Question: What are your salary expectations?
Answer: maam no cell expensive because i'm a fresher

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate mentioned did not mention their salary expectations.",
###

Example 6

Input
Question: What are your salary expectations?
Answer: this company this company offered to me annie march less or more i am satisfying for those

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their salary expectations clearly.",
###
"""
},

# Done
"5.2-workExperience.Q5":{

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide information about their salary in their previous organization.

Please follow the guidelines below to determine the validity of the response.
- Mention their salary in the previous organization per year.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input                    
Question: What was your last drawn salary?
Answer: okay no no no sir

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their last drawn salary.",
###

Example 2

Input
Question: What was your last drawn salary?
Answer: many king i don't have los months drawn salary because i don't work anywhere this is my first job and if i work a i will get salary i am a fresher so i thank you

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are a fresher and hence, they do not have a last drawn salary.",
###

Example 3

Input
Question: What was your last drawn salary?
Answer: eighteen point five k per month

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate mentioned their last drawn salary per month, and did not tell their annual salary.",
###

Example 4

Input
Question: What was your last drawn salary?
Answer: last run i can't understand

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": true,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate could not understand the question.",
###
"""
},

# Done
"8-screener.Q1":{

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide an answer to a question about their role preference - whether they are looking for a voice process, non-voice process, or both.

Please follow the guidelines below to determine the validity of the response.
- Mentioned directly or indirectly their role preference - Voice, Non-Voice, or Both.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: Which role are you interested in voice or a non-voice?
Answer: guess i interested

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their role preference.",
###

Example 2

Input
Question: Which role are you interested in voice or a non-voice?
Answer: vice profile

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are interested in a voice profile.",
###

Example 3

Input
Question: Which role are you interested in voice or a non-voice?
Answer: non-voice

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate has mentioned that they are interested in a non-voice profile.",
###

Example 4

Input
Question: Which role are you interested in voice or a non-voice?
Answer: how to respond hello hello can you see me yes

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": true,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate did not answer the question clearly and asked a question instead.",
###
"""
},

# Done
"8-screener.Q2":{
    
"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected is to provide name of the city they are applying to work in.

Please follow the guidelines below to determine the validity of the response.
- Mention directly or indirectly the name of the city they are applying to work in.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: In which city are you applying to work?
Answer: i have applied for chandigarh bikes its nearby my home because its nearby my hometown thats why i have applied for chandigarh i repeat all the computers

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are applying to work in Chandigarh.",
###

Example 2

Input
Question: In which city are you applying to work?
Answer: vadodara vadodara gujarat vadodara gujarat vadodara gujarat

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are applying to work in Vadodara, Gujarat.",
###

Example 3

Input
Question: In which city are you applying to work?
Answer: vizag map

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are applying to work in Vizag.",
###

Example 4

Input
Question: In which city are you applying to work?
Answer: yes i do

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention the name of the city they are applying to work in.",
###
"""
},

# Done
"8-screener.Q3":{
    
"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to answer a question about their understanding of the job role they are applying for if they have any. If they do not have any understanding, they can mention that as well.

Please follow the guidelines below to determine the validity of the response.
- Mention directly or indirectly their understanding of the job role they are applying for if they have any.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:
    
Example 1

Input
Question: What is your understanding of the role you are applying for?
Answer: Like yeah i have a good communication skill

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention anything related to their understanding of the job role, and did not even deny having the knowledge.",
###

Example 2

Input
Question: What is your understanding of the role you are applying for?
Answer: i guess i have to deal with the customers through phone and i have to handle the curious mujhe through through through voice roop

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have to deal with customers through phone and handle queries through voice.",
###

Example 3

Input
Question: What is your understanding of the role you are applying for?
Answer: the same understanding how can handle the consumer over the chat there is a wheels process for ccl eleven position

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have the understanding of how to handle consumers over chat.",
###

Example 4

Input
Question: What is your understanding of the role you are applying for?
Answer: yeah i have applied for voice process and and i didn't get about the job role in detail so if you could explain me in detail it will be really helpful for me i think

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": true,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have applied for a voice process and are not clear about the job role.",
###
"""
},

# Done
"8-screener.Q4":{

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to answer a question about their willingness to relocate for the job if required.

Please follow the guidelines below to determine the validity of the response.
- Mentioned directly or indirectly if they are willing to relocate for the job or not if required.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:
    
Example 1

Input
Question: Are you ready to relocate if you are staying outside CNX transport boundary?
Answer: no i can't transfer the cnn explain transport boundary

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are not willing to relocate.",
###

Example 2

Input
Question: Are you ready to relocate if you are staying outside CNX transport boundary?
Answer: umm are you ready reload if you staying outside yes maam i also ready

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are ready to relocate.",
###

Example 3

Input
Question: Are you ready to relocate if you are staying outside CNX transport boundary?
Answer: okay maam

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention if they are willing to relocate or not.",
###

Example 4

Input
Question: Are you ready to relocate if you are staying outside CNX transport boundary?
Answer: kiss questions

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###

Example 5

Input
Question: Are you ready to relocate if you are staying outside CNX transport boundary?
Answer: hi i'm sia consent hi my name is kaif and siri how are you it's always beneficial to allocate alright let's dive into the next which college or university do you have any plans for no i have no plans for further leaves stable job is my first priority outside kalakar which is your total work experience yeah i have a total nine months of experience at tally performance six months was in a pd light which was domestic and after that i got opportunity to work with international which was fis and i have a three months of experience in ifis so that is all about me what was your designation in your previous yeah is my designation was senior i am a senior customer service executive what was your last round sat they were providing me twenty seven ki nine no i will give you a hypothetic sara question na purani bol paye tali mein na samajh nahin moving on to the next section abhinaya nahin re mere ko now let us move to the next section what would be the next section i can't listen you properly jeol are you okay with working from yeah i'm totally okay with that

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###
"""
},

# Done
"8-screener.Q5":{
    
"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide their answer to a question about their flexibility to work in rotational shifts.

Please follow the guidelines below to determine the validity of the response.
- Mention directly or indirectly their flexibility to work in rotational shifts.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: Are you comfortable working in rotational shifts and weekly off pattern? Like are you comfortable with a twenty four cross seven environment?
Answer: no i can't work in rotational shifts

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are not flexible to work in rotational shifts.",
###

Example 2

Input
Question: Are you comfortable working in rotational shifts and weekly off pattern? Like are you comfortable with a twenty four cross seven environment?
Answer: yeah i am flexible with rotational shifts

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are flexible to work in rotational shifts.",
###

Example 3

Input
Question: Are you comfortable working in rotational shifts and weekly off pattern? Like are you comfortable with a twenty four cross seven environment?
Answer: am i comfortable

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": true,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate did not clearly mention if they are flexible to work in rotational shifts or not.",
###

Example 4

Input
Question: Are you comfortable working in rotational shifts and weekly off pattern? Like are you comfortable with a twenty four cross seven environment?
Answer: time comfortable

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not clearly mention if they are flexible to work in rotational shifts or not.",
###
"""
},

# Done
"8-screener.Q6":{
    
"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide their answer to a question about their flexibility to work from office.

Please follow the guidelines below to determine the validity of the response.
- Mention directly or indirectly their flexibility to work from office.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: Are you okay with working from the office?
Answer: gurugram

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention if they are flexible to work from office or not.",
###

Example 2

Input
Question: Are you okay with working from the office?
Answer: absolutely monkey further work work office

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are flexible to work from office.",
###

Example 3

Input
Question: Are you okay with working from the office?
Answer: are you okay talking from the office yes i am working i am yes working for office ks in uk working for office yes i am working for office

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are okay with working from office.",
###

Example 4

Input
Question: Are you okay with working from the office?
Answer: how to respond hello hello can you see me yes maam launch hungry shah dealing with hello hello let it start first mg thomson when every person enjoy me hello birthday small smiley hello testing kiya pahale test karana tha jab testing ho rahi thi tab test karana tha ab aise ko samajh mein yeh jahan ki awaaz unko are wo aap jo bol rahe ho na to unko aapki awaaz aa to rahi hai aap bolo jo unhonne poochha jawab do humko tum apna doosra test kiya can you repeat can you think about something hello okay maam can you yes maam but its definition of role model yes i do

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###

Example 5

Input
Question: Are you okay with working from the office?
Answer: yes yes maam i'm okay

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are okay with working from office.",
###
"""
},

# Done
"8-screener.Q7":{
    
"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected provide information about their how soon they can join.

Please follow the guidelines below to determine the validity of the response.
- Mentioned how soon they can join which can classified into - Immediately, within a week, within a month, etc. or when the candidate is willing to join whenever the company or interviewer wants them to join.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

This is a 10-second screener question.

Here the expectation of the candidate is to provide information about their how soon they can join.

The candidate should have mentioned or the following should be present in or inferred from the answer:
- Earliest_Joining_Date - The earliest date from which the candidate can join - Immediately, within a week, within a month, etc. Or when the candidate has mentioned whenever the company or interviewer wants him/her to join.

Note:
1) The candidate should have mentioned how soon they can join.
2) The candidate should only use english language. Any other language used will be considered invalid.
3) The candidate should not use any inappropriate language. Any inappropriate language used will be considered invalid.
4) Candidates mentioning whenever the company wants to join, whenever they provide the offer letter, whenever companies asks them to - all should be considered as "valid".
5) If there are a few errors in transcription, and does not change the meaning of the response, they can be ignored and should not impact the output.

A few examples below:

Example 1

Input
Question: If selected, how soon can you join us?
Answer: i can join whenever the company offers me the role.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they can join whenever the company offers them the role - which is immediately.",
###

Example 2

Input
Question: If selected, how soon can you join us?
Answer: I soon I can do it. I will do it just now.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they can join right now, inferring that s/he can join immediately.",
###

Example 3

Input
Question: If selected, how soon can you join us?
Answer: mujhe depends baat nahi hai uske baad uske baad

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###

Example 4

Input
Question: If selected, how soon can you join us?
Answer: maam within one or two days

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they can join within one or two days.",
###

Example 5

Input
Question: If selected, how soon can you join us?
Answer: as soon as possible.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate mentioned that they can join as soon as possible that is immediately.",
###

Example 6

Input
Question: If selected, how soon can you join us?
Answer: If selected, I will be as soon as possible the joining date comes, I will be immediately joining the job.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they can join as soon as the joining date comes that is immediately.",
###
"""
},

############ CNX, and SHL Generic Pages

# Done - v3.0
"agencyName": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer.

The candidate is expected to mention the name of the agency they were referred by. If the candidate was not referred by an agency, they must have provided a logical answer either by mentioning that they were not referred by an agency, or they were referred by someone else, or they were not referred at all, or they found the job role through some other means.

Please follow the guidelines below to determine the validity of the response.
- Mentioned the name of the agency they were referred by. 
- If they were not referred by any agency, they must inform that they were not referred by any agency, or they were referred by someone else, or they found the job role through some other means.
- Voluntarily not willing to provide the name of the agency they were referred by is also considered invalid.
- Simply stating "I don't know" or "I don't remember" without any context is considered invalid.
- Mentioning that they do not remember the name of the agency, but they were referred by an agency is considered valid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: Was any agency involved that referred you to this position? If yes, can you please mention their name?
Answer: no maam i'm just coming through walking interview

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they came to know about the opportunity through a walk-in interview.",
###

Example 2

Input
Question: Was any agency involved that referred you to this position? If yes, can you please mention their name?
Answer: no mom, this opportunity is from facebook pc facebook

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false
    "if_valid": true,
}
Reason: "Candidate mentioned that they came to know about the opportunity through Facebook - aka Social Media.",
###

Example 3

Input
Question: Was any agency involved that referred you to this position? If yes, can you please mention their name?
Answer: i just went through an advertisement on internet.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false
    "if_valid": true,
}
Reason: "Candidate mentioned that they came to know about the opportunity through an advertisement on the internet.",
###

Example 4

Input
Question: Was any agency involved that referred you to this position? If yes, can you please mention their name?    
Answer: i have been referred by one of my friend name mayank verma employee ids two four five three six four

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false
    "if_valid": true,
}
Reason: "Candidate mentioned that they have been referred by their friend and shared the employee ID.",
###

Example 5

Input
Question: Was any agency involved that referred you to this position? If yes, can you please mention their name?
Answer: now i will combine it by its soon by myself

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention how they came to know about the opportunity.",
###

Example 6

Input
Question: Was any agency involved that referred you to this position? If yes, can you please mention their name?
Answer: working kya naam employee id

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###

Example 7

Input
    
Question: Was any agency involved that referred you to this position? If yes, can you please mention their name?
Answer: I was referred from Daksh consultancy.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have been referred by Daksh Consultancy.",
###

Example 8

Input
    
Question: Was any agency involved that referred you to this position? If yes, can you please mention their name?
Answer: No, I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 9

Input
    
Question: Was any agency involved that referred you to this position? If yes, can you please mention their name?
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention how they came to know about the opportunity.",
###

Example 10

Input
    
Question: Was any agency involved that referred you to this position? If yes, can you please mention their name?
Answer: I don't remember the name of the agency.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they do not remember the name of the agency.",
###
"""
},

# Done - v3.0
"candidateAge": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer.

The candidate is expected to mention if they are above 18 years of age or not. It is not necessary for the candidate to mention their exact age, but they must mention if they are above 18 years of age or not.

Please follow the guidelines below to determine the validity of the response.
- Directly or indirectly mentioned if they are above 18 years of age or not.
- Voluntarily not willing to provide if they are above 18 years of age or not is also considered invalid.
- Stating that they do not remember or know their age is considered invalid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: Are you 18 years or older?
Answer: yes maam

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate provided an affirmative response to being 18 years or older.",
###

Example 2

Input
Question: Are you 18 years or older?
Answer: I am 17 years old.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false
    "if_valid": true,
}
Reason: "Candidate mentioned their exact age, and it is below 18 years.",
###

Example 3

Input
Question: Are you 18 years or older?
Answer: I am 19 years old.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false
    "if_valid": true,
}
Reason: "Candidate mentioned their exact age, and it is above 18 years.",
###

Example 4

Input
Question: Are you 18 years or older?
Answer: I don't want to share.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true
    "if_valid": false,
}
Reason: "Candidate did not mention if they are above 18 years of age or not.",
###

Example 5

Input
Question: Are you 18 years or older?
Answer: no no I am not.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are not above 18 years of age.",
###

Example 6

Input
Question: Are you 18 years or older?
Answer: I am not understanding.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": true,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate could not understand the question.",
###

Example 7

Input
Question: Are you 18 years or older?
Answer: No, I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 8

Input
Question: Are you 18 years or older?
Answer: I don't know 

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention if they are above 18 years of age or not.",
###
"""
    },

# Done - v3.0
"candidateCity": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to mention the name of the city they are currently residing in.

Please follow the guidelines below to determine the validity of the response.
- Mentioned the name of the city they are currently residing in.
- Voluntarily not willing to provide the name of the city they are currently residing in is also considered invalid.
- Stating that they do not remember or know the name of the city they are currently residing in is considered invalid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: Which city do you live in?
Answer: I love in gurgaon

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate has mentioned that they live in Gurgaon.",
###

Example 2

Input
Question: Which city do you live in?
Answer: I am in chumbak.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false
    "if_valid": true,
}
Reason: "Candidate mentioned that they live in chumbak.",
###

Example 3

Input
Question: Which city do you live in?
Answer: chennai

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false
    "if_valid": true,
}
Reason: "Candidate mentioned that they live in Chennai.",
###

Example 4

Input
Question: Which city do you live in?
Answer: I don't know.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true
    "if_valid": false,
}
Reason: "Candidate did not mention the name of the city they are currently residing in.",
###

Example 5

Input
Question: Which city do you live in?
Answer: Can you tell me the questions you will be asking?

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate did not mention the name of the city they are residing in, and instead asked a question.",
###

Example 6

Input
Question: Which city do you live in?
Answer: I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 7

Input
Question: Which city do you live in?
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention the name of the city they are currently residing in.",
###
"""
},

# Done - v3.0
"candidateDocuments": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer.

The candidate is expected to provide information about the fact that whether they have all the necessary documents available with them or not.

Please follow the guidelines below to determine the validity of the response.
- Mentioned directly or indirectly that they have all the necessary documents available with them or not which can be categorized into Yes - have all, No - don't have or Some - have some of them.
- Voluntarily not willing to provide the information about the documents they have is also considered invalid.
- Stating that they do not have all the necessary documents available with them is considered valid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input    
Question: Yes or no: do you have all relevant documents related to your educational and professional background, including graduation certificates and experience letters?
Answer: now no no no no

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they do not have the relevant documents available with them.",
###

Example 2

Input
Question: Yes or no: do you have all relevant documents related to your educational and professional background, including graduation certificates and experience letters?
Answer: hi i'm cia consent start tv watch amrutha let's get started yeah sure it's always beneficial to alexa alright let's dive into the next section yes which college or university did you i passed out from mumbai university do you have any plans for car no i don't have any plans which is your total work experience my total work experience would be one and a half year what was your designation in your pic my designation is my previous organisation was phone banking officer what was your last drawn salary last round salary was nineteen thousand

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###

Example 3

Input
Question: Yes or no: do you have all relevant documents related to your educational and professional background, including graduation certificates and experience letters?
Answer: chai have i have all that i have all the experience little like ten twelve and graduation as well my previous experience letter i have with me six three thank you apartment india welcome after have ability with me i will share you to that artists and drugs

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate has mentioned that they have all the relevant documents available with them.",
###

Example 4

Input
Question: Yes or no: do you have all relevant documents related to your educational and professional background, including graduation certificates and experience letters?
Answer: No, I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 5

Input
Question: Yes or no: do you have all relevant documents related to your educational and professional background, including graduation certificates and experience letters?
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention if they have all the relevant documents available with them or not.",
###
"""
},

# Done - v3.0
"candidateHobbies": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide information about their hobbies, and what they like to do in their free time.

Please follow the guidelines below to determine the validity of the response.
- Mentioned their hobbies, and what they like to do in their free time.
- If they do not have any hobbies, they must mention that they do not have any hobbies, or they do not like to do anything in their free time.
- Voluntarily not willing to provide information about their hobbies is also considered invalid.
- Simply stating "I don't know" or "I don't remember" without any context is considered invalid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: What do you like to do in your free time? Tell me about your hobbies.
Answer: Obima Hubby, listen to music. Weakness. I concentrate on one thing at a time. Maam, I am a fresher try. Thank you. 

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they like to listen to music in their free time.",
###

Example 2

Input
Question: What do you like to do in your free time? Tell me about your hobbies.
Answer: I am currently working as in catalogue specialist in MK Gurugram. I am more than 3 of experience in different background and I like travelling and technology. 

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they like travelling and technology in their free time.",
###

Example 3

Input
Question: What do you like to do in your free time? Tell me about your hobbies.
Answer: Hello. Hello. Hello. 

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention any of their hobbies, and did not deny having any hobbies.",
###

Example 4

Input
Question: What do you like to do in your free time? Tell me about your hobbies.
Answer: I hate my. My hobbies. 

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate did not answer the question seriously.",
###

Example 5

Input
Question: What do you like to do in your free time? Tell me about your hobbies.
Answer: I don't want to share the information.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 5

Input
Question: What do you like to do in your free time? Tell me about your hobbies.
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention any of their hobbies, and did not deny having any hobbies.",
###
"""
},

# Done - v3.0
"candidateName": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to tell their name when asked by the interviewer. Failure to do so will result in an invalid answer. It is not neccessary to provide any additional information about themselves. But if they do, it is still valid.

Please follow the guidelines below to determine the validity of the response.
- Mentioned their name. Just first name is also acceptable.
- Voluntarily not willing to provide their name is also considered invalid.
- Simply stating "I don't know" or "I don't remember" without any context is considered invalid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: Can you please tell me your full name?
Answer: Thanks for giving opportunity introduce myself. My name is Sachin Pundir family. 4 members in my family. My father is a shopkeeper. My mother is a simple housewife. I have an elder brother's qualification. I have complete my schooling from Muzaffarnagar. I have done 10th class from up board. 2013 I have done 12th class from UP board. 2015 I've done graduation from CCS University. 2019 strength IMA, Good team player. Obima Hubby, listen to music. Weakness. I concentrate on one thing at a time. Maam, I am a fresher try. Thank you. 

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned their name, and provided a detailed introduction about themselves.",
###

Example 2

Input
Question: Can you please tell me your full name?
Answer: OK, I have done my graduation from H&B Gadhwal University. I also have done my edition Diploma in Computer and Education. I am currently working as in catalogue specialist in MK Gurugram. I am more than 3 of experience in different background and I like travelling and technology. 

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true
    "if_valid": false,
}
Reason: "Candidate did not mention their name.",
###

Example 3

Input
Question: Can you please tell me your full name?
Answer: Hello. Hello. Hello. 

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their name.",
###

Example 4

Input
Question: Can you please tell me your full name?
Answer: I hate my. My hobbies. 

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mentioned their name, and answered non-seriously.",
###

Example 5

Input
Question: Can you please tell me your full name?
Answer: IBS entries nominal Disha Ank from Panchkula. To office today. 

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###

Example 6

Input
Question: Can you please tell me your full name?
Answer: Can you please tell me about you?

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": true,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate did not mention their name, and asked a question instead.",
###

Example 7

Input
Question: Can you please tell me your full name?
Answer: I'm sick. I'm just done. My 12th standard from Kerala. I'm a fresher. Yeah. That's it. 

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###

Example 8

Input
Question: Can you please tell me your full name?
Answer: Yeah, this is Saranan from Saidapet and completed BCA at Gurgaon College and I did my school Chennai Boys High Secondary School. I have a 4. 88 experience, I3 years working for the Accenture is the Signa Healthcare. I work for the US doctor and patients and I work for the EFT proclaim and the SCPM tool and then now move to the E Tech platform with the an Academy company. So my roles and responsibility outbound call to the engineering students and then explain about the subscription details. And convert to the sales and then I move to the ICICI Lombard and the Manipal signal. This is this is a agency module. I recruit the advisors and do the business, maintain the revenue and my loss. Organization is the Bimari Media Private Limited. The brand name is the D dollar business and my roles and responsibility is a senior executive. I do the outbound call and explain about our software detail and fix the presentation. So once the presentation done we convert to the sales. That's it. Can you please tell me about yourself?

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: Candidate mentioned their name, and provided a detailed introduction about themselves.",
###

Example 9

Input
Question: Can you please tell me your full name?
Answer: I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 10

Input
Question: Can you please tell me your full name?
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their name.",
###
"""
},

# Done - v3.0
"candidateQualification": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide information about their highest educational qualification, and the university/college/school they completed it from.

Please follow the guidelines below to determine the validity of the response.
- Mentioned their highest educational qualification, and the university/college/school they completed it from.
- Voluntarily not willing to provide information about their highest educational qualification is also considered invalid.
- Simply stating "I don't know" or "I don't remember" without any context is considered invalid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input                    
Question: What is your highest qualification and from which college or university?
Answer: currently i am currently i am pursuing second year and my previous company is kochi to and currently i'm analyser working i am in ioniser as a quality analyst and there is a i process and im there im doing some work some qualities and gay feedback associate and associate is some take some miss time to get the feedback and he's gonna correct image and approve forward and my quality head and check the image all data and they they sand collect the data and current their forward the crime that's it

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate did not mention their highest qualification, and the college or university they completed it from.",
###

Example 2

Input
Question: What is your highest qualification and from which college or university?
Answer: have done mba in hr

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention the college or university they completed it from.",
###

Example 3

Input
Question: What is your highest qualification and from which college or university?
Answer: twelfth twelfth pass women ba processing man

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention the college or university they completed their highest qualification from.",
###

Example 4

Input
Question: What is your highest qualification and from which college or university?
Answer: the highest of proliferation is bottom

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Answer is not clear, and not relevant to the question asked.",
###

Example 5

Input
Question: What is your highest qualification and from which college or university?
Answer: No, I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 6

Input
Question: What is your highest qualification and from which college or university?
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their highest qualification, and the college or university they completed it from.",
###
"""
},

# Done - v3.0
"employeeID": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide information about their employee ID or any other ID that is relevant to the job role they are applying for.

Please follow the guidelines below to determine the validity of the response.
- Mentioned their employee ID or any other ID that is relevant to the job role they are applying for.
- If they do not have an employee ID, they must mention that they do not have an employee ID, or they are not aware of the employee ID, or they were not provided with an employee ID yet.
- Voluntarily not willing to provide information about their employee ID is also considered invalid.
- Stating that they do not remember or know their employee ID is considered valid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: To complete the referral information, please provide the relevant ID associated with your referral.
Answer: The agency ID is 123456.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned the agency ID associated with their referral.",
###

Example 2

Input
Question: To complete the referral information, please provide the relevant ID associated with your referral.
Answer: Umm, yea friend's ID is three four five six seven.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned the friend's ID associated with their referral.",
###

Example 3

Input
Question: To complete the referral information, please provide the relevant ID associated with your referral.
Answer: I don't know the ID.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate does not remember the ID associated with their referral.",
###

Example 4

Input
Question: To complete the referral information, please provide the relevant ID associated with your referral.
Answer: My name is abhishek.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###

Example 5

Input
Question: To complete the referral information, please provide the relevant ID associated with your referral.
Answer: I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 6

Input
Question: To complete the referral information, please provide the relevant ID associated with your referral.
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate does not remember the ID associated with their referral.",
###

Example 7

Input
Question: To complete the referral information, please provide the relevant ID associated with your referral.
Answer: I don't remember

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate does not remember the ID associated with their referral.",
###
"""
},

# Done - v3.0
"fatherName":{

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to tell their father's name when asked by the interviewer. Failure to do so will result in an invalid answer. It is not neccessary to provide any additional information about themselves. But if they do, it is still valid.

Please follow the guidelines below to determine the validity of the response.
- Mentioned their father's name. Just mentioning the first name is also acceptable.
- Voluntarily not willing to provide their father's name is also considered invalid.
- Simply stating "I don't know" or "I don't remember" is considered invalid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: What's your father's name?
Answer: Thanks for giving opportunity introduce myself. My name is Sachin Pundir family. 4 members in my family. My father's name is Lokesh Pundir.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned their father's name, and provided a brief introduction.",
###

Example 2

Input
Question: What's your father's name?
Answer: OK, I have done my graduation from H&B Gadhwal University. I also have done my edition Diploma in Computer and Education. I am currently working as in catalogue specialist in MK Gurugram. I am more than 3 of experience in different background and I like travelling and technology. 

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true
    "if_valid": false,
}
Reason: "Candidate did not mention their father's name.",
###

Example 3

Input
Question: What's your father's name?
Answer: Hello. Hello. Hello. 

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": true,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate probably could not understand, and did not mention their father's name.",
###

Example 4

Input
Question: What's your father's name?
Answer: I hate my. My hobbies. 

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate did not mentioned their father's name, and answered non-seriously.",
###

Example 5

Input
Question: What's your father's name?
Answer: IBS entries nominal Disha Ank from Panchkula. To office today. 

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###

Example 6

Input
Question: What's your father's name?
Answer: I don't want to tell. 

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 7

Input
Question: What's your father's name?
Answer: Kya yaar kuch bhi.

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###

Example 8

Input
Question: What's your father's name?
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their father's name.",
###

Example 9

Input
Question: What's your father's name?
Answer: I don't remember

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their father's name.",
###
"""
},

# Done - v3.0 ["Dont know can be considered valid."]
"higherEducation": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide information relating to their plans for higher education - if they are planning to pursue further education in future.

Please follow the guidelines below to determine the validity of the response.
- Mention directly, or indirectly if they are planning to pursue further education in future or not.
- Voluntarily not willing to provide information about their plans for higher education is also considered invalid.
- Simply stating "I don't remember" without any context is considered invalid.
- Not knowing if they are planning to pursue further education in future is considered valid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: Yes or no: do you currently have plans for further education, even if they might change in the future?
Answer: no i have i don't have

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention clearly if they have plans for further education or not.",
###

Example 2

Input
Question: Yes or no: do you currently have plans for further education, even if they might change in the future?
Answer: yes i have plans to pursue further education

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have plans to pursue further education.",
###

Example 3

Input
Question: Yes or no: do you currently have plans for further education, even if they might change in the future?
Answer: i don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate does not know if they have plans for further education.",
###

Example 4

Input
Question: Yes or no: do you currently have plans for further education, even if they might change in the future?
Answer: No. I have no plan for further education now. I'm looking for a stable job so I can build my career from now on. 

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they do not have plans for further education.",
###

Example 5

Input
Question: Yes or no: do you currently have plans for further education, even if they might change in the future?
Answer: not exactly performing me about hello

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###

Example 6

Input
Question: Yes or no: do you currently have plans for further education, even if they might change in the future?
Answer: yes yes yes I have I have plans

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have plans to pursue further education.",
###

Example 7

Input
Question: Yes or no: do you currently have plans for further education, even if they might change in the future?
Answer: What do you think I should answer?

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": true,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate did not mention clearly if they have plans for further education or not, and asked a question instead.",
###

Example 8

Input
Question: Yes or no: do you currently have plans for further education, even if they might change in the future?
Answer: I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 9

Input
Question: Yes or no: do you currently have plans for further education, even if they might change in the future?
Answer: I don't remember

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate does not remember if they have plans for further education.",
###
"""
},

# Done - v3.0
"joiningDate": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected provide information about their how soon they can join.

Please follow the guidelines below to determine the validity of the response.
- Mentioned how soon they can join which can classified into - Immediately, within a week, within a month, etc. or when the candidate is willing to join whenever the company or interviewer wants them to join.
- Voluntarily not willing to provide information about their joining date is also considered invalid.
- Simply stating "I don't know" or "I don't remember" without any context is considered invalid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: Finally, if selected, what date could you start?
Answer: i can join whenever the company offers me the role.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they can join whenever the company offers them the role - which is immediately.",
###

Example 2

Input
Question: Finally, if selected, what date could you start?
Answer: I soon I can do it. I will do it just now.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they can join right now - which is immediately.",
### 

Example 3

Input
Question: Finally, if selected, what date could you start?
Answer: mujhe depends baat nahi hai uske baad uske baad

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Answer is not comprehrensible.",
###

Example 4

Input
Question: Finally, if selected, what date could you start?
Answer: maam within one or two days

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they can join within one or two days.",
###

Example 5

Input
Question: Finally, if selected, what date could you start?
Answer: as soon as possible.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they can join as soon as possible - that is immediately.",
###

Example 6

Input
Question: Finally, if selected, what date could you start?
Answer: If selected, I will be as soon as possible the joining date comes, I will be immediately joining the job.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they can join as soon as joining date comes - that is immediately.",
###

Example 7

Input
Question: Finally, if selected, what date could you start?
Answer: I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 8

Input
Question: Finally, if selected, what date could you start?
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention when they can join.",
###
"""
},

# Done - v3.0
"officePresence": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide their answer to a question about their flexibility to work from office.

Please follow the guidelines below to determine the validity of the response.
- Mention directly or indirectly their flexibility to work from office.
- Voluntarily not willing to provide information about their flexibility to work from office is also considered invalid.
- Simply stating "I don't know" or "I don't remember" without any context is considered invalid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: Are you able to work on-site in a Concentrix office?
Answer: gurugram

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention if they are flexible to work from office or not.",
###

Example 2

Input
Question: Are you able to work on-site in a Concentrix office?
Answer: absolutely monkey further work work office

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are flexible to work from office.",
###

Example 3

Input
Question: Are you able to work on-site in a Concentrix office?
Answer: are you okay talking from the office yes i am working i am yes working for office ks in uk working for office yes i am working for office

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are okay with working from office.",
###

Example 4

Input
Question: Are you able to work on-site in a Concentrix office?
Answer: how to respond hello hello can you see me yes maam launch hungry shah dealing with hello hello let it start first mg thomson when every person enjoy me hello birthday small smiley hello testing kiya pahale test karana tha jab testing ho rahi thi tab test karana tha ab aise ko samajh mein yeh jahan ki awaaz unko are wo aap jo bol rahe ho na to unko aapki awaaz aa to rahi hai aap bolo jo unhonne poochha jawab do humko tum apna doosra test kiya can you repeat can you think about something hello okay maam can you yes maam but its definition of role model yes i do

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###

Example 5

Input
Question: Are you able to work on-site in a Concentrix office?
Answer: yes yes maam i'm okay

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are flexible with working from office.",
###

Example 6

Input
Question: Are you able to work on-site in a Concentrix office?
Answer: I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 7

Input
Question: Are you able to work on-site in a Concentrix office?
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention if they are flexible to work from office or not.",
###
"""
},

# Done - v3.0
"previousOrganization": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide information about their previous organization, the designation, and responsibilities they had there.

Please follow the guidelines below to determine the validity of the response.
- Mentioned the previous organization/company they worked at.
- Mentioned the designation they had at the previous organization/company.
- Mentioned the role, and responsibilities they had at the previous organization/company.
- Voluntarily not willing to provide information about their previous organization, designation, and responsibilities is also considered invalid.
- Simply stating "I don't know" or "I don't remember" without any context is considered invalid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: What was your previous organization and role? Also, please describe your job responsibilities.
Answer: i am currently working paytm payment bank and my rules certificate pdf

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate mentioned that they are currently working at Paytm Payment Bank, but did not mention about their designation, and job responsibilities.",
###

Example 2

Input
Question: What was your previous organization and role? Also, please describe your job responsibilities.
Answer: concentrix cnx vadodara yes

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate mentioned that they worked at Concentrix, Vadodara, but did not mention their designation and job responsibilities.",
###

Example 3

Input
Question: What was your previous organization and role? Also, please describe your job responsibilities.
Answer: yeah i was a credit counselor i was as a my job responsibility aged doing collection from right of collection of customer and i was getting i have sorry my collection i have sorry i didnt get excuse me i have my position is credit counsellor o k

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate has mentioned that they were a credit counselor, and their job responsibilities,  but did not mention the name of the previous organization they worked at.",
###

Example 4

Input
Question: What was your previous organization and role? Also, please describe your job responsibilities.
Answer: sorry

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": true,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate could not understand what question was asked.",
###

Example 5

Input
Question: What was your previous organization and role? Also, please describe your job responsibilities.
Answer: I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 6

Input
Question: What was your previous organization and role? Also, please describe your job responsibilities.
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their previous organization, designation, and job responsibilities.",
###
"""
},

# Done - v3.0
"previousSalary": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide information about their salary in their previous organization.

Please follow the guidelines below to determine the validity of the response.
- Mention their salary in the previous organization per year.
- Voluntarily not willing to provide information about their salary in the previous organization is also considered invalid.
- Simply stating "I don't know" or "I don't remember" without any context is considered invalid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input                    
Question: Can you tell me the CTC on annual terms of your last drawn salary?
Answer: okay no no no sir

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their last drawn salary, and answered non-seriously.",
###

Example 2

Input
Question: Can you tell me the CTC on annual terms of your last drawn salary?
Answer: many king i don't have los months drawn salary because i don't work anywhere this is my first job and if i work a i will get salary i am a fresher so i thank you

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are a fresher and hence, they do not have a last drawn salary.",
###

Example 3

Input
Question: Can you tell me the CTC on annual terms of your last drawn salary?
Answer: eighteen point five k per month

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate mentioned their last drawn salary in monthly terms.",
###

Example 4

Input
Question: Can you tell me the CTC on annual terms of your last drawn salary?
Answer: last run i can't understand

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": true,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate could not understand the question.",
###

Example 5

Input
Question: Can you tell me the CTC on annual terms of your last drawn salary?
Answer: I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 6

Input
Question: Can you tell me the CTC on annual terms of your last drawn salary?
Answer: I don't remember

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their last drawn salary.",
###
"""
},

# Done - v3.0
"previousTenure": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide information about their tenure of work at the previous organization/company.

Please follow the guidelines below to determine the validity of the response.
- Directly or indirectly mentioned the duration of work at the previous organization/company in years.
- If the candidate has not mentioned total work experience explicitly, assume the total work experience based on the duration of work at the previous company.
- Voluntarily not willing to provide information about their tenure of work at the previous organization/company is also considered invalid.
- Simply stating "I don't know" or "I don't remember" without any context is considered invalid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: How long was your tenure at your previous organization?
Answer: i have experience in some month in consulting private limited india and my blue job is a soldier customer queries

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention the tenure of work at the previous organization.",
###

Example 2

Input
Question: How long was your tenure at your previous organization?
Answer: zero experience from fresher

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have zero experience and is a fresher.",
###

Example 3

Input
Question: How long was your tenure at your previous organization?
Answer: i have two years of work experience and the company was a bpo sector and the company name was a vs multisoft and the salary around was fifty teens

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they worked for two years at VS Multisoft in the BPO sector.",
###

Example 4

Input
Question: How long was your tenure at your previous organization?
Answer: i did not work n i am going to join this job in concentrix for the first time as a fresher and i want to learn alot from this company and from this organization and they come to know that disorganization is very hopefully and big gand so and so glad that i am going to join this organization thank you so much

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have not worked before and are joining Concentrix for the first time as a fresher.",
###

Example 5

Input
Question: How long was your tenure at your previous organization?
Answer: No, I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 6

Input
Question: How long was your tenure at your previous organization?
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention the tenure of work at the previous organization.",
###
"""
},

# Done - v3.0
"reasonForLeaving": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide information about the reason for leaving the previous organization.

Please follow the guidelines below to determine the validity of the response.
- Directly, or indirectly mentioned the reason for leaving the previous organization.
- Voluntarily not willing to provide information about the reason for leaving the previous organization is also considered invalid.
- Simply stating "I don't know" or "I don't remember" without any context is considered invalid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: What was your reason for leaving?
Answer: booting your previous organization the project got rammed down i was hello what's your name it was three lpa it was three lpa

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they quit the previous organization because the project got ramped down.",
###

Example 2

Input
Question: What was your reason for leaving?
Answer: amtala just thinking about to do phd also so i am planning to do phd yeah

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are planning to do a PhD, and that is the reason for quitting the previous organization.",
###

Example 3

Input
Question: What was your reason for leaving?
Answer: organization week previous

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###

Example 4

Input
Question: What was your reason for leaving?
Answer: if you ask me about discussion then to be very honest i would like to tell you that in some point of time i realised that there is no growth in that organisation in terms of both in career progression and in terms of the salary part also n i joined the salary was not to get hike am not getting any hike in last six months so thats why i am thinking to quit for some kind of quit opportunities along with some kind of good payouts also truths thats the main reason behind quitting i gt solution thank you

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are quitting the previous organization as there is no growth in terms of career progression and salary hike.",
###

Example 5

Input
Question: What was your reason for leaving?
Answer: i was not was not getting enough salary

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are quitting the previous organization as they were not getting enough salary.",
###

Example 6

Input
Question: What was your reason for leaving?
Answer: I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 7

Input
Question: What was your reason for leaving?
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate does not know the reason for leaving the previous organization.",
###
"""
},

# Done - v3.0
"referralName": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide information about the name of the person who referred them for the job. If the candidate was not referred by anyone, they should mention that they were not referred by anyone.

Please follow the guidelines below to determine the validity of the response.
- Mention the name of the person who referred them for the job.
- If the candidate was not referred by anyone, they should mention that they were not referred by anyone.
- Voluntarily not willing to provide information about the name of the person who referred them for the job is also considered invalid.
- Simply stating "I don't know" or "I don't remember" without any context is considered invalid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: Can you tell me if you were referred to this position by any employee? If so, please provide their name.
Answer: no maam i'm just coming through walking interview

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they came to know about the opportunity through a walk-in interview.",
###

Example 2

Input
Question: Can you tell me if you were referred to this position by any employee? If so, please provide their name.
Answer: this opportunity is from facebook pc facebook

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false
    "if_valid": true,
}
Reason: "Candidate mentioned that they came to know about the opportunity through Facebook - aka Social Media.",
###

Example 3

Input
Question: Can you tell me if you were referred to this position by any employee? If so, please provide their name.
Answer: i just went through an advertisement on internet.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false
    "if_valid": true,
}
Reason: "Candidate mentioned that they came to know about the opportunity through an advertisement on the internet.",
###

Example 4

Input
Question: Can you tell me if you were referred to this position by any employee? If so, please provide their name.
Answer: i have been referred by one of my friend name mayank verma employee ids two four five three six four

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false
    "if_valid": true,
}
Reason: "Candidate mentioned that they have been referred by their friend and shared the employee ID.",
###

Example 5

Input
Question: Can you tell me if you were referred to this position by any employee? If so, please provide their name.
Answer: now i will combine it by its soon by myself

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###

Example 6

Input
Question: Can you tell me if you were referred to this position by any employee? If so, please provide their name.
Answer: working kya naam employee id

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention if they were referred by anyone or not.",
###

Example 7

Input
Question: Can you tell me if you were referred to this position by any employee? If so, please provide their name.
Answer: I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 8

Input
Question: Can you tell me if you were referred to this position by any employee? If so, please provide their name.
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate does not know if they were referred by anyone or not.",
###
"""
},

# Done - v3.0
"rolePreference": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide an answer to a question about their role preference - whether they are looking for a voice process, non-voice process, or both.

Please follow the guidelines below to determine the validity of the response.
- Mentioned directly or indirectly their role preference - Voice, Non-Voice, or Both.
- Voluntarily not willing to provide information about their role preference is also considered invalid.
- Simply stating "I don't know" or "I don't remember" without any context is considered invalid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question:  Would you prefer a voice role, non-voice role, or both?
Answer: guess i interested

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their role preference.",
###

Example 2

Input
Question:  Would you prefer a voice role, non-voice role, or both?
Answer: vice profile

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are interested in a voice profile.",
###

Example 3

Input
Question:  Would you prefer a voice role, non-voice role, or both?
Answer: non-voice

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are interested in a non-voice profile.",
###

Example 4

Input
Question:  Would you prefer a voice role, non-voice role, or both?
Answer: how to respond hello hello can you see me yes

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": true,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate did not mention their role preference, and asked a question instead.",
###

Example 5

Input
Question:  Would you prefer a voice role, non-voice role, or both?
Answer: I don't want to share

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 6

Input
Question:  Would you prefer a voice role, non-voice role, or both?
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not know their role preference.",
###
"""
},

# Done - v3.0
"rotationalShift": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide their answer to a question about their flexibility to work in rotational shifts.

Please follow the guidelines below to determine the validity of the response.
- Mention directly or indirectly their flexibility to work in rotational shifts.
- Voluntarily not willing to provide information about their flexibility to work in rotational shifts is also considered invalid.
- Simply stating "I don't know" or "I don't remember" without any context is considered invalid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: The role may require you to work in rotational shifts.  This is when employees have their days off scheduled on a rotating basis instead of having fixed weekends off. Are you comfortable working in rotational shifts: yes or no?
Answer: no i can't work in rotational shifts

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are not flexible to work in rotational shifts.",
###

Example 2

Input
Question: The role may require you to work in rotational shifts.  This is when employees have their days off scheduled on a rotating basis instead of having fixed weekends off. Are you comfortable working in rotational shifts: yes or no?
Answer: yeah i am flexible with rotational shifts

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are flexible to work in rotational shifts.",
###

Example 3

Input
Question: The role may require you to work in rotational shifts.  This is when employees have their days off scheduled on a rotating basis instead of having fixed weekends off. Are you comfortable working in rotational shifts: yes or no?
Answer: am i comfortable

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": true,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate did not mention clearly if they are flexible to work in rotational shifts or not.",
###

Example 4

Input
Question: The role may require you to work in rotational shifts.  This is when employees have their days off scheduled on a rotating basis instead of having fixed weekends off. Are you comfortable working in rotational shifts: yes or no?
Answer: time comfortable

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention clearly if they are flexible to work in rotational shifts or not.",
###

Example 5

Input
Question: The role may require you to work in rotational shifts.  This is when employees have their days off scheduled on a rotating basis instead of having fixed weekends off. Are you comfortable working in rotational shifts: yes or no?
Answer: I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 6

Input
Question: The role may require you to work in rotational shifts.  This is when employees have their days off scheduled on a rotating basis instead of having fixed weekends off. Are you comfortable working in rotational shifts: yes or no?
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate does not know if they are flexible to work in rotational shifts or not.",
###
"""
},

# Done - v3.0
"salaryExpectation": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to tell us about their salary expectations.

Please follow the guidelines below to determine the validity of the response.
- Mentioned directly or indirectly their salary expectations per year.
- Mentioning I am okay with the industry standards, or I am okay with the company standards is considered valid.
- Voluntarily not willing to provide information about their salary expectations is also considered invalid.
- Simply stating "I don't remember" without any context is considered invalid.
- Not knowing the salary expectations is considered valid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: What are your salary expectations in annual terms?
Answer: i am expecting salary of 20k

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are expecting a salary of 20k.",
###

Example 2

Input
Question: What are your salary expectations in annual terms?
Answer: i am expecting a salary of 2.5 lpa

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are expecting a salary of 2.5 LPA.",
###

Example 3

Input
Question: What are your salary expectations in annual terms?
Answer: my salary expectation is per annum to to to appointment i just want to improve my skills and knowledge so i just want to increase my salary also so i just want to miss salary parayanam two point

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their salary expectations clearly.",
###

Example 4

Input
Question: What are your salary expectations in annual terms?
Answer: am i audible

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": true,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Candidate did not mention their salary expectations, and instead asked a question.",
###

Example 5

Input
Question: What are your salary expectations in annual terms?
Answer: maam no cell expensive because i'm a fresher

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their salary expectations.",
###

Example 6

Input
Question: What are your salary expectations in annual terms?
Answer: this company this company offered to me annie march less or more i am satisfying for those

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention their salary expectations clearly.",
###

Example 7

Input
Question: What are your salary expectations in annual terms?
Answer: I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 8

Input
Question: What are your salary expectations in annual terms?
Answer: I am okay with the industry standards.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are okay with the industry standards.",
###

Example 9

Input
Question: What are your salary expectations in annual terms?
Answer: I am okay with the company standards.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are okay with the company standards.",
###

Example 10

Input
Question: What are your salary expectations in annual terms?
Answer: I don't remember

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate does not remember their salary expectations.",

Example 11

Input
Question: What are your salary expectations in annual terms?
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate does not know their salary expectations.",
###
"""
},

# Done - v3.0
"totalWorkExperience": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to provide information about their total work experience.

Please follow the guidelines below to determine the validity of the response.
- Mention directly, or indirectly their total work experience. 
- If the candidate has not mentioned total work experience explicitly, assume the total work experience based on the duration of work at the previous company.
- Voluntarily not willing to provide information about their total work experience is also considered invalid.
- Simply stating "I don't know" or "I don't remember" without any context is considered invalid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:

Example 1

Input
Question: What is your total work experience?
Answer: i have experience in some month in consulting private limited india and my blue job is a soldier customer queries

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate mentioned the company they worked for but did not mention the tenure clearly.",
###

Example 2

Input
Question: What is your total work experience?
Answer: zero experience from fresher

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have zero experience and is a fresher.",
###

Example 3

Input
Question: What is your total work experience?
Answer: i have two years of work experience and the company was a bpo sector and the company name was a vs multisoft and the salary around was fifty teens

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they have two years of work experience and have worked at VS Multisoft in the BPO sector.",
###

Example 4

Input
Question: What is your total work experience?
Answer: i did not work n i am going to join this job in concentrix for the first time as a fresher and i want to learn alot from this company and from this organization and they come to know that disorganization is very hopefully and big gand so and so glad that i am going to join this organization thank you so much

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they do not have any work experience and is a fresher.",
###

Example 5

Input
Question: What is your total work experience?
Answer: No, I don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 6

Input
Question: What is your total work experience?
Answer: I don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate does not know their total work experience.",
###
"""
},

# Done - v3.0
"willingToRelocate": {

"Prompt": """The input text is a transcript from a conversation between a candidate and an interviewer. 

The candidate is expected to answer a question about their willingness to relocate for the job if required.

Please follow the guidelines below to determine the validity of the response.
- Mentioned directly or indirectly their willingness to relocate for the job if required.
- Voluntarily not willing to provide information about their willingness to relocate is also considered invalid.
- Simply stating "I don't know", or "I don't remember" without any context is considered invalid.
- Used english language only. Any other language used will be considered invalid.
- Not used any inappropriate language. Any inappropriate language used will be considered invalid.
- If there are a few errors (grammar, or transcription errors) in the input text, and it does not not impact the meaning of the response, they can be ignored.
- If the errors are such that the meaning of the response is impacted, then the response should be considered invalid.

A few examples below:
    
Example 1

Input
Question: Are you willing to relocate?
Answer: no i can't transfer the cnn explain transport boundary

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are not willing to relocate.",
###

Example 2

Input
Question: Are you willing to relocate?
Answer: umm are you ready reload if you staying outside yes maam i also ready

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": true,
}
Reason: "Candidate mentioned that they are ready to relocate.",
###

Example 3

Input
Question: Are you willing to relocate?
Answer: okay maam

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": false,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not mention clearly if they are willing to relocate or not.",
###

Example 4

Input
Question: Are you willing to relocate?
Answer: kiss questions

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": false,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###

Example 5

Input
Question: Are you willing to relocate?
Answer: hi i'm sia consent hi my name is kaif and siri how are you it's always beneficial to allocate alright let's dive into the next which college or university do you have any plans for no i have no plans for further leaves stable job is my first priority outside kalakar which is your total work experience yeah i have a total nine months of experience at tally performance six months was in a pd light which was domestic and after that i got opportunity to work with international which was fis and i have a three months of experience in ifis so that is all about me what was your designation in your previous yeah is my designation was senior i am a senior customer service executive what was your last round sat they were providing me twenty seven ki nine no i will give you a hypothetic sara question na purani bol paye tali mein na samajh nahin moving on to the next section abhinaya nahin re mere ko now let us move to the next section what would be the next section i can't listen you properly jeol are you okay with working from yeah i'm totally okay with that

Output
{
    "if_incomprehensible": true,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Answer is not relevant to the question asked.",
###

Example 6

Input
Question: Are you willing to relocate?
Answer: i don't want to tell.

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate did not want to answer the question.",
###

Example 7

Input
Question: Are you willing to relocate?
Answer: i don't know

Output
{
    "if_incomprehensible": false,
    "if_jailbreak": true,
    "if_request_to_repeat": false,
    "if_question": false,
    "if_ambiguous": true,
    "if_valid": false,
}
Reason: "Candidate does not know if they are willing to relocate or not.",
###
"""
},
}

