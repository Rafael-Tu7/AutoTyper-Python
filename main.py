import pyautogui
import time
import pyperclip
import tkinter as tk

def iniciar_autodigitacao():
    # 1. Pega o texto direto da caixa de texto do Tkinter
    texto_usuario = entrada_texto.get("1.0", tk.END).strip()
    
    # Valida se o usuário digitou algo
    if not texto_usuario:
        label_status.config(text="Erro: Digite um texto primeiro!", fg="#e74c3c")
        return

    # Desativa o botão para evitar cliques duplos durante a execução
    botao_iniciar.config(state="disabled")
    label_tempo.config(text="Tempo de execução: --")

    # 2. Contagem regressiva visual na interface (10 segundos)
    for seconds in range(10, 0, -1):
        label_status.config(text=f"Começando em: {seconds}s", fg="#e67e22")
        janela.update()  # Atualiza a janela para mostrar a contagem sem travar
        time.sleep(1)

    label_status.config(text="Digitando...", fg="#2ecc71")
    janela.update()

    # 3. Início do cronômetro de execução
    inicio = time.perf_counter()

    pyautogui.press('enter')
    time.sleep(1)

    # Executa a digitação rápida caractere por caractere
    for letra in texto_usuario:
        pyperclip.copy(letra)
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(0.035)

    # 4. Fim da execução e cálculo do tempo
    fim = time.perf_counter()
    tempo_total_segundos = fim - inicio
    tempo_total_minutos = tempo_total_segundos / 60

    # Atualiza as informações finais na tela
    label_status.config(text="Texto digitado com Sucesso!", fg="#2ecc71")
    label_tempo.config(
        text=f"Tempo: {tempo_total_segundos:.2f}s ou {tempo_total_minutos:.2f} min",
        fg="#7f8c8d"
    )
    
    # Reativa o botão para uma próxima vez
    botao_iniciar.config(state="normal")


# --- CONFIGURAÇÃO DA INTERFACE GRÁFICA (TKINTER) ---
janela = tk.Tk()
janela.title("AutoTyper")
janela.geometry("500x520")
janela.configure(bg="#f8f9fa")

# Título do Programa
label_titulo = tk.Label(janela, text="AutoTyper - Digitador Automático", font=("Arial", 14, "bold"), bg="#f8f9fa", fg="#2c3e50")
label_titulo.pack(pady=15)

# Instrução
label_instrucao = tk.Label(janela, text="Cole o texto que deseja digitar abaixo:", font=("Arial", 10), bg="#f8f9fa", fg="#34495e")
label_instrucao.pack(pady=5)

# Caixa de Texto Grande (Usa tk.Text em vez de tk.Entry para aceitar parágrafos inteiros)
entrada_texto = tk.Text(janela, width=50, height=12, font=("Arial", 10), bd=2, relief="groove")
entrada_texto.pack(pady=5)

# Botão Iniciar
botao_iniciar = tk.Button(janela, text="Iniciar Digitação", command=iniciar_autodigitacao, bg="#3498db", fg="white", font=("Arial", 11, "bold"), width=20, height=2, bd=0, cursor="hand2")
botao_iniciar.pack(pady=20)

# Label de Status (Mostra a contagem regressiva e avisos)
label_status = tk.Label(janela, text="Aguardando início...", font=("Arial", 12, "bold"), bg="#f8f9fa", fg="#7f8c8d")
label_status.pack(pady=5)

# Label do Tempo de Execução
label_tempo = tk.Label(janela, text="Tempo de execução: --", font=("Arial", 10, "italic"), bg="#f8f9fa", fg="#7f8c8d")
label_tempo.pack(pady=5)

janela.mainloop()
