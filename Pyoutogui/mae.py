import  pyautogui
import time
import numpy as np
import mss
import cv2
import os
import subprocess
import json

    #PYAUTOGUI

class Mae:
    def __init__(self,delay=1.2):
        self.delay=delay
        self.sct= mss.mss()
        pyautogui.PAUSE=self.delay

        self.template ={
            "youtube": cv2.imread("yt_music/youtube.png", cv2.IMREAD_GRAYSCALE),
            "play": cv2.imread("yt_music/reproduzir.png", cv2.IMREAD_GRAYSCALE),
            "pesquisa_ini": cv2.imread("yt_music/pesquisar_ytazul.png", cv2.IMREAD_GRAYSCALE),
            "pesquisa_inicial": cv2.imread("yt_music/pesquisar_ytcinza.png", cv2.IMREAD_GRAYSCALE),
            "pesquisar_mu": cv2.imread("yt_music/pesquisar.png", cv2.IMREAD_GRAYSCALE),
            "trabalho": cv2.imread("chrome/trabalho.png", cv2.IMREAD_GRAYSCALE),
            "guia": cv2.imread("chrome/guia.png", cv2.IMREAD_GRAYSCALE),
            "guias": cv2.imread("chrome/guia._ytmusic.png", cv2.IMREAD_GRAYSCALE),
        }

    def esperar(self,tempo):
        time.sleep(tempo)
    
    def press(self,tecla):
        pyautogui.press(tecla)
    
    def escrever(self,texto,interval=0.2, enter=False):
        pyautogui.typewrite(texto, interval=interval)
        if enter:
            self.press('enter')

    
    def digitar(self,texto,): 
        self.escrever(texto )

    def teclas(self, *keys):
        pyautogui.hotkey(*keys)

    def mause(self,x,y):
        pyautogui.moveTo(x,y)

    def localizar(self,nome_template,threshold=0.8, click=False):
        #template = cv2.imread(imagem, cv2.IMREAD_GRAYSCALE)
        template = self.template.get(nome_template)
        if template is None:
            print(f"Imagem não encontrada no projeto:")
            return False
        
    # TELA DOS MONITORES

        monitores = self.sct.monitors
         
        if len(monitores) >2:
            monitor = monitores[2]
        else:
            monitor = monitores[1]

    #SOBRE OS PIXEL QUE IRA PROCURAR

        screenshot = np.array(self.sct.grab(monitor))
        tela_gray = cv2.cvtColor(screenshot, cv2.COLOR_BGRA2GRAY)


        #resultado = cv2.matchTemplate(tela_gray, template, cv2.TM_CCOEFF_NORMED)
        #_, max_val, _, max_loc = cv2.minMaxLoc(resultado)
        tela_gray = cv2.resize(tela_gray, (0, 0), fx=0.5, fy=0.5)
        template = cv2.resize(template, (0, 0), fx=0.5, fy=0.5)

        resultado = cv2.matchTemplate(tela_gray, template, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, max_loc = cv2.minMaxLoc(resultado)

        

    #SABER O TAMANHO DA TELA E ONDE A IMAGEM VAI ESTÁ

        if max_val >= threshold:
            x, y = max_loc
            h, w = template.shape

            x = int(x * 2)
            y = int(y * 2)
            w = int(w * 2)
            h = int(h * 2)

            # calcula centro automaticamente
            centro_x = x + w // 2 + monitor["left"]
            centro_y = y + h // 2 + monitor["top"]

            print(f"Imagem encontrada ({max_val:.2f})")

    #CLICLAR NA IMAGEM 

            if click:
                pyautogui.click(centro_x, centro_y)

            return  True
#(x, y, w, h)
        print(f"Imagem não encontrada ({max_val:.2f})")
        return False
    
    
    def checar(self, imagem,click=False, threshold=0.8, tempo=10):
        inicio= time.time()

        while time.time() - inicio < tempo:
            encontrou = self.localizar(imagem, threshold = threshold, click=click)

            if encontrou:
                return True
            time.sleep(1.0)
        
        print(f"{imagem} não encontrada")
        return False
        

class Reniciar:

    def fechar_processo(self,nome_processo):
        print(f"Fechando processo: {nome_processo}")
        subprocess.run(f"taskkill /f /im {nome_processo}", shell=True)
        time.sleep(2)

    def abrir_programa(self,comando):
        print(f"Abrindo programa: {comando}")
        os.system(comando)
        time.sleep(5)
    
    def reiniciar_programa(self, nome_processo, comando_abrir):

        self.fechar_processo(nome_processo)
        self.abrir_programa(comando_abrir)


class Chrome(Reniciar,Mae):
    def __init__(self,erro_json="json/erro.json",imagem=None,tentativas=3, delay=5):
        Mae.__init__(self)
        self.imagem = imagem
        self.tentativas = tentativas
        self.delay = delay
        self.erros_chrome = []
        self.chrome=[]

        with open(erro_json, "r", encoding="utf-8") as f:
            dados = json.load(f)
        self.erros_chrome = dados["erros_chrome"]
        self.chrome = dados["chrome"]
    

    def detectar_erro(self, threshold=0.8):
        for img_erro in self.erros_chrome:
            if self.localizar(img_erro, threshold=threshold):
                print(f"Erro detectado: {img_erro}")
                return True
        return False
    
    def erro_da_pagina(self):
        tentativa = 0

        while tentativa < self.tentativas:
            print(f"Verificando erro na página... Tentativa {tentativa + 1}")

            erro_detectado = False
            for i in range(5):  # verifica por ~5 segundos
                if self.detectar_erro(threshold=0.7):
                    erro_detectado = True
                    break
                time.sleep(2)

            if erro_detectado:
                print("Erro detectado na página.")
                pyautogui.press('F5')
                time.sleep(self.delay)
                tentativa += 1
            else:
                print("página carregada")
                return True

        print('continua com o erro')
        self.reiniciar_programa("chrome.exe", "start chrome")
        return False
    
    def verificar_abas(self):
        if self.localizar('guia', threshold=0.9):
            print("ja existe aba aberta")
            self.teclas('ctrl', 't')
            self.esperar(2)
        else:
            print("Nenhuma aba do Chrome encontrada.")
            return True
