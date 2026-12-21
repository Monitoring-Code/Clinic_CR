from Controller.consultation_controller import ConsultationController
from component import Inputs

class ConsultationView:
    
    def __init__(self):
        self.__consultController = ConsultationController()
        
    def menu (self):
        option = int(input("""
Menu!!!

1 - Registrar una consulta
2 - Mostrar el costo final de una consulta
3 - Mostrar el total recaudado por tipo de consulta
4 - Mostrar la consulta con mayor costo final
5 - Cerrar
              """))
        
    def __create (self):
        query_number = int(input("Introduce el número de consulta: "))
        patient_name = input("Introduce el nombre del paciente: ")
        patient_age = int(input("Introduce la edad del paciente: "))
        query_type = Inputs.inputQueryType()
        base_price = float(input("Introduce el precio base de la consulta"))
    
        self.__consultController.store(query_number, patient_name, patient_age, query_type, base_price)
    
    def __showFinalCost (self):
        query_number = int(input("Introduce el número de consulta: "))
        
        self.__consultController.getFinalCost(query_number)
    
    def __showTotalRecaudedByConsultType (self):
        query_type = Inputs.inputQueryType()
        
        self.__consultController.getTotalRecaudedByQueryType(query_type)
        
    def __showGreatFinalCost (self):
        self.__consultController.getGreatQueryCost()
    
    def __choiceMenuOption (self, option):
        match (option):
            case 1: self.__create()
            case 2: self.__showFinalCost()
            case 3: self.__showTotalRecaudedByConsultType()
            case 4: self.__showGreatFinalCost()
            case 5: self.__end()
    
    def resultFinalCost (self, final_cost: float):
        print("El costo final es de", final_cost)
        self.menu()
        
    def resultTotalRecaudedByConsultType (self, query_type: str, total_recauded: float):
        print(f"El total recaudado por las consultas de tipo {query_type} es: {total_recauded}")
        self.menu()
        
    def resultGreatFinalCost (self, query_number: int, patient_name: str, patient_age: int, query_type: str, base_price: float, final_price: float):
        print(f"""
La consulta con mayor costo final es:

Número de consulta: {query_number}
Nombre del paciente: {patient_name}
Edad del paciente: {patient_age}
Tipo de consulta: {query_type}
Precio base: {base_price}
Precio final: {final_price}
""")
        self.menu()
        
    def __end (self):
        print("Gracias por usar nuestro sistema")
        return
    
    