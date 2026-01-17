import pyautogui
import time

"""pyautogui.click - clica
pyautogui.write - escreve
payautogui.press - pressiona uma tecla
pyautogui.hotkey - combinações de teclas"""
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
pyautogui.PAUSE = 0.9
#Passo 1: entrar no sistema

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
time.sleep(1)
pyautogui.write(link)
pyautogui.press("enter")
time.sleep(2)


#passo 2: fazer login
pyautogui.click(x=550, y=389) #clica no campo de email
pyautogui.write("oseias@gmail.com")
pyautogui.press("tab") #vai para o campo de senha
pyautogui.write("082Po!2") #escreve a senha
pyautogui.press("enter") #faz o login no sistema
time.sleep(4)

#passo 4: abrir arquivo
import pandas as pd

#importar a base de dados
tabela = pd.read_csv("produtos.csv")

for linha in tabela.index:
  #Passo 4: Cadastrar Produtos
  pyautogui.click(x=530, y=276)#clica no botão de cadastrar produto
  
  
 
  #codigo do produto
  codigo = str(tabela.loc[linha, "codigo"])
  pyautogui.write(str(codigo))
  pyautogui.press("tab")

  #marca do produto
  marca = tabela.loc[linha, "marca"]
  pyautogui.write(str(marca))
  pyautogui.press("tab")

  #Tipo do produto
  tipo = tabela.loc[linha, "tipo"]
  pyautogui.write(str(tipo))
  pyautogui.press("tab")

  #Categoria do produto
  categoria = str(tabela.loc[linha, "categoria"])
  pyautogui.write(str(categoria))
  pyautogui.press("tab")

  #Preço do produto
  preco = tabela.loc[linha, "preco_unitario"]
  pyautogui.write(str(preco))
  pyautogui.press("tab")

  #custo do produto
  custo = tabela.loc[linha, "custo"]
  pyautogui.write(str(custo))
  pyautogui.press("tab")

  #observações do produto
  obs = str(tabela.loc[linha, "obs"])
  if obs != "nan":
    pyautogui.write(str(obs))
  pyautogui.press("tab")

  #Salvar o produto
  pyautogui.press("enter")
  
  pyautogui.scroll(1000)
  time.sleep(2) 

#Passo 5: repetir 
