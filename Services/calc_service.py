class CalcService:
    
    def __init__(self):
        pass
    
    def calcFinalPrice (self, base_price: float, factor: float):
        return base_price * factor
    
    def applyDiscount (self, final_price: float, age: int):
        discount = final_price * 0.1
        
        if age > 60:
            return final_price - discount
        
        return final_price