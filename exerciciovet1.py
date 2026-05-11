def main():
    n: int = 0
    media: int = 0
    soma_impar: int = 0
    vetor: list = [0] * 5
    
    for cont in range (0, 5):
        n = int(input(f"Qual o valor do {cont}º número da sequência? "))
        while n < 10 or n > 200:
             n = int(input(f"valor inválido para {cont}º, digite outro valor: "))
        if n % 2 == 1:
            soma_impar+= n     
        vetor[cont] = n
        media = sum(vetor) / len(vetor)
    print (f"Sua média é: {media} e sua soma dos ímpares é: {soma_impar}")  
    
if __name__ == "__main__":
    main()               
    