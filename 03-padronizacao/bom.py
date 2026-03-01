"""Módulo para cálculo de impostos sobre salário."""

from dataclasses import dataclass


@dataclass
class CalculadoraDeImpostos:
    """Calcula descontos de INSS e IR sobre um salário bruto."""

    salario_bruto: float
    taxa_inss: float
    taxa_ir: float

    def calcular_inss(self) -> float:
        """Retorna o valor descontado de INSS."""
        return self.salario_bruto * self.taxa_inss

    def calcular_ir(self) -> float:
        """Retorna o valor descontado de IR (base = salário − INSS)."""
        base_calculo = self.salario_bruto - self.calcular_inss()
        return base_calculo * self.taxa_ir

    def calcular_salario_liquido(self) -> float:
        """Retorna o salário após todos os descontos."""
        return self.salario_bruto - self.calcular_inss() - self.calcular_ir()


if __name__ == "__main__":
    calculadora = CalculadoraDeImpostos(
        salario_bruto=5000,
        taxa_inss=0.09,
        taxa_ir=0.15,
    )
    print(f"INSS:    R$ {calculadora.calcular_inss():.2f}")
    print(f"IR:      R$ {calculadora.calcular_ir():.2f}")
    print(f"Líquido: R$ {calculadora.calcular_salario_liquido():.2f}")