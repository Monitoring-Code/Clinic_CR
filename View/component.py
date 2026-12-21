class Inputs:
    
    def inputQueryType (self) -> str:
        option = int(input("""
Qué tipo de consulta es:

1 - General
2 - Especializada
3 - Emergencia
"""))
        
        match (option):
            case 1: return "general"
            case 2: return "especializada"
            case 3: return "emergencia"
            
        