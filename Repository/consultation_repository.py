from Model.patient import Patient
from Model.query_type import QueryType
from Model.query_type import key_query_type
from Model.consultation import Consultation
from Services.calc_service import CalcService

class ConsultationRepository:
    
    def __init__(self):
        self.__calcService = CalcService()
        self.__query_list = []
    
    def addNewQuery (self, query_number: int, patient: Patient, query_type: QueryType, base_price: float) -> None:
        total_price = self.__calcService.calcTotalPrice(base_price, query_type.getFactor())
        final_price = self.__calcService.applyDiscount(total_price, patient.getAge())
        
        new_query = Consultation(query_number, patient, query_type, base_price, final_price)
        self.__query_list.append(new_query)
        return
    
    def getGreatQueryCost (self) -> Consultation|None:
        if not self.__query_list:
            return None
        
        great_query = self.__query_list[0]
        
        for query in self.__query_list:
            if great_query.getFinalPrice() < query.getFinalPrice():
                great_query = query
        
        return great_query    
    
    def getTotalRecaudedByQueryType (self, query_type: key_query_type) -> float:
        filters_query = self.__filterByQueryType(query_type)
        total_recauded  = 0
        
        for query in filters_query:
            total_recauded += query.getFinalPrice()
            
        return total_recauded
        
    def __filterByQueryType (self, query_type: key_query_type) -> list:
        filters_query = []
        
        for query in self.__query_list:
            if query.getQueryType().getType() == query_type:
                filters_query.append(query)
        
        return filters_query
    
    def getFinalCost (self, query_number) -> float|None:
        query = self.__find(query_number)
        
        if not query:
            return  None
        
        return query.getFinalPrice()        
    
    def __find (self, query_number: int) -> Consultation|None:
        for query in self.__query_list:
            if query.getQueryNumber() == query_number: return query
            
        return None
    