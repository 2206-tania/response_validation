from input_output import QueryData
from main import handle_query
from input_output import Output_Response
import json

print('Loading function')



def lambda_handler(event, context):
    # Extracting the values from the event (input JSON)
    question = event.get('question')
    answer = event.get('answer')
    currentPage = event.get('currentPage')
    languageCode = event.get('languageCode')

    data = QueryData(languageCode=languageCode,question=question, answer=answer, currentPage=currentPage)
    
    # Here you can add your processing logic
    # For example, just returning the received data
    response = handle_query(data)
    return {
        'statusCode': 200,
        'body': response.to_dict()
    }
