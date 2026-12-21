class Patient:
    
    def __init__(self, name: str, age: int):
        self.__name = name
        self.__age = age
        
    def getName (self) -> str:
        return self.__name
    
    def getAge (self) -> int:
        return self.__age