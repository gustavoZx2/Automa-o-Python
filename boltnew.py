import pyperclip
from playwright.sync_api import sync_playwright 
import time

with sync_playwright() as pw:
    #iniciar e abrir navegador
    navegador = pw.chromium.launch(headless=False)
    contexto = navegador.new_context()
    #abrir navegador
    pagina = contexto.new_page()

    #abrir página
    pagina.goto('https://www.emailnator.com')



    #GERAR E GUARDAR EMAIL
    pagina.get_by_role("checkbox", name="GoogleMail").click()
    pagina.get_by_role("checkbox", name="Domain").click()
    pagina.get_by_role("checkbox", name="+Gmail").click()
    time.sleep(2)
    pagina.get_by_role("button", name="Generate New").click()
    email_input = pagina.get_by_role('textbox', name= 'Email Address')
    email_gerado = email_input.input_value()
    time.sleep(2)
    pagina.get_by_role("button", name="Go !").click()



    #GERADOR DE USERNAMES
    pagina2 = contexto.new_page()
    pagina2.goto('https://fullnamegenerator.com/pt/')
    pagina2.get_by_label("Tipo de nome").select_option("1")
    pagina2.get_by_label("País").select_option("ru")
    pagina2.get_by_role("button", name="Gerar Nome").click()
    pagina2.get_by_role("button", name="Copiar").click()
    time.sleep(3)
    nome_gerado = pyperclip.paste()



    #GERADOR DE SENHAS
    pagina3 = contexto.new_page()
    pagina3.goto('https://www.avast.com/pt-br/random-password-generator#pc')
    time.sleep(3)

    pagina3.get_by_role("link", name="Copiar").click()
    senha_copiada = pyperclip.paste()


    #CRIAR CONTA NA BOLT
    pagina4 = contexto.new_page()
    pagina4.goto('https://bolt.new/?rid=9wiclr')
    time.sleep(3)

    pagina4.get_by_role("button", name="Create your account").click()
    pagina4.get_by_role("textbox", name="Email").fill(email_gerado)
    pagina4.get_by_role("textbox", name="Username").fill(nome_gerado)
    pagina4.get_by_role("textbox", name="Password", exact=True).fill(senha_copiada)
    pagina4.get_by_role("textbox", name="Password confirmation").fill(senha_copiada)
    pagina4.get_by_role("button", name="Sign Up", exact=True).click()



    
    time.sleep(3600)
    navegador.close()

    print(f'O email gererado é: {email_gerado}')
    print(f'A senha gerada foi {senha_copiada}')
    print(f'O nome gerado foi {nome_gerado}')