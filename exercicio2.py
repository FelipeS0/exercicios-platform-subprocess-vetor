import platform
import subprocess


def nome_Os():
    system: str = ""
    system = platform.system()  
    return system 

def  processo_filho(processo, Id):
  sistema =  nome_Os()
  if Id == 2 and sistema == 'Windows':
      subprocess.run(['TASKKILL', '/F', '/PID', processo])
      
  if Id == 3 and sistema == 'Windows':
      subprocess.run(['TASKKILL', '/F', '/IM', processo])
      

def main():
  sistema: str = ""
  sistema = nome_Os()
  decisão: int  = 0
  vetor_proc: str = []
  lista: str = ''
  text: str = ''  
    
  decisão = int(input("Qual o processo desejado? (1 – para listar os processos, 2 – para matar por PID, 3 – para matar por nome e 9 – para encerrar a aplicação) "))
    
  if decisão == 1 and sistema == "Windows":
       vetor_proc = ('TASKLIST /FO TABLE')
       lista = subprocess.run(vetor_proc)
       print (lista.stdout)
      
  if decisão ==2:
        vetor_proc = str(input("Qual o PID do processo? "))
        processo_filho(vetor_proc, decisão)
        
  if decisão == 3 and sistema == 'Windows':
      vetor_proc = str(input("Qual o nome do processo para ser encerrado? "))
      processo_filho(vetor_proc, decisão)
    
  if  decisão == 9:
        return
  
  if decisão == 1 and sistema == "Linux":
        vetor_proc = 'ps -ef'
        lista = subprocess.run(vetor_proc)
        print (lista.stdout)
        
        
        
if __name__ == "__main__":
    main()        
    
    
