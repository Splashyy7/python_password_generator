# Gerador de Senhas Seguras

Este é um gerador de senhas seguras construído com **Python** e `tkinter`. Ele permite criar senhas fortes e aleatórias com base em critérios personalizáveis, como comprimento e inclusão de diferentes tipos de caracteres.

---

## Funcionalidades

* **Comprimento Personalizável**: Defina o tamanho da sua senha (mínimo de 8 caracteres).
* **Seleção de Caracteres**: Escolha se deseja incluir letras maiúsculas, números e símbolos na sua senha.
* **Segurança Criptográfica**: Utiliza o módulo `secrets` do Python para gerar senhas criptograficamente fortes e seguras, garantindo que sejam imprevisíveis.
* **Copiar para a Área de Transferência**: Um botão de "Copiar" envia a senha gerada diretamente para a área de transferência, facilitando o uso.

---

## Como Usar

A interface gráfica é intuitiva. Basta abrir o arquivo e usar as opções da janela para gerar sua senha.

1.  **Comprimento da Senha**: Digite o número de caracteres desejado.
2.  **Opções de Caracteres**: Marque as caixas para incluir letras maiúsculas, números e símbolos.
3.  **Gerar Senha**: Clique neste botão para criar uma nova senha com base nas suas escolhas. A senha gerada aparecerá no campo de texto abaixo.
4.  **Copiar**: Clique neste botão para copiar a senha para a sua área de transferência.

---

## Estrutura do Código

O código está organizado em funções claras para facilitar a leitura e manutenção:

* `gerar_senha()`: Lógica principal para gerar a senha. Ela garante a inclusão de pelo menos um caractere de cada tipo selecionado e embaralha a senha para aumentar a aleatoriedade.
* `handle_gerar_senha()`: Gerencia a interação da interface, validando o tamanho da senha e exibindo o resultado.
* `copiar_senha()`: Lida com a funcionalidade de copiar a senha para a área de transferência.

---