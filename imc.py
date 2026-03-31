def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    return imc

def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 24.9:
        return "Peso normal"
    elif imc < 29.9:
        return "Sobrepeso ou Pré-obesidade"
    elif imc < 34.9:
        return "Obesidade Grau I"

    elif imc < 39.9:
        return "Obesidade Grau II"
    else:
        return "Obesidade Grau 3"

peso = float(input("Escreva o seu peso (kg): "))
altura = float(input("Escreva a sua altura (m): "))

imc = calcular_imc(peso, altura)
classificacao = classificar_imc(imc)

print(f"Seu IMC é: {imc:.2f}")
print(f"Classificação: {classificacao}")

