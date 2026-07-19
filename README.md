# AutoTyper Python

Uma automação desenvolvida em Python para digitar automaticamente qualquer texto em outro programa, simulando uma digitação caractere por caractere.

## Funcionalidades

* Digita qualquer texto automaticamente.
* Contagem regressiva antes de iniciar.
* Velocidade de digitação configurada no código.
* Mede o tempo total de execução.
* Utiliza a área de transferência para reduzir erros de digitação.

## Tecnologias utilizadas

* Python 3
* PyAutoGUI
* Pyperclip

## Como utilizar

1. Clone este repositório.
2. Instale as dependências:

```bash
pip install pyautogui pyperclip
```

3. Execute o programa:

```bash
python main.py
```

4. Cole o texto desejado.
5. Aguarde a contagem regressiva.
6. Clique no local onde o texto deverá ser digitado e espere a automação começar.

## Observações

* Não utilize o teclado ou o mouse durante a execução da automação.
* A velocidade de digitação pode ser alterada modificando o valor do `time.sleep()` no código.

## Autor

Desenvolvido por Rafael Tusset durante seus estudos de Python.
