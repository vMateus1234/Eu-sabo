import os
import random
import time
import threading
import tkinter as tk
from PIL import Image, ImageTk
from tkinter import messagebox

# === CONFIGURAÇÕES ===
IMG_SIZE = (600, 300)     # tamanho das imagens na tela
MIN_WAIT = 5             # intervalo mínimo entre imagens (s)
MAX_WAIT = 10             # intervalo máximo entre imagens (s)
ASSETS_DIR = "assets"  # pasta com as imagens

IMAGES = [
    os.path.join(ASSETS_DIR, f) #mostro o x "arquivo" dentro da pasta
    for f in os.listdir(ASSETS_DIR) #para cada x na pasta, percorre todos os arqv
    if f.lower().endswith((".png", ".jpg", ".jpeg")) # filtra as imagens
]

def mostrar_imagem(): 
    caminho_imagem = random.choice(IMAGES) # escolhe uma imagem aleatoriamente
    img = Image.open(caminho_imagem) # abre a imagem no pillow 

    #criar uma janela para anexar a imagem no tk
    root = tk.Tk() # cria uma janela em branco que precisa de informação a ser anexada
    root.attributes("-topmost", True) # deixa a janela sempre no topo em relação as outras

    screen_w = root.winfo_screenwidth() # screen_width = root(tk) do tamanho da tela (winfo_screenwidth)
    screen_h = root.winfo_screenheight() # mesma coisa so que com height

    # redimensiona a imagem para caber na tela inteira
    img = img.resize((screen_w, screen_h))

    # converte a imagem Pillow para um formato que o Tkinter consegue exibir
    tk_img = ImageTk.PhotoImage(img)

    # cria um rótulo (Label) que contém a imagem
    label = tk.Label(root, image=tk_img, bg="black")
    label.pack(fill="both", expand=True)  # faz o label ocupar toda a tela

    def confirmar_saida(event=None):
        resposta = messagebox.askyesno("Encerrar", "Deseja encerrar o programa?")

        if resposta:
            root.destroy()

    # permite fechar clicando com o mouse
    label.bind("<Button-1>", lambda e: root.destroy())

    # permite fechar pressionando a tecla ESC
    root.bind("<Escape>", lambda e: root.destroy())

    # exibe a janela e entra no loop principal de eventos
    root.mainloop()

# executa o script se ele for rodado diretamente (não importado)
# === LOOP PRINCIPAL ===
def mandar_imagem():
    while True:
        wait_time = random.randint(MIN_WAIT, MAX_WAIT)
        time.sleep(wait_time)
        threading.Thread(target=mostrar_imagem).start()

while __name__ == "__main__":
    mandar_imagem()  #chama a função para mostrar a imagem




