from Repository.consultation_repository import ConsultationRepository
from View.consultation_view import ConsultationView
from Model.patient import Patient
from Model.query_type import QueryType
from Model.query_type import key_query_type

class ConsultationController:
    
    def __init__(self):
        self.__consultRepository = ConsultationRepository()
        self.__consultView = ConsultationView()
        
    def index (self):
        self.__consultView.menu()
        
    def store (self, query_number: int, patient_name: str, patient_age: int, query_type: key_query_type, base_price: float):
        patient = Patient(patient_name, patient_age)
        type_of_query = QueryType(query_type)
        self.__consultRepository.addNewQuery(query_number, patient, type_of_query, base_price)
        
        self.__consultView.menu()
    
    def getFinalCost (self, query_number: int):
        final_cost = self.__consultRepository.getFinalCost(query_number)
   
        self.__consultView.resultFinalCost()
        
    def getTotalRecaudedByQueryType (self, query_type: key_query_type):
        total_recauded = self.__consultRepository.getTotalRecaudedByQueryType(query_type)
        
        self.__consultView.resultTotalRecaudedByConsultType()
    
    def getGreatQueryCost (self):
        query = self.__consultRepository.getGreatQueryCost()
        
        self.__consultView.resultGreatFinalCost()
        
        
        