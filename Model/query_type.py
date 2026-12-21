from typing import Literal

query_type = {
    "general": 1,
    "especializada": 1.5,
    "emergencia" : 2
}

key_query_type = Literal["general", "especializada", "emergencia"]

class QueryType:
    
    def __init__(self, type: key_query_type):
        self.__type: key_query_type = type
        self.__factor: float = query_type[type]
        
    def getType (self) -> key_query_type:
        return self.__type
    
    def getFactor (self) -> float:
        return self.__factor
    
        