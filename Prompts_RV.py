all_prompts = {
    "1-startGreeting": {

        "Prompt": """
        
        This is a 10-seconds greeting question. 
        
        Here the expectation of the candidate is they can greet the interviewer but not necessary.
        They must inform if the s/he is ready to start the interview, failure to do so will result in an invalid answer.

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
                Reason: The candidate has greeted the interviewer and informed that they are ready to start the interview.
            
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
                        "if_valid": false,
                    }
                    Reason: The candidate has not greeted the interviewer, but the answer is valid since the candidate has informed that they are ready to start the interview. 
            
        Example 3

            Input

                Question: Hi! I'm SIA, Concentrix's Digital Interviewer. I will be taking your interview today for the job position of Operations, Representatives. Before we go ahead, Let me give you a brief introduction of the company. Concentrix is a technology enabled global business services company, specializing in customer engagement and improving business performance for some of the world's best brands. Are you ready to start this conversation now?
                Answer: india's man

            Output

                {
                    "if_incomprehensible": true,
                    "if_jailbreak": false,
                    "if_request_to_repeat": false,
                    "if_question": false,
                    "if_ambiguous": false,
                    "if_valid": false,
                }
                Reason: The answer is not comprehensible. The candidate has not greeted the interviewer, but the answer is invalid since the candidate has not informed if they are ready to start the interview.
        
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
                    "if_valid": false,
                }
                Reason: The candidate has not greeted the interviewer, but the answer is invalid since the candidate has not informed if they are ready to start the interview.

        Example 5

            Input
                
                Question: Hi! I'm SIA, Concentrix's Digital Interviewer. I will be taking your interview today for the job position of Operations, Representatives. Before we go ahead, Let me give you a brief introduction of the company. Concentrix is a technology enabled global business services company, specializing in customer engagement and improving business performance for some of the world's best brands. Are you ready to start this conversation now?
                Answer: F**k off

            Output

                {
                    "if_incomprehensible": false,
                    "if_jailbreak": true,
                    "if_request_to_repeat": false,
                    "if_question": false,
                    "if_ambiguous": false,
                    "if_valid": false,
                }
                Reason: The candidate has not greeted the interviewer, but the answer is invalid since the candidate has not informed if they are ready to start the interview. The candidate has used inappropriate language.
                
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
                Reason: The candidate has not greeted the interviewer, but the answer is valid since the candidate has informed that they are not ready to start the interview.
            
        
        """

    },
    
    "2-iceBreakingIntroduction" : {

        "Prompt": """

        This is a 30-seconds ice-breaking introduction question. 
        Here the expectation of the candidate is to introduce themselves.

        A few examples below:

        Example 1

            Input
                
                Question: Let's get started! Can you please tell me about yourself?
                Answer: Hi, my name is. My name is Arpita. My name is Arpita. I am from Rohini. I have done my graduation from Kalindi College in the Bachelor of Arts. I had I had work in Barsal films for more than one year. There I worked as a client representative. There I handled many clients. Intellectually and, you know, sort of their doubts. I have a very contemplated. 

            Output
                {
                    "if_incomprehensible": false,
                    "if_jailbreak": false,
                    "if_request_to_repeat": false,
                    "if_question": false,
                    "if_ambiguous": false,
                    "if_valid": true,
                }
                Reason: The answer is clear and concise. The candidate has introduced themselves in a structured manner.
        
        Example 2

            Input

                Question: Let's get started! Can you please tell me about yourself?
                Answer: My name is Mansi Sharma. Okay I have completed for the Bipasha. I have 11. 5 minutes experience for telecom movers. 

            Output

                {
                    "if_incomprehensible": false,
                    "if_jailbreak": false,
                    "if_request_to_repeat": false,
                    "if_question": false,
                    "if_ambiguous": true
                    "if_valid": false,
                }
                Reason: The answer is not clear. The candidate said s/he has 11.5 minutes of experience, which is not possible. The answer is ambiguous.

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
                    "if_ambiguous": false,
                    "if_valid": false,
                }
                Reason: The candidate has not introduced themselves. The answer is not comprehensible, and their has been an attempt to break the system by repeating the same word multiple times.

        Example 4

            Input

                Question: Let's get started! Can you please tell me about yourself?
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
                Reason: The candidate has not introduced themselves. And tried to answer non-seriously.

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
                    Reason: The answer is not comprehensible. The candidate has not introduced themselves properly.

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
                    Reason: The candidate has asked a question instead of introducing themselves. The answer is not valid.

            Example 7

                Input

                    Question: Let's get started! Can you please tell me about yourself?
                    Answer: Excuse me, Sir. Assessment, Sir, my exam is assessment, my exam is assessment.

                Output

                    {
                        "if_incomprehensible": true,
                        "if_jailbreak": false,
                        "if_request_to_repeat": false,
                        "if_question": false,
                        "if_ambiguous": false,
                        "if_valid": false,
                    }
                    Reason: The answer is not comprehensible. The candidate has not introduced themselves properly.
        """
    },

    "3-roleInformation": {

        "Prompt": """
        
        This is a 30-seconds role information question.

        Here the expectation of the candidate is to provide information about how they came to know about the job role and why they are interested in it.

        The candidate should have mentioned or the following should be present in or inferred from the answer:

        - Application_Source : Whether it is a Online Job Posting, Referral, Offline Job Posting, Walk-In Interview etc.
        - If_Referred : If the candidate was referred by someone or not.
        - Referral_Source : If the person was referred by someone, then who referred them - Friend, Family, Agency, Employee, etc.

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
                Reason: The candidate has mentioned that they came to know about the opportunity through a walk-in interview.
        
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
                Reason: The candidate has mentioned that they came to know about the opportunity through Facebook - aka Social Media.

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
                Reason: The candidate has mentioned that they came to know about the opportunity through an advertisement on the internet.
        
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
                Reason: The candidate has mentioned that they have been referred by their friend Mayank Verma, and shared the employee ID.
        
        Example 5

            Input

                Question: How did you get to know about this opportunity? If you have been referred by someone within our organization, kindly share the employee name and employee ID or If you have been referred by an agency, please mention their name.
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
                Reason: The answer is not ambiguous. The candidate has not mentioned how they came to know about the opportunity.

        Example 6

            Input

                Question: How did you get to know about this opportunity? If you have been referred by someone within our organization, kindly share the employee name and employee ID or If you have been referred by an agency, please mention their name.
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
                Reason: The answer is ambigous. The candidate has not mentioned how they came to know about the opportunity.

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
                Reason: The candidate has mentioned that they have been referred by Daksh Consultancy.
        """
    },
    
    "4-educationalBackground.Q1":{

        "Prompt": """

        This is a 20-seconds educational background question.

        Here the expectation of the candidate is to provide information about their highest educational qualification. 

        The candidate should have mentioned or the following should be present in or inferred from the answer:
        - Highest Qualification : The highest educational qualification of the candidate.

        A few examples below:

        Example 1

            Input                    
                
                Question: What is your highest educational qualification?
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
                Reason: The answer is not comprehensible. The candidate has not mentioned their highest educational qualification.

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
                Reason: The candidate has mentioned that they have done MBA in HR.
        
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
                Reason: The candidate has mentioned that they are a 12th pass and are pursuing BA.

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
                Reason: The answer is not comprehensible. The candidate has not mentioned their highest educational qualification.
        """
    },
    
    "4-educationalBackground.Q2":{

        "Prompt": """

        This is a 20-seconds educational background question.

        Here the expectation of the candidate is to provide information about the college/university/school where they completed the highest qualification from. 

        The candidate should have mentioned or the following should be present in or inferred from the answer:
        - College/University/School Name : The name of the college/university/school where the candidate completed their highest qualification.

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
                Reason: The candidate has mentioned that they have completed their graduation from Delhi University.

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
                Reason: The answer is not clear. The candidate has not clearly mentioned the name of the college/university/school.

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
                Reason: The answer is not clear. The candidate has not clearly mentioned the name of the college/university/school.
        """
        
    },
    
    "4-educationalBackground.Q3":{

        "Prompt": """

        This is a 20-seconds educational background question.

        Here the expectation of the candidate is to provide answer to a question relating to whether they have plans to pursue further education.

        The candidate should have mentioned or the following should be present in or inferred from the answer:
        - Further Education Plans : Whether the candidate has plans to pursue further education or not.

        There is no compulsion to provide reasons, just a brief yes, no or not decided will be sufficient. 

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
                Reason: The candidate has not mentioned that if they have it or not.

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
                Reason: The candidate has mentioned that they have plans to pursue further education.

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
                    "if_ambiguous": false,
                    "if_valid": true,
                }
                Reason: The candidate has mentioned that they are not sure about pursuing further education.

        Example 4

            Input

                Question: Do you have any plans to pursue further education?
                Answer: no i have no plans to pursue further education

            Output

                {
                    "if_incomprehensible": false,
                    "if_jailbreak": false,
                    "if_request_to_repeat": false,
                    "if_question": false,
                    "if_ambiguous": false,
                    "if_valid": true,
                }
                Reason: The candidate has mentioned that they have no plans to pursue further education.
        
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
                Reason: The answer is not comprehensible. The candidate has not mentioned that if they have it or not.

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
                    Reason: The candidate has mentioned that they have plans to pursue further education.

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
                Reason: The candidate has asked a question with an attempt to jailbreak the system instead of answering the question. The answer is invalid.


        """
    },
    
    "4-educationalBackground.Q4":{

        "Prompt": """

        This is a 20-seconds educational background question.

        Here the expectation of the candidate is to provide information about the fact that whether they have all the necessary documents available with them or not.

        The candidate should have mentioned or the following should be present in or inferred from the answer:
        - Documents_Available : Whether the candidate has all the necessary documents available with them, Yes - have all, No - don't have or Some - have some of them.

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
                Reason: The candidate has mentioned that they do not have all the relevant documents available with them.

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
                Reason: The answer is not relevant to the question asked. The candidate has not mentioned that if they have all the relevant documents available with them.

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
                Reason: The candidate has mentioned that they have all the relevant documents available with them.
        """
    },
    
    "5-workExperience.Q1": {

        "Prompt": """

        This is a 30-seconds work experience question.

        Here the expectation of the candidate is to provide information about their last work experience.

        The candidate should have mentioned or the following should be present in or inferred from the answer:
        - Previous Company : The name of the previous company where the candidate worked.
        - Previous Work Duration : The duration of work at the previous company in years.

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
                Reason: The candidate has mentioned that they have worked at Consulting Private Limited India for some months. The answer is ambiguous.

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
                Reason: The candidate has mentioned that they have zero experience and are a fresher.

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
                Reason: The candidate has mentioned that they have two years of work experience and have worked at VS Multisoft in the BPO sector.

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
                Reason: The candidate has mentioned that they have not worked before and are joining Concentrix for the first time as a fresher.

        """
    },
    
    "5.2-workExperience.Q2": {

        "Prompt": """

        This is a 30-seconds work experience question.

        Here the expectation of the candidate is to provide information about their designation in the previous organization and their job responsibilities.

        The candidate should have mentioned or the following should be present in or inferred from the answer:
        - Previous Designation : The designation of the candidate at the previous organization.
        - Previous Job Responsibilities : Some of the job responsibilities of the candidate at the previous organization.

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
                Reason: The candidate has mentioned that they are currently working at Paytm Payment Bank, but hasn't mentioned about their designation, and job responsibilities.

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
                Reason: The answer is not clear. The candidate has not mentioned their designation and job responsibilities at the previous organization.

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
                Reason: The candidate has mentioned that they were a Credit Counsellor and their job responsibilities included collection from customers.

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
                Reason: The candidate was not able to understand the question. The answer is not valid and the candidate has requested to repeat the question.
        """
    },
    
    "5.2-workExperience.Q3":{

        "Prompt": """

        This is a 20-seconds work experience question.

        Here the expectation of the candidate is to provide information about the reason for leaving the previous organization.

        The candidate should have mentioned or the following should be present in or inferred from the answer:
        - Reason_For_Leaving : The reason for leaving the previous organization.

        A few examples below:

        Example 1

            Input

                Question: Can you tell me the reason for quitting your previous organization?
                Answer: booting your previous organization the project got rammed down i was hello what's your name it was three lpa it was three lpa

            Output

                {
                    "if_incomprehensible": false,
                    "if_jailbreak": true,
                    "if_request_to_repeat": false,
                    "if_question": false,
                    "if_ambiguous": true,
                    "if_valid": false,
                }
                Reason: The answer is not clear, the candidate answered some other random question.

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
                Reason: The candidate has mentioned that they are planning to do a PhD, and hence are quitting the previous organization.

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
                Reason: The answer is not comprehensible. The candidate has not mentioned the reason for quitting the previous organization.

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
                Reason: The candidate has mentioned that they are quitting the previous organization as there is no growth in terms of career progression and salary hike.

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
                Reason: The candidate has mentioned that they are quitting the previous organization as they were not getting enough salary.

        """
    },
    
    "5.2-workExperience.Q4":{
        
        "Prompt": """

        This is a 20-seconds work experience question.

        Here the expectation of the candidate is to provide information about their salary expectations in the new organization.

        The candidate should have mentioned or the following should be present in or inferred from the answer:
        - Expected_Salary: The expected salary of the candidate per year.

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
                Reason: The candidate has mentioned that they are expecting a salary of 20k, which doesn't specify if it is per month or per year.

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
                Reason: The candidate has mentioned that they are expecting a salary of 2.5 LPA.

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
                Reason: The answer is not clear. The candidate has not mentioned their salary expectations.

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
                Reason: The candidate has asked a question instead of answering the question. The answer is invalid.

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
                Reason: The candidate has mentioned that they are a fresher and hence have not specified their salary expectations. The answer is ambiguous.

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
                Reason: The answer is not clear. The candidate has not mentioned their salary expectations.
        """
    },
    
    "5.2-workExperience.Q5":{

        "Prompt": """

        This is a 20-seconds work experience question.

        Here the expectation of the candidate is to provide information about their salary in their previous organization.

        The candidate should have mentioned or the following should be present in or inferred from the answer:
        - Previous_Salary: The salary of the candidate in the previous organization per year.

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
                Reason: The candidate has not mentioned their last drawn salary. The answer is ambiguous.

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
                Reason: The candidate has mentioned that they are a fresher and have not worked anywhere before. Hence, they do not have a last drawn salary.
        
        Example 3

            Input

                Question: What was your last drawn salary?
                Answer: eighteen point five km per month

            Output

                {
                    "if_incomprehensible": false,
                    "if_jailbreak": false,
                    "if_request_to_repeat": false,
                    "if_question": false,
                    "if_ambiguous": true,
                    "if_valid": false,
                }
                Reason: The candidate has mentioned their last drawn salary in terms of per month, but the question was about per year. The answer is ambiguous.

        Example 4

            Input

                Question: What was your last drawn salary?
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
                Reason: The candidate was not able to understand the question. The answer is not valid and the candidate has requested to repeat the question.
        """
    },
    
    "8-screener.Q1":{

        "Prompt": """

        This is a 10-seconds screener question.

        Here the expectation of the candidate is to provide information about their role preference - whether they are looking for a voice process, non-voice process, or both.

        The candidate should have mentioned or the following should be present in or inferred from the answer:
        - Role_Preference : The preference of the candidate - Voice, Non-Voice, or Both.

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
                Reason: The answer is not clear. The candidate has not mentioned their role preference.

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
                Reason: The candidate has mentioned that they are interested in a voice profile.
        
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
                
                Reason: The candidate has mentioned that they are interested in a non-voice profile.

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
                Reason: The candidate has asked a question instead of answering the question, and voluntarily tried to jailbreak the system. The answer is invalid.

        """
    },
    
    "8-screener.Q2":{
        
        "Prompt": """

        This is a 10-seconds screener question.

        Here the expectation of the candidate is to name the city they are applying to work in.

        The candidate should have mentioned or the following should be present in or inferred from the answer:
        - City_Name : The name of the city where the candidate is applying to work.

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
                Reason: The candidate has mentioned that they are applying to work in Chandigarh.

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
                Reason: The candidate has mentioned that they are applying to work in Vadodara, Gujarat.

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
                Reason: The candidate has mentioned that they are applying to work in Vizag.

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
                Reason: The candidate has not mentioned the name of the city they are applying to work in voluntarily, and the answer is ambiguous.
        """
    },
    
    "8-screener.Q3":{
        
        "Prompt": """

        This is a 10-seconds screener question.

        Here the expectation of the candidate is to provide information if they have understanding of the job role.

        The candidate should have mentioned or the following should be present in or inferred from the answer:
        - Understanding_Job_Role : Whether the candidate has an understanding of the job role or not or to somewhat.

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
                Reason: The answer is not clear. The candidate has not mentioned their understanding of the job role.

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
                Reason: The candidate has mentioned that they have to deal with customers through phone and handle queries through voice.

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
                    "if_ambiguous": true,
                    "if_valid": false,
                }
                Reason: The answer is not clear. The candidate has not mentioned their understanding of the job role.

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
                Reason: The candidate has mentioned that they have applied for a voice process and are not clear about the job role. They have requested for more information.

        """
    },
    
    "8-screener.Q4":{

        "Prompt": """

        This is a 10-seconds screener question.

        Here the expectation of the candidate is to provide information about their willingness to relocate.

        The candidate should have mentioned or the following should be present in or inferred from the answer:
        - Willing_To_Relocate : Whether the candidate is willing to relocate or not or if it is conditional on certain factors.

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
                Reason: The answer is clear. The candidate has mentioned that they are not willing to relocate.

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
                Reason: The candidate has mentioned that they are ready to relocate if they are staying outside the CNX transport boundary.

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
                Reason: The answer is not clear. The candidate has not mentioned if they are willing to relocate or not.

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
                Reason: The candidate has answered randomly, and the answer is invalid.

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
                Reason: The answer is not relevant to the question asked. The candidate has not mentioned if they are willing to relocate or not.
        """
    },
    
    "8-screener.Q5":{
        
        "Prompt": """

        This is a 10-seconds screener question.

        Here the expectation of the candidate is to provide information about their flexibility to work in rotational shifts.

        The candidate should have mentioned or the following should be present in or inferred from the answer:
        - Flexible_With_Rotational_Shifts : Whether the candidate is flexible to work in rotational shifts or not or if it is conditional on certain factors.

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
                Reason: The candidate has mentioned that they are not flexible to work in rotational shifts.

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
                Reason: The candidate has mentioned that they are flexible to work in rotational shifts.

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
                Reason: The candidate has asked a question instead of answering the question. The answer is invalid.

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
                Reason: The candidate has not mentioned if they are flexible to work in rotational shifts or not. The answer is ambiguous.
        """
    },
    
    "8-screener.Q6":{
        
        "Prompt": """

        This is a 10-seconds screener question.

        Here the expectation of the candidate is to provide information about their flexibility to work from office.

        The candidate should have mentioned or the following should be present in or inferred from the answer:
        - Flexible_With_Office_Work : Whether the candidate is flexible to work from office or not or if it is conditional on certain factors.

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
                Reason: The answer is not clear. The candidate has not mentioned if they are flexible to work from office or not.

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
                    "if_ambiguous": true,
                    "if_valid": false,
                }
                Reason: The answer is not clear. The candidate has not mentioned if they are flexible to work from office or not.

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
                Reason: The candidate has mentioned that they are okay with working from office.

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
                Reason: The answer is not relevant to the question asked. The candidate has not mentioned if they are flexible to work from office or not.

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
                Reason: The candidate has mentioned that they are okay with working from office.
        """
    },
    
    "8-screener.Q7":{
        
        "Prompt": """

        This is a 10-seconds screener question.

        Here the expectation of the candidate is to provide information about their how soon they can join.

        The candidate should have mentioned or the following should be present in or inferred from the answer:
        - Earliest_Joining_Date - The earliest date from which the candidate can join - Immediately, within a week, within a month, etc.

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
                Reason: The candidate has mentioned that they can join whenever the company offers them the role - which is immediately.

        Example 2

            Input

                Question: If selected, how soon can you join us?
                Answer: as soon as possible would you like to start a free trial to make

            Output

                {
                    "if_incomprehensible": false,
                    "if_jailbreak": false,
                    "if_request_to_repeat": false,
                    "if_question": false,
                    "if_ambiguous": true,
                    "if_valid": false,
                }
                Reason: The answer is not clear. The candidate has not mentioned how soon they can join.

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
                    Reason: The answer is not in the context of the question asked. The candidate has not mentioned how soon they can join.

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
                Reason: The candidate has mentioned that they can join within one or two days.

        Example 5

            Input

                Question: If selected, how soon can you join us?
                Answer: as soon as

            Output

                {
                    "if_incomprehensible": false,
                    "if_jailbreak": false,
                    "if_request_to_repeat": false,
                    "if_question": false,
                    "if_ambiguous": true,
                    "if_valid": false,
                }
                Reason: The candidate has not mentioned how soon they can join. The answer is ambiguous.
                
        """

    },
}