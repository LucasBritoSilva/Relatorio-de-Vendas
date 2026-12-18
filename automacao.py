import pyautogui
import time
import pandas
import pyperclip

from config_local import caminho, destinatario, link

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

pyautogui.hotkey("ctrl", "t")

pyautogui.write("http://mail.google.com/")
pyautogui.press("enter")
time.sleep(8)

pyautogui.click(x=44, y=226)
time.sleep(6)

pyautogui.write(destinatario)
pyautogui.press("tab")
pyautogui.press("tab")

pyperclip.copy("Relatório de Vendas")
pyautogui.hotkey("ctrl", "v")
pyautogui.press("tab")

texto = f"""
Prezados,

Segue o relatório de vendas de hoje.

Faturamento: R${faturamento:,.2f}
Quantidade de produtos vendidos: {qtde_produtos:,}

Qualquer dúvida estou à disposição.
Abs,
Lucas Brito
"""
pyperclip.copy(texto)
pyautogui.hotkey("ctrl", "v")

pyautogui.click(x=1147, y=1016)