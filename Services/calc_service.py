class CalcService:
    
    def __init__(self):
        pass
    
    def calcTotalPrice (self, base_price: float, factor: float):
        return base_price * factor
    
    def applyDiscount (self, total_price: float, age: int):
        discount = total_price * 0.1
        
        if age > 60:
            return total_price - discount
        
        return total_price