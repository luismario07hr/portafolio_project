class Credito:
    def __init__(self, monto: float, tasa: float):
        self.monto = monto
        self.tasa = tasa
        
    def __str__(self):
        return f"Credito de {self.monto} con tasa {self.tasa}"
        
    def calcular_comision(self):
        return self.monto * self.tasa

class Cliente:
    def __init__(self, nombre: str, ingresos: float):
        self.nombre = nombre
        self.ingresos = ingresos
        self.__creditos = []
        
    def obtener_perfil(self) -> str:
        return f"Cliente: {self.nombre}, Ingresos: {self.ingresos}"
    
    def asginar_credito (self, credito: Credito):
        self.__creditos.append(credito)
        
    @property
    def creditos(self):
        return tuple(self.__creditos)


cliente1 = Cliente("Juan Perez", 50000)
credito01 = Credito(10000, 0.05)

cliente1.asginar_credito(credito01)

for credito in cliente1.creditos:
    print(credito)
    print(f"Comision: {credito.calcular_comision()}")
    
    
print ("hello world")