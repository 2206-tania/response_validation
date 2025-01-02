from input_output import QueryData
from main import handle_query


data = QueryData(languageCode="en-IN",question="Can you please tell me your full name?", answer="No, I don't want to tell", currentPage="candidateName")
    
    # Here you can add your processing logic
    # For example, just returning the received data
response = handle_query(data)
print(response.status_code)
print(response.res)
