import pyautogui
import time
import pandas

from config_local import caminho, link

pyautogui.PAUSE = 0.5

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

time.sleep(2)

pyautogui.write(link)
pyautogui.press("enter")
time.sleep(3)

pyautogui.click(x=648, y=421, clicks=2)
time.sleep(1)

pyautogui.click(x=648, y=421)
pyautogui.click(x=1789, y=416)
pyautogui.click(x=1545, y=527)
time.sleep(5)
pyautogui.click(x=980, y=629)
time.sleep(3)

tabela = pandas.read_excel(caminho)

print(tabela)

faturamento = tabela["Valor Final"].sum()
qtde_produtos = tabela["Quantidade"].sum()

print(faturamento)
print(qtde_produtos)
