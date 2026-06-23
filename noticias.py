# Importa a biblioteca 'subprocess',
# que permite abrir programas do Windows
import subprocess


# Cria uma variável chamada 'sites'
# e guarda dentro dela uma LISTA com os links que queremos abrir
sites = [
    
    # Site de notícias do Banco Central
    "https://www.bcb.gov.br/noticias",
    
    # Página do Relatório Focus do Banco Central
    "https://www.google.com/search?q=banco+do+brasil+noticias&oq=banco+do+brasil+noticias&gs_lcrp=EgZjaHJvbWUyDAgAEEUYORixAxiABDIHCAEQABiABDIHCAIQABiABDIICAMQABgWGB4yCAgEEAAYFhgeMggIBRAAGBYYHjIICAYQABgWGB4yCAgHEAAYFhgeMggICBAAGBYYHjIICAkQABgWGB7SAQg1MjU4ajBqN6gCCLACAfEFPfKFlM9gjA3xBT3yhZTPYIwN&sourceid=chrome&ie=UTF-8",
    
    # Estratégia Concursos
    "https://www.estrategiaconcursos.com.br/app/dashboard/cursos",
    
    # Github 

    "https://github.com/eduarda-239",

    # Gmail

    "https://mail.google.com/mail/"

    "https://chatgpt.com/",

    "https://outlook.live.com/"
]

# Caminho do Google Chrome no Windows
chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# Abre o Google Chrome já com todos os sites em abas
subprocess.Popen([chrome] + sites)

# Exibe uma mensagem no terminal quando terminar
print("Sites abertos com sucesso!")