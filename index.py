from colorama import Fore          
# Importa "Fore" da biblioteca Colorama.
# "Fore" = "foreground" (cor do texto).
# Permite imprimir textos coloridos no terminal.

from tqdm import tqdm              
# Importa a função tqdm.
# "tqdm" = "taqaddum" (árabe para progresso).
# Mostra barra de progresso elegante no terminal.

import pyfiglet                    
# Biblioteca para gerar textos em ASCII art.
# "figlet" = "FIGure LETters" (letras em figura).
# Serve para criar títulos bonitões no terminal.

import os                          
# Módulo do sistema operacional.
# Usado para acessar pastas, arquivos e comandos do SO.

import time                        
# Controle do tempo.
# Permite usar "sleep" (pausas) e medir duração.

import re                          
# "Regular Expressions" — expressões regulares.
# Usado para buscar, validar e manipular padrões de texto.

from selenium import webdriver     
# Importa o controlador principal do navegador.
# É quem abre, fecha e dirige o Chrome/Edge/Firefox etc.

from selenium.webdriver.chrome.service import Service  
# Gerencia o serviço do ChromeDriver.
# "Service" = controla o processo do driver do Chrome.

from selenium.webdriver.common.by import By            
# "By" define COMO localizar elementos na página.
# Ex: By.ID, By.XPATH, By.CSS_SELECTOR...

from webdriver_manager.chrome import ChromeDriverManager  
# Gerencia o ChromeDriver automaticamente.
# Baixa e atualiza a versão correta do driver sem você mexer.

from selenium.webdriver.support.ui import Select       
# Classe usada para controlar elementos <select>.
# Permite escolher opções de dropdowns nativos do HTML.

from selenium.common.exceptions import NoSuchElementException  
# Exceção padrão do Selenium quando um elemento NÃO é encontrado.
# Evita crash do código e permite tratar erros de busca.

from selenium.webdriver.chrome.options import Options

from tkinter import Tk
from tkinter import filedialog

import shutil

import pyautogui

from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

root = Tk()
root.withdraw() # esconde janela principal
root.attributes('-topmost',True)
titulo = pyfiglet.figlet_format("AutoBook")
print(Fore.LIGHTGREEN_EX+titulo+Fore.WHITE)

m1 = ['👋 Olá \n😄 Qual seu '+Fore.GREEN+'Nome: '+Fore.WHITE]

for i in m1:
    for l in i:
        print(f"{l}",end="",flush=True)
        time.sleep(0.05)

nome = input("")

m2 = ['🌟 Otimo \n Bem - Vindo '+Fore.GREEN+f'{nome}'+Fore.WHITE+' \n 📄 '+Fore.GREEN+'COMO FUNCIONA O PROJETO'+Fore.WHITE+'\n O '+Fore.GREEN+'AutoBook'+Fore.WHITE+' é um sistema de '+Fore.GREEN+'automação'+Fore.WHITE+' projetado para simplificar e acelerar o processo de '+Fore.GREEN+'publicação'+Fore.WHITE+' de conteúdos em plataformas digitais.\n Ele atua como um '+Fore.GREEN+'autopublicador inteligente'+Fore.WHITE+', capaz de executar tarefas repetitivas com precisão, garantindo '+Fore.GREEN+'consistência, agilidade'+Fore.WHITE+' e '+Fore.GREEN+'controle'+Fore.WHITE+' total das postagens.\nCombinando '+Fore.GREEN+'Python, Selenium'+Fore.WHITE+' e lógica de '+Fore.GREEN+'automação web'+Fore.WHITE+', o projeto analisa, prepara e executa ações de forma totalmente automática, reduzindo o esforço manual e eliminando erros humanos.\n O objetivo é fornecer uma ferramenta confiável para criadores, equipes e projetos que desejam otimizar seu fluxo de '+Fore.GREEN+'postagens'+Fore.WHITE+', manter presença ativa em redes sociais e aumentar a eficiência operacional.\n O AutoBook nasce como uma solução enxuta, mas com visão de crescimento, abrindo caminho para integrações futuras, dashboards, relatórios e expansão para múltiplas plataformas.\n\n ❌ '+Fore.RED+'PROTOCOLOS QUE OCASIONARÃO ERROR  ❌\n '+Fore.WHITE+'🎯 siga esses passos e evite '+Fore.RED+'erros'+Fore.WHITE+' e '+Fore.RED+'interrompimentos'+Fore.WHITE+' do '+Fore.GREEN+'fluxo do processo'+Fore.WHITE+' \n 1️⃣  '+Fore.RED+'Evite'+Fore.WHITE+' usar postagens que '+Fore.RED+'NÃO SEJAM FOTOS'+Fore.WHITE+' o sistema so comporta fotos de publicação de '+Fore.GREEN+'produtos'+Fore.WHITE+' quaisquer informações que deseje adicionar , edite a imagem com '+Fore.GREEN+'TODAS AS INFORMAÇÕES QUE QUISER'+Fore.WHITE+' \n 2️⃣  O sistema está '+Fore.GREEN+'programado'+Fore.WHITE+' apenas para '+Fore.GREEN+'postagens'+Fore.WHITE+' em '+Fore.GREEN+'plataformas de comunicações'+Fore.WHITE+' , entretanto essa a '+Fore.GREEN+'versão'+Fore.WHITE+' que está usando é uma '+Fore.GREEN+'Versão Inicial 1.0'+Fore.WHITE+'\n🌐  REDES SOCIAIS SUPORTADAS:  \n 📱 '+Fore.BLUE+' Facebook '+Fore.WHITE+'\n ⚠️  haverão '+Fore.GREEN+'Atualizações'+Fore.WHITE+' que trarão mais '+Fore.GREEN+'Redes Sociais'+Fore.WHITE+'. \n\n ⚙️ '+Fore.GREEN+' PROTOCOLOS DE FUNCIONAMENTO \n'+Fore.WHITE+'🎯 siga esses '+Fore.GREEN+'passos'+Fore.WHITE+' para evitar possivéis '+Fore.RED+'erros humanos'+Fore.WHITE+' , seguindo os protocolos , não haverá '+Fore.RED+'errors'+Fore.WHITE+'.Pelo contrário todo o sistema funcionará com '+Fore.GREEN+'sucesso'+Fore.WHITE+'\n 1️⃣  PASSO: \n     ➡️  De um nome para a pasta que deseja inserir as '+Fore.GREEN+'publicações'+Fore.WHITE+' 📁\n 2️⃣  PASSO: \n     ➡️  Adicione nessa '+Fore.GREEN+'Pasta'+Fore.WHITE+' todas as '+Fore.GREEN+' Imagens'+Fore.WHITE+'.\n 3️⃣  PASSO: \n     ➡️  Para Acessar sua conta necessitaremos de seu '+Fore.GREEN+'E-mail'+Fore.WHITE+' e '+Fore.GREEN+'Senha'+Fore.WHITE+'.\n 4️⃣  PASSO: \n     ➡️  Defina a '+Fore.GREEN+'quantidade de vezes'+Fore.WHITE+' que você quer que o programa poste sua '+Fore.GREEN+'publicação'+Fore.WHITE+'. \n\n 📁  Nome Da '+Fore.GREEN+'Pasta'+Fore.WHITE+': ']

for i in m2:
    for l in i:
        print(f"{l}",end="",flush=True)
        time.sleep(0.05)
# pega o nome da pasta
pasta = input("")
# crie um regex 
regex = re.compile(r"^[A-Za-z]+$")
# re.compile = pré-compila
# r"" = diz ao python interpretar cruamente , sem considerar como escape como (\n),(\t),(\),etc
# ^ = diz "o padrão tem que começar exatamente aqui, no início da string"
# $ = diz "o padrão termina aqui , no final da string"
# + = diz "um ou mais" 
# tudo junto "^[A-Za-z0-9]+$" = signica que a string ^[]+$ deve iniciar-se com uma letra(maiscula ou minuscula) e terminar com uma letra(maiscula ou minuscula)

# criando funcão de validação
def validacao(text):
    # se a instância for do tipo texto (string | str)
    if isinstance(text,str):
        # retorne em booleano (True ou False)
        return bool(regex.match(text))
    # se a instância não for do tipo texto (string | str)
    else:
        # retorne False
        return False
errors_mensagens = {
    'error_validacao_nome_da_pasta':'❌ '+Fore.RED+'Error , verifique se o nome da pasta não contem caracteres especiais ou espaços em branco ❌'+Fore.WHITE+'\n📁 Nome da '+Fore.GREEN+'Pasta'+Fore.WHITE+': ',
    'error_verificacao_criacao_pasta':'❌ '+Fore.RED+'Error , esse nome de pasta já é existente ❌\n'+Fore.WHITE+'📁 Nome da '+Fore.GREEN+'Pasta'+Fore.WHITE+': ',
    'error_verificacao_numero_vezes': '❌ '+Fore.RED+'Error , número não conhecido ou não aceito ❌\n'+Fore.WHITE+"Quantas"+Fore.GREEN+" vezes"+Fore.WHITE+" quer repetir ?"
}
while validacao(pasta) == False:
    for i in errors_mensagens['error_validacao_nome_da_pasta']:
        for l in i:
            print(f"{l}",end="",flush=True)
            time.sleep(0.05)
    pasta = input("")
    validacao(pasta)

# criando função de verificação
def verificacao_path(path):
    # verifica se é um texto (String | str)
    if isinstance(path,str):
        # se for , verifica se o caminho da pasta existe
        if os.path.exists(path):
            # se ja existir , retorne falso (False) , não pode ter duas pastas com o mesmo nome
            return False
        # se não existir pasta com esse nome
        else:
            # crie a pasta 
            os.makedirs(pasta)

while verificacao_path(pasta) == False:
    for i in errors_mensagens['error_verificacao_criacao_pasta']:
        for l in i:
            print(f"{l}",end="",flush=True)
            time.sleep(0.05)
    pasta = input("")
    verificacao_path(pasta)

arquivos = filedialog.askopenfilenames()


def tratador_files(file):
    files = []
    errors = []
    for i in file:
        caminho_completo_em_array = str(i).split('/')
        indice_do_ultimo_elemento_da_array = len(caminho_completo_em_array) - 1
        ultimo_elemento = caminho_completo_em_array[indice_do_ultimo_elemento_da_array]
        elemento_array = str(ultimo_elemento).split(".")
        indice_da_extension = len(elemento_array) - 1
        extension = str(elemento_array[indice_da_extension]).lower()
        if extension not in ('png','jpeg','jpg','avif'):
            mensagem = Fore.RED+"❌ Error  ❌"+Fore.WHITE+", o arquivo: "+Fore.RED+f"{str(ultimo_elemento)}"+Fore.WHITE+". Não se enquadra nas diretrizes de arquivos que só aceitam arquivos de extensão "+Fore.GREEN+" (png,jpeg,jpg,avif)"+Fore.WHITE+".\n"
            errors.append(mensagem)
        else:
            mensagem = Fore.GREEN+f"{i}\n"
            files.append(mensagem)
    return {'error':errors , 'files':files}

roots_files = tratador_files(arquivos)

if len(roots_files['error']) > 0:
    for i in roots_files['error']:
        for l in i:
            print(f"{l}",end="",flush=True)
            time.sleep(0.05)

if len(roots_files['files']) > 0:
    for i in roots_files['files']:
        for l in i:
            print(f"{l}",end="",flush=True)
            time.sleep(0.05)

if len(roots_files['files']) > 0:
    for i in roots_files['files']:
        i = str(i).replace("\x1b[32m","").replace("\n","")
        caminho_array = i.split("/")
        indice_do_nome_da_imagem = len(caminho_array) - 1
        nome_do_arquivo = str(caminho_array[indice_do_nome_da_imagem]).replace("\x1b[37m","")
        origem = i
        destino = f"{pasta}/{nome_do_arquivo}"
        shutil.copy(origem,destino)
        
file_name = []
# listdir = liste o diretório (transforma os arquivos do diretório em arrays)
# (for) para percorrer todos os itens da array formada pelo (listdir)
for i in os.listdir(pasta):
    # (os.path.join) = junta a "pasta" e o "nome" do item retornando "pasta/nome"
    caminho_completo = os.path.join(pasta , i)
    # (os.path.isfile) = verifica se o arquivo é um documento (file) , retornando um valor booleano (True ou False)
    if os.path.isfile(caminho_completo):
        # (os.path.abspath) = pega o caminho absoluto
        file_name.append(os.path.abspath(caminho_completo))
        
m3 = [Fore.GREEN+"E-mail: "+Fore.WHITE]
m4 = [Fore.GREEN+"Senha: "+Fore.WHITE]

for i in m3:
    for l in i:
        print(f"{l}",end="",flush=True)
        time.sleep(0.05)
email = input("")
for i in m4:
    for l in i:
        print(f"{l}",end="",flush=True)
        time.sleep(0.05)
senha = input("")

m5 = [Fore.WHITE+"Quantas"+Fore.GREEN+" vezes"+Fore.WHITE+" quer repetir ?"]
for i in m5:
    for l in i:
        print(f"{l}",end="",flush=True)
        time.sleep(0.05)
vezes = input("")

def num(valor):
    try:
        int(valor)
        return True
    except:
        return False

while num(vezes) == False:
    for i in errors_mensagens['error_verificacao_numero_vezes']:
        for l in i:
            print(f"{l}",end="",flush=True)
            time.sleep(0.05)
    vezes = input("")

# funções de driver
def email_input(text,nav):
    contador = 0
    while True:
        try:
            input = nav.find_element(By.ID , "email")
            break
        except:
            contador = contador + 1
            print(f"{contador}")
            if contador == 1000:
                time.sleep(5)
                nav.get("https://www.facebook.com")
            pass
        
    for i in text:
        input.send_keys(i)
        time.sleep(2)
def password_input(text,nav):
    while True:
        try:
            input = nav.find_element(By.ID , "pass")
            break
        except:
            pass
    for i in text:
        input.send_keys(i)
        time.sleep(2)
def button_enter(nav):
    while True:
        try:
            button = nav.find_element(By.NAME , "login").click()
            break
        except:
            pass
def post(nav,path):
    while True:
        try:
            element_input = nav.find_element(By.XPATH , "//span[contains(text() , 'No que você está pensando,')]")
            break
        except:
            pass
    element_input.click()
    time.sleep(10)
    for i in path:
        time.sleep(2)
        while True:
            try:
                element_img = nav.find_element(By.CSS_SELECTOR, "img.x1b0d499.xl1xv1r")
                break
            except:
                pass
        element_img.click()
        time.sleep(2)
        pyautogui.write(str(i))
        time.sleep(2)
        pyautogui.press("enter")
        time.sleep(2)
        print(f"{str(i)}")
    for _ in range(6):
        time.sleep(2)
        pyautogui.press("tab")
    pyautogui.press("enter")
    time.sleep(5)
    for _ in range(4):
        pyautogui.press("tab")
        time.sleep(2)
    pyautogui.press("enter")
    time.sleep(5)
    for _ in range(9):
        pyautogui.press("tab")
        time.sleep(1)
        pyautogui.press("enter")
        time.sleep(1)
        pyautogui.press("tab")
    time.sleep(2)
    pyautogui.press("tab")
    time.sleep(2)
    pyautogui.press("enter")
    time.sleep(2)
    for _ in range(3):
        pyautogui.press("tab")
        time.sleep(2)
    pyautogui.press("enter")
chrome_options = Options()
chrome_options.add_argument("--disable-notifications")  # Isso desabilita os popups de notificações push
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
driver.get("https://www.facebook.com")
email_input(email,driver)
password_input(senha,driver)
button_enter(driver)
for _ in range(int(vezes)):
    post(driver,file_name)
    time.sleep(20)
driver.quit()
for i in os.listdir(pasta):
    caminho_completo = os.path.join(pasta , i)
    if os.path.isfile(caminho_completo):
        os.remove(caminho_completo)
os.rmdir(pasta)