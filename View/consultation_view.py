from View.component import Inputs

class ConsultationView:
        
    def menuView (self):
        return int(input("""
Menu!!!

1 - Registrar una consulta
2 - Mostrar el costo final de una consulta
3 - Mostrar el total recaudado por tipo de consulta
4 - Mostrar la consulta con mayor costo final
5 - Cerrar
"""))
        
    def createView (self):
        query_number = int(input("Introduce el número de consulta: "))
        patient_name = input("Introduce el nombre del paciente: ")
        patient_age = int(input("Introduce la edad del paciente: "))
        query_type = Inputs.inputQueryType()
        base_price = float(input("Introduce el precio base de la consulta: "))
    
        return {
            "query_number": query_number,
            "patient_name": patient_name,
            "patient_age": patient_age,
            "query_type": query_type,
            "base_price": base_price
        }
    
    def getQueryNumberView (self):
        query_number = int(input("Introduce el número de consulta: "))
        
        return query_number
    
    def getQueryTypeView (self):
        return Inputs.inputQueryType()
    
    def resultFinalCostView (self, final_cost: float):
        print("El costo final es de", final_cost)
        
    def resultTotalRecaudedByConsultTypeView (self, query_type: str, total_recauded: float):
        print(f"El total recaudado por las consultas de tipo {query_type} es: {total_recauded}")
        
    def resultGreatFinalCostView (self, query_number: int, patient_name: str, patient_age: int, query_type: str, base_price: float, final_price: float):
        print(f"""
La consulta con mayor costo final es:

Número de consulta: {query_number}
Nombre del paciente: {patient_name}
Edad del paciente: {patient_age}
Tipo de consulta: {query_type}
Precio base: {base_price}
Precio final: {final_price}
""")
        
    def err404 (self):
        print("No existe esa consulta")
    
    def is204 (self):
        print("No hay consultas aún")
        
    def endView (self):
        print("Gracias por usar nuestro sistema")
    
    