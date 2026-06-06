def __init__(self, titular, saldo_inicial): 
    self.titular = titular 
    self.saldo = saldo_inicial 

def consultar_saldo(self): 
    print(f"\nSaldo disponible: ${self.saldo:,.0f}")

def depositar(self):
    monto = float(input("\nIngrese el monto a depositar: $"))
    if monto > 0:
        self.saldo += monto
        print(f"\nDepósito realizado correctamente: ${self.saldo:,.0f}")
    else:
        print("\nMonto inválido.")
    
def retirar(self): 
    monto = float(input("Ingrese el monto a retirar: ")) 
    if monto <= 0: 
        print("Monto inválido.") 
    elif monto > self.saldo: 
        print("Fondos insuficientes.") 
    else: 
        self.saldo -= monto 
        print("Retiro realizado correctamente.") 
def menu(self): 
    while True:
        print("\n===== CAJERO AUTOMÁTICO =====") 
        print("1. Consultar saldo")