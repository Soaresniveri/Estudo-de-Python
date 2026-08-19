# Pega o caminho da pasta de downloads do usuário e imprime na tela.
from pathlib import Path
import shutil
import time
download = Path.home() / "Downloads" #Descobre onde é a pasta downloads 
print(f"Caminho do Download: {download} \n")

tipos_arquivos = { # Extensões dos arquivos.
    "Documentos": [".txt", ".pdf", ".docx"],
    "Imagens": [".jpg", ".jpeg", ".webp", ".png", ".gif", ".svg"],
    "Musicas": [".mp3", ".wav", ".flac", ".ogg"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov", ".webm"],
    "Compactados": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Planilhas": [".xlsx", ".xls", ".csv", ".ods"],
    "Programas": [".exe", ".msi", ".bat"],
    "Outros": []
}

while True: # Loop infinito para organizar os arquivos da pasta downloads   

    time.sleep(5) # Espera 60 segundos para organizar os arquivos da pasta downloads

    for item in download.iterdir(): # Vê os arquivos da pasta downloads
        if item.is_file(): # Verifica se é um arquivo

            encontrou_categoria = False

            for categoria in tipos_arquivos: # Percorre as categorias de arquivos (Documentos, Imagens, Musicas)
                if encontrou_categoria:
                    break

                for extensao in tipos_arquivos[categoria]: # Percorre as extensões de cada categoria (txt, pdf, jpg, webp, png, mp3, wav)
                    if item.name.lower().endswith(extensao):
                        encontrou_categoria = True
                        print(item, categoria)

                        pasta_categoria = download / categoria
                        pasta_categoria.mkdir(exist_ok=True)

                        shutil.move(str(item), str(pasta_categoria))

                        break

            if not encontrou_categoria:
                categoria = "Outros"
                print(item, categoria)

                pasta_categoria = download / categoria
                pasta_categoria.mkdir(exist_ok=True)

                shutil.move(str(item), str(pasta_categoria))