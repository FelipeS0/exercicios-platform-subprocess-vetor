def main():   
   n: int = 0
   media: int = 0
   maior: int = 0
   menor: int = 0
   vetor: list = [0] * 5
   for cont in range (0, 5):
        n = int(input(f"Qual o {cont}° número da sequência?"))
        vetor [cont] = n
        if cont == 0:
            maior = n
            menor = n
        else:    
          if n > maior:
            maior = n
          if n < menor:
            menor = n
   media = sum(vetor) / len(vetor)
   print("O maior é: ", maior, " o menor é ", menor, " e a média é: ", media)

if __name__ == "__main__":
 main()