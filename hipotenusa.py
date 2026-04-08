import math

def calcular_hipotenusa():
    print("--- Calculadora de Hipotenusa ---")
    
    try:
        # Recebe os lados como números reais (float)
        cateto1 = float(input("Digite o valor do primeiro cateto: "))
        cateto2 = float(input("Digite o valor do segundo cateto: "))
        
        # Verifica se os lados são positivos
        if cateto1 <= 0 or cateto2 <= 0:
            print("Erro: Os lados devem ser números reais positivos.")
            return

        # Aplicação do Teorema de Pitágoras: a² + b² = c²
        # math.sqrt calcula a raiz quadrada
        hipotenusa = math.sqrt(cateto1**2 + cateto2**2)
        
        # Exibe o resultado formatado
        print(f"A hipotenusa é: {hipotenusa:.2f}")
        
    except ValueError:
        print("Erro: Por favor, insira valores numéricos válidos.")

# Executar a função
calcular_hipotenusa()
