from Model.patient import Patient
from Model.query_type import QueryType

class Consultation:
    
    def __init__(self, query_number: int, patient: Patient, query_type: QueryType, base_price: float, final_price: float):
        self.__query_number = query_number
        self.__patient = patient
        self.__query_type = query_type
        self.__base_price = base_price
        self.__final_price = final_price
        
    def getQueryNumber (self) -> int:
        return self.__query_number
    
    def getPatient (self) -> Patient:
        return self.__patient
    
    def getQueryType (self) -> QueryType:
        return self.__query_type
    
    def getBasePrice (self) -> float:
        return self.__base_price
    
    def getFinalPrice (self) -> float:
        return self.__final_price