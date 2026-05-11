import platform
import subprocess

#Fazer um Python um processo que tenha uma função que retorne o nome do SO. A mesma
#aplicação deve ter um procedimento que chame a saída da função de nome de SO e,
#dependendo do SO (Linux ou Windows) faça a leitura da saída da função PING (parte dela muda
#dependendo do SO) e exiba apenas a média de PING que é exibido na última linha do processo.
#No Windows a saída deve ser Mdia = XXX ms e no Linux a saída deve ser avg separardo por /).
#Usar o split para que a saída seja o valor e milissegundos.
def Os_name():
    system: str = ""
    system = platform.system()
    return system

def le_processo(processo):
    vetor_processo: str = []
    vetor_saida: str = []
    saida: str = ""
    linha: str = ""
    partes: str = ""
    val: str = ""
    cont: int = 0
    
    vetor_processo = processo.split(' ')
    saida = subprocess.Popen(vetor_processo, stdout=subprocess.PIPE)
    linha = saida.stdout.readline().decode('utf-8', errors = 'ignore')
    
    
    while (linha != ''):
      linha = saida.stdout.readline().decode('utf-8', errors = 'ignore')
      if 'Average'  in linha or 'Média' in linha:
          partes = linha.replace('Average', 'Mdia').split('Mdia = ')
          if len(partes) > 1:
            val = partes[1].replace('\r', '').replace('\n', '')
            print (f"Mdia = {val[0]} ms")
            
      if 'avg' in linha:
        partes = linha.replace(' ', '/').replace('\n', '').replace('\r', '').split('/')
        for cont in range (0, len(partes)):
            if partes[cont] == 'avg':
                 print (f"avg = {partes[+5]}")

def main():
    So = Os_name()
    processo: str = ""
    if So == 'Linux':
        processo = 'ping -4 -c 10 www.google.com.br'
        le_processo(processo)
    if So == 'Windows':
        processo = 'ping -4 -n 10 www.google.com.br'
        le_processo(processo)
       
if __name__ == "__main__":
    main()       