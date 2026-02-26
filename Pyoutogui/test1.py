import pyautogui
from mae import Mae, Chrome
from yt_ms import Controles_Musica

cm=Controles_Musica()
bt=Mae()

if cm.procurar_musica():
    print('achou')
else:
    print('nada')
#if bt.localizar('chrome/guia_ytmusic.png'):
 #   print('achou imagem')
#else:
#    print("não achou")

#print(pyautogui.KEYBOARD_KEYS)
#pyautogui.hotkey('volumeup')

#resultado = bt.checar('pesquisar_ini', click= True)
#print(f"resuldado do checar", resultado)


#print("Pressione Ctrl+C para parar")
#pyautogui.displayMousePosition()
#x:340 y:133
#x814 y175
