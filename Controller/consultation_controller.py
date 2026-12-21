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
        option = self.__consultView.menuView()
        
        self.__choiceMenuOption(option)
    
    def __choiceMenuOption (self, option):
        match (option):
            case 1: self.create()
            case 2: self.getFinalCost()
            case 3: self.getTotalRecaudedByQueryType()
            case 4: self.getGreatQueryCost()
            case 5: self.end()
    
    def create (self):
        request = self.__consultView.createView()
        
        self.store(request["query_number"], request["patient_name"], request["patient_age"], request["query_type"], request["base_price"])
        
    def store (self, query_number: int, patient_name: str, patient_age: int, query_type: key_query_type, base_price: float):
        
        patient = Patient(patient_name, patient_age)
        type_of_query = QueryType(query_type)
        self.__consultRepository.addNewQuery(query_number, patient, type_of_query, base_price)
        
        self.__consultView.menuView()
        self.index()
    
    def getFinalCost (self):
        query_number = self.__consultView.getQueryNumberView()
        final_cost = self.__consultRepository.getFinalCost(query_number)
        
        if not final_cost:
            self.__consultView.err404()
        else:
            self.__consultView.resultFinalCostView(final_cost)

        self.index()
        
    def getTotalRecaudedByQueryType (self):
        query_type = self.__consultView.getQueryTypeView()
        total_recauded = self.__consultRepository.getTotalRecaudedByQueryType(query_type)
        
        self.__consultView.resultTotalRecaudedByConsultTypeView(query_type, total_recauded)
        self.index()
    
    def getGreatQueryCost (self):
        query = self.__consultRepository.getGreatQueryCost()
        
        if not query:
            self.__consultView.is204()
        
        else:
            self.__consultView.resultGreatFinalCostView(
                query_number = query.getQueryNumber(),
                patient_name = query.getPatient().getName(),
                patient_age = query.getPatient().getAge(),
                query_type = query.getQueryType().getType(),
                base_price = query.getBasePrice(),
                final_price = query.getFinalPrice()
            )
            
        self.index()
    
    def end (self):
        self.__consultView.endView()
        return
        
        
        