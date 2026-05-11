def main():
    vetor: list = [0.0] * 5 
    n: float = 0.0
    média: float = 0.0
    menor: list =[0.0] * 5
    maior: float = 0.0
    contador: int = 0
    for cont in range (0, 5):
       n = float(input(f"Qual o {cont}° número da sequência?"))
       vetor [cont] = n
       
    média = sum(vetor) / len(vetor)
    for cont in range (0, 5):
       if (vetor[cont] < média):
           menor[contador] = vetor[cont]
           contador+= 1
       if (vetor[cont] > média): 
          maior+= 1     
          
    print ("média: ", média) 
    print ("notas maiores: ", maior)
    print (" notas menores: ", menor) 

if __name__ == "__main__":
   main()