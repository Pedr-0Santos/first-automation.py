import pyautogui as pa
import time

pa.pause = 1.0

print("Iniciando em 3 segundos... Não mexa")
time.sleep(3)

pa.press('super')
pa.write('firefox')
pa.press('enter')
time.sleep(4)

pa.write('https://whatsapp.com')
pa.press('enter')

print("Aguardando o whatsapp carregar")
time.sleep(15)

pa.hotkey('ctrl', 'alt', '/')
time.sleep(1)

pa.write('yuri')
time.sleep(2)
pa.press('enter')

pa.write('Oi, tudo bem com voce?')
pa.press('enter')

print("Mensagem enviada com sucesso")
