class calculadora_De_Impostos:
    def __init__(self,salario,taxa_INSS,taxa_IR):
        self.salario=salario
        self.taxa_INSS=taxa_INSS
        self.taxa_IR=taxa_IR
    def calcINSS( self ):
        return self.salario*self.taxa_INSS
    def CalcIR(self):
        base=self.salario-self.calcINSS()
        return base*self.taxa_IR
    def salario_liquido( self ):
        return self.salario-self.calcINSS()-self.CalcIR()

c=calculadora_De_Impostos(5000,0.09,0.15)
print("INSS:",c.calcINSS())
print("IR:",c.CalcIR())
print("Líquido:",c.salario_liquido())