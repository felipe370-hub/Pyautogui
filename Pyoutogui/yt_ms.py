import time
from mae import Mae, Chrome, Reniciar
import json

import pyautogui
pyautogui.PAUSE = 3.0


bot= Mae()
chrome1= Chrome('jsons/erro.json')
abas= Chrome('jsons/erro.json')




   
class Controles_Musica():
   def __init__ (self):
      self.delay =1.2

   def escolher_musica(self):
      with open("jsons/list_music.json", "r", encoding="utf-8") as arquivo:
         dados = json.load(arquivo)

      musicas = dados["musicas"]

      print("Escolha uma música:")
      for i, musica in enumerate(musicas):
         print(f"{i} - {musica}")

      while True:
         escolha = input("Digite o número OU nome da música: ")

        # Se for número
         if escolha.isdigit():
            escolha = int(escolha)
            if 0 <= escolha < len(musicas):
                return musicas[escolha]
            else:
                print("Número inválido.")

        # Se for nome da música
         elif escolha in musicas:
            return escolha

         else:
            print("Entrada inválida. Digite o número ou o nome exato da música.")

   def musica(self):
      musica =self.escolher_musica()  
    #  self.focar_aba()
      self.focar()
      bot.escrever(musica , enter=True)

   def focar_aba(self):
      if not bot.checar("guias", click=True):
         return False
      bot.teclas('alt','tab')
      
   def focar(self):
      time.sleep(1.5)

   def pular_musica(self):
      self.focar_aba()
      self.focar()
      bot.teclas('shift', 'n')

   def voltar_musica(self):
      self.focar_aba()
      self.focar()
      bot.teclas('shift', 'p')

   def pausar_musica(self):
      self.focar_aba()
      self.focar()
      bot.press('space')
   
   def aumentar_volume(self):
      self.focar_aba()
      self.focar()
      bot.press('volumeup')
   
   def diminuir_volume(self):
      self.focar_aba()
      self.focar()
      bot.press('volumedown')

   def procurar_musica(self):
      encontrou = bot.checar('pesquisar_ini', click= True)
      if not encontrou:
         bot.checar('pesquisar_inciali', click=True)
         return False 
      self.focar()
      bot.teclas('ctrl', 'a')
      bot.press('backspace')
      self.musica()
      return True
      
   def buscar_musica(self):
      self.focar_aba()
      self.focar()
      self.musica()
  


class Youtube(Controles_Musica):


   def iniciar_youtube(self):
  
      time.sleep(1)
      bot.press('win')
      bot.escrever('chrome', enter=True)
      bot.esperar(5)

      if not bot.checar('trabalho', click=True):
         return False
      print("Aviso do Chrome encontrado e clicado.")
     
      bot.esperar(3)
      abas.verificar_abas()
      bot.esperar(2)

      bot.escrever('ytmusic', enter=True)
      bot.esperar(3) 
      
      if chrome1.detectar_erro():
         print("Erro do Chrome detectado!")

         resolvido = chrome1.erro_da_pagina()

         if not resolvido:
            print("Erro crítico. Reiniciando do zero...")
            return False  # <- faz reiniciar tudo

      else:
         print("Nenhum erro do Chrome encontrado. Continuando fluxo.")
      bot.esperar(3)  

      if not bot.checar('youtube', click= True ):
         return False
      print("youtube music achado")   

      bot.esperar(7)

      if not bot.checar('pesquisar_mu', click=True):
         return False
      print("barra de pesquisa achado")
      bot.esperar(5)


      self.musica()
      bot.esperar(4)

      if not bot.checar('play', click=True):
         return False
      print("reproduzindo ")
   
   def procurar_musica(self,): 

      if not bot.checar('pesquisar_mu' ,click=True):
         return False
      
      bot.teclas('ctrl','a')
      bot.esperar(6)
      bot.press('backspace')
      self.musica()




   



#
if __name__ == "__main__":
   yt=Youtube()

   
   while True:
      sucesso = yt.iniciar_youtube()

      if sucesso:
         print("YouTube iniciado com sucesso.")
         break
      bot.esperar(5)


