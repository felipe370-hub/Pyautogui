import pyautogui
import time
from mae import Mae,Chrome,Reniciar
from yt_ms import Youtube,Controles_Musica
import json
bt= Mae()
yt= Youtube()
rn=Reniciar()
ct= Controles_Musica()


#escolher a musica a ser tocada1
class Main:



    def Controle_musica(self):
        while True:
            print("\n=== CONTROLE YT MUSIC ===")
            print("1 - Pular música")
            print("2 - Voltar música")
            print("3 - Pausar/Tocar")
            print("4 - Aumentar volume")
            print("5 - Diminuir volume")
            print("6 - Sair do controle")
            print("7- Escolher musica ")
            print("8- Voltar")

            cmd = input("Comando: ")

            if cmd == "1":

                ct.pular_musica()

            elif cmd == "2":
                ct.voltar_musica()

            elif cmd == "3":
                ct.pausar_musica()

            elif cmd == "4":
                ct.aumentar_volume()

            elif cmd == "5":
                ct.diminuir_volume()

            elif cmd == "6":
                ct.buscar_musica()

            elif cmd == "7":
                print("Saindo do controle de música...")
                self.start()

            elif cmd == "8":
                rn.reiniciar_programa("chrome.exe","start chrome")
                print("Reiniciando Chrome...")
                break


            else:
                print("Comando inválido.")


    def start(self):
    

        while True:
            print("\n=== MENU ===")
            print("1 - Abrir YouTube")
            print("2 - Verificar erro")
            print("3 - Reiniciar Chrome")
            print("4 - Sair")

            escolha = input("Escolha: ")

            if escolha == "1":
                yt.iniciar_youtube()
                ct.procurar_musica()
                self.Controle_musica()
            elif escolha == "3":
                rn.reiniciar_programa("chrome.exe", "start chrome")
            elif escolha == "4":
                print("Encerrando programa...")
                break

            else:
                print("Opção inválida.")

if __name__ == "__main__":
    mn=Main()
    mn.start()
