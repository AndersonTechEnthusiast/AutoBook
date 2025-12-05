# AutoBook

> **AutoBook** — script Python para automação de publicações (versão inicial)

## Descrição

AutoBook é um script em Python que automatiza o processo de publicação de imagens em uma conta do Facebook através de Selenium + interação via `pyautogui`. O objetivo é facilitar postagens repetitivas (ex.: catálogo de produtos) a partir de uma pasta de imagens.

> **Importante:** este projeto é uma **ferramenta de automação de interface** (UI automation). O uso indevido — como automação de contas sem permissão, violação dos Termos de Serviço do Facebook ou tentativa de contornar mecanismos de segurança — pode resultar em suspensão da conta. Sempre prefira usar APIs oficiais quando disponíveis e tenha autorização para automatizar qualquer conta.

---

## Funcionalidades principais

* Interface de seleção de arquivos (Tkinter `filedialog`) para escolher imagens.
* Validação das extensões das imagens (png, jpeg, jpg, avif).
* Criação de pasta com nome amigável (apenas letras, conforme regex configurada).
* Cópia das imagens selecionadas para a pasta criada.
* Login automático no Facebook (pelo seletor de campos `email` e `pass`) usando Selenium.
* Publicação das imagens repetidas vezes conforme informado pelo usuário, via interação com elementos da página e `pyautogui` para completar uploads.
* Limpeza final: remove arquivos da pasta e apaga a pasta criada.

---

## Requisitos

* Python 3.8+
* Chrome (ou Chromium) instalado

Pacotes Python (ex.: `pip install`):

```bash
pip install colorama tqdm pyfiglet selenium webdriver-manager pyautogui
```

> Observações: `tkinter` geralmente vem com a instalação padrão do Python em muitos sistemas. No Windows, macOS e algumas distros Linux pode ser necessário instalar pacotes adicionais para que `pyautogui` funcione (dependências de sistema, suporte a X11 no Linux, etc.).

---

## Como usar

1. Abra o terminal e execute o script:

```bash
python autobook.py
```

2. Na interface de terminal o script exibirá um título em ASCII art e pedirá seu nome.
3. Informe o **nome da pasta** onde serão gravadas as imagens (aceita apenas letras — `^[A-Za-z]+$`).
4. Será aberta uma janela de seleção de arquivos para escolher as imagens (aceitas: `.png`, `.jpeg`, `.jpg`, `.avif`).
5. Informe seu **E‑mail** e **Senha** do Facebook quando solicitado.
6. Informe **quantas vezes** deseja que o script publique as imagens.

> O script abrirá uma instância do Chrome controlada por Selenium, fará login e tentará postar nas áreas detectadas do Facebook. Ele faz uso de `pyautogui`, portanto a tela não deve ser bloqueada e o usuário não deve usar o computador durante a automação.

---

## Estrutura e trechos importantes do código

* Validação do nome da pasta: `regex = re.compile(r"^[A-Za-z]+$")`
* Tratamento de arquivos: função `tratador_files(file)` — filtra por extensão e gera listas de erros e arquivos válidos.
* Funções de interação com o Selenium:

  * `email_input(text, nav)` — insere o e‑mail
  * `password_input(text, nav)` — insere a senha
  * `button_enter(nav)` — clica no botão de login
  * `post(nav, path)` — lógica para realizar upload e publicar
* Uso do `webdriver_manager` para instalar o driver do Chrome automaticamente.

---

## Avisos de segurança & ética

* **Nunca** compartilhe seu e‑mail e senha com terceiros. Considere usar métodos mais seguros (autenticação por token, OAuth) e contas de teste.
* Automatizar a UI do Facebook com credenciais reais pode violar os Termos de Serviço e acionar mecanismos de proteção (2‑step verification, detecção de atividade suspeita).
* **Recomendação:** prefira integrar via API oficial (quando possível) ou Bot/integração autorizada; caso precise usar este script para tarefas internas, restrinja-o a contas de teste.

---

## Limitações conhecidas

* O script depende de seletores textuais (ex.: `//span[contains(text(), 'No que você está pensando,')]`) que podem mudar com atualizações do Facebook.
* Usa `pyautogui` para escrever caminhos e pressionar teclas — isso torna a automação sensível ao foco da janela, resolução, e estado do sistema (por ex., notificações, diálogo de permissões).
* Não trata todos os possíveis erros de rede ou de elementos não encontrados; há vários loops `while True` que podem bloquear indefinidamente em casos específicos.
* A validação do nome da pasta só aceita letras (sem números nem espaços).

---

## Melhorias sugeridas (TODO)

* Substituir a automação por integrações via API (Facebook Graph API) para postagens oficiais e confiáveis.
* Implementar tratamento de exceções mais robusto (timeouts configuráveis, logs, backoff).
* Adicionar arquivo de configuração (`config.yaml` / `.env`) para armazenar parâmetros (não as credenciais em texto puro!).
* Implementar verificação de sucesso da postagem (confirmação via DOM ou captura de resposta).
* Remover o uso de `pyautogui` e subir arquivos diretamente via Selenium (quando possível) com `send_keys` no `<input type="file">`.
* Suporte a nomes de pasta com espaços e caracteres acentuados (ajustar regex e normalização).
* Adicionar testes automatizados e modo `--dry-run` para simulações.

---

## Exemplo de execução

```bash
python autobook.py
# fluxo interativo: informe nome da pasta, selecione imagens, email, senha e número de repetições
```

---

## Limpeza final

Ao final do processo o script remove todos os arquivos copiados para a pasta criada e apaga a própria pasta.

> Se preferir manter um backup, faça cópias antes de executar o script.

---

## Licença

MIT — use por sua conta e risco. Modifique conforme necessário.

---

## Autor

* Criado a partir do código fornecido por Anderson
