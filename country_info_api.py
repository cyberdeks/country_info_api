import requests
import tkinter as tk
from tkinter import messagebox

def pesquisar_pais():

    pais = pais_entry.get()

    url = f"https://restcountries.com/v3.1/name/{pais}"

    resposta = requests.get(url)

    if resposta.status_code != 200:
        messagebox.showerror("Error", "Country not found!")
        return

    dados = resposta.json()

    pais_info = dados[0]

    capital = pais_info["capital"][0]
    populacao = f"{pais_info['population']:,}"
    regiao = pais_info["region"]
    idioma = list(pais_info["languages"].values())[0]
    moeda = list(pais_info["currencies"].values())[0]["name"]

    messagebox.showinfo(f"Country: {pais.upper()}", f"Capital: {capital}\n\nPopulation: {populacao}"
                        f"\n\nRegion: {regiao}\n\nLanguage: {idioma}\n\nCurrency: {moeda}")

janela = tk.Tk()
janela.title("Country Search")

largura = 270
altura = 150
largura_tela = janela.winfo_screenwidth()
altura_tela = janela.winfo_screenheight()
pos_x = int(largura_tela / 2 - largura / 2)
pos_y = int(altura_tela / 2 - altura / 2)
janela.geometry(f"{largura}x{altura}+{pos_x}+{pos_y}")

label_pais = tk.Label(janela, text="Search for the country name:")
label_pais.pack(pady=10)

pais_entry = tk.Entry(janela, width = 30)
pais_entry.pack(pady=5)

botao_pesquisar = tk.Button(janela, text="Search", command=pesquisar_pais, width=15)
botao_pesquisar.pack(pady=20)

janela.mainloop()