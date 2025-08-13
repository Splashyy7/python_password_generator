# Gerador de Senhas Seguras

Este é um gerador de senhas seguras construído com **Python** e `tkinter`. Ele permite criar senhas fortes e aleatórias com base em critérios personalizáveis, como comprimento e inclusão de diferentes tipos de caracteres, oferecendo feedback visual sobre a segurança da senha gerada.

---

## ✨ Funcionalidades (v1.1)

* **Indicador de Força da Senha**: Após gerar uma senha, a aplicação exibe um indicador visual (`Fraca`, `Média`, `Forte`, `Muito Forte`) com cores, permitindo que você avalie rapidamente a complexidade da senha criada.
* **Controle Duplo de Comprimento**: Defina o tamanho da sua senha usando um **slider** interativo ou digitando o valor diretamente no campo de texto. Ambos os controles são sincronizados.
* **Seleção de Caracteres**: Escolha se deseja incluir letras maiúsculas, números e símbolos na sua senha.
* **Segurança Criptográfica**: Utiliza o módulo `secrets` do Python para gerar senhas criptograficamente fortes e seguras, garantindo que sejam imprevisíveis.
* **Copiar para a Área de Transferência**: Um botão de "Copiar" envia a senha gerada diretamente para a área de transferência, facilitando o uso.

---

## 🚀 Como Usar

A interface gráfica é intuitiva. Basta abrir o executável e usar as opções da janela para gerar sua senha.

1.  **Comprimento da Senha**: Use o slider ou digite o número de caracteres desejado (mínimo 8, máximo 64).
2.  **Opções de Caracteres**: Marque as caixas para incluir letras maiúsculas, números e símbolos.
3.  **Gerar Senha**: Clique neste botão para criar uma nova senha.
4.  **Avaliar e Copiar**: A senha gerada aparecerá no campo de texto, e sua força será exibida logo acima. Se gostar, clique em "Copiar".

---

## 🔧 Estrutura do Código

O código está organizado em funções claras para facilitar a leitura e manutenção:

* `avaliar_forca_senha()`: Analisa uma senha com base no comprimento e na variedade de caracteres, retornando um nível de força e uma cor para a interface.
* `gerar_senha()`: Lógica principal para gerar a senha. Garante a inclusão de pelo menos um caractere de cada tipo selecionado e embaralha a senha para aumentar a aleatoriedade.
* `handle_gerar_senha()`: Gerencia a interação da interface, validando o tamanho da senha, chamando a geração e atualizando o indicador de força.
* `copiar_senha()`: Lida com a funcionalidade de copiar a senha para a área de transferência.
* `on_slider_move()`: Função auxiliar que sincroniza o campo de texto com o slider.