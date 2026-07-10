# Snake (Jogo da Cobrinha) - Pygame

Este repositório contém a implementação do clássico jogo **Snake (Cobrinha)** desenvolvido em Python utilizando a biblioteca **Pygame**.

---

## 🎮 Como Jogar

O objetivo do jogo é comer a comida vermelha para crescer, evitando colidir com o próprio corpo. Se você colidir com o corpo, o jogo termina, e você poderá reiniciar pressionando a tecla **Espaço**.

Se a cobrinha sair pelos limites da tela, ela reaparecerá no lado oposto (estilo Pac-Man).

### Controles
* **Setas do Teclado**: Controlam a direção da cobrinha (Cima, Baixo, Esquerda, Direita). 
  * *Observação: Não é permitido voltar no sentido oposto diretamente (ex: ir para a esquerda quando estiver indo para a direita).*
* **Espaço**: Reinicia o jogo após o Game Over.

---

## 🛠️ Instalação e Execução

Este projeto utiliza o **Poetry** para gerenciar as dependências de forma local e isolada.

### Passo 1: Instalar as dependências
Certifique-se de ter o Python 3 e o Poetry instalados. Na pasta do projeto, execute:
```bash
poetry install
```

### Passo 2: Executar o jogo
Com as dependências instaladas na virtualenv local, execute:
```bash
poetry run python snake.py
```
