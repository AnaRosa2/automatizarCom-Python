# bibliotecas = pacotes de código
# python -m pip install pyautogui

import pyautogui # para usar a biblioteca pyautogui
import time      
# importar outra biblioteca do Python para dar tempo específico entre ações
# não precisa instalar ela pois já vem no Python

# pyautogui.click -> clica na tela
# pyautogui.write -> escreve um texto, para número tem que transformar em texto com str()
# pyautogui.press -> aperta uma tecla
# pyautogui.hotkey -> aperta um atalho
# pyautogui.pixel -> ler a cor de um pixel específico da tela

pyautogui.PAUSE = 6 # aqui é um number, por isso não usa ()
link = 'https://dlp.hashtagtreinamentos.com/python/intensivao/login'

# Paso a passo do programa (Algoritmo)
# Paso 1: Entrar no sistema da empresa
# abrir o navegador

pyautogui.press('win')
pyautogui.write('Edge')
pyautogui.press('enter') 

pyautogui.write(link)
pyautogui.press('enter')
# fazer uma pausa maior para o sistema carregar
time.sleep(4)

# Paso 2: Fazer login
#clicar no campo do email
pyautogui.click(x=696, y=366)
pyautogui.write('pythonimpressionador@gmail.com')
pyautogui.press('tab') # passa para o prox campo
pyautogui.write('1234@5ads')
pyautogui.press('tab')
pyautogui.press('enter')
# fazer pausa maior para o site carregar
time.sleep(10)

# Paso 3: Abrir base de dados
# python -m pip install pandas openpyxl para mexer com base de dados
import pandas

tabela = pandas.read_csv('produtos.csv')
print(tabela)

# Paso 4: Cadastrar 1 produto
# codigo
pyautogui.click() # clicar no campo do código


# Paso 5: Repetir o passo 4 até acabar a lista de produtos

