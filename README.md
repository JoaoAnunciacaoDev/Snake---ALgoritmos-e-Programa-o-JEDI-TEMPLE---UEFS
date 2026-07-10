# Snake (Jogo da Cobrinha) - Pygame

Este repositório contém a implementação do clássico jogo **Snake (Cobrinha)** desenvolvido em Python utilizando a biblioteca **Pygame**, além de incluir o protótipo inicial do projeto.

---

## 🎮 Projetos Inclusos

### 1. Jogo Principal (`snake.py`)
A versão completa do clássico jogo da cobrinha. O objetivo é comer a comida vermelha para crescer, evitando colidir com o próprio corpo (ou sair da tela, dependendo das regras clássicas).

#### Controles
* **Setas do Teclado**: Controlam a direção da cobrinha (Cima, Baixo, Esquerda, Direita).

#### Como Executar:
Se você estiver utilizando o **Poetry**, execute:
```bash
poetry run python snake.py
```

Caso contrário, execute normalmente:
```bash
python snake.py
```

### 2. Versão Beta: Catch The Red (`beta_catch_the_red/`)
Este é o protótipo inicial (beta) que deu origem ao jogo da cobrinha. Nele, você controla um quadrado branco e deve "capturar" o quadrado vermelho gerado aleatoriamente pela tela para acumular pontos. Não há cauda ou crescimento neste modo de teste, focando apenas na movimentação e colisão básica.

#### Controles
* **W, A, S, D**: Movem o quadrado branco pela tela.

#### Como Executar:
Se você estiver utilizando o **Poetry**, execute:
```bash
poetry run python beta_catch_the_red/CatchTheRed.py
```

Caso contrário, acesse a pasta da versão beta e execute:
```bash
cd beta_catch_the_red
python CatchTheRed.py
```

#### 🎵 Recursos de Som (Beta)
O protótipo possui suporte a música de fundo (`Saria.mp3`), desativada por padrão. Para reativar, abra `CatchTheRed.py` e descomente as linhas 8 e 9.

---

## 🛠️ Requisitos e Instalação

### Usando o Poetry (Recomendado)
Para instalar as dependências localmente em uma virtualenv isolada, execute na pasta do projeto:
```bash
poetry install
```

### Usando Pip (Global)
Caso prefira instalar globalmente no seu sistema:
```bash
pip install pygame
```
