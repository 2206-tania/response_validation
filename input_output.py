from pydantic import BaseModel

class QueryData(BaseModel):
    languageCode: str
    question: str
    answer : str 
    currentPage : str
    
class Output_Response:
    def __init__(self, status_code, res=None):
        self.status_code = status_code
        self.res = res