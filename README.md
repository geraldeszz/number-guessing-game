# Number Guessing Game

Jogo de adivinhação em Python, feito para praticar lógica de programação.

O programa sorteia um número de 1 a 100 e o jogador tem 7 tentativas. A cada erro, o jogo diz se o número sorteado é maior ou menor que o chute e quantas chances restam. Se o jogador digitar algo que não é número, o jogo pede de novo sem quebrar.

## Como rodar

```bash
python number_guessing_game.py
```

## O que foi praticado

- `for` com `range` para controlar as tentativas
- `try`/`except` para tratar entrada inválida
- `continue` e `break` para controlar o laço
- `else` do `for` para detectar quando as tentativas acabam
- f-strings para as mensagens do jogo

---

A number guessing game in Python, built to practice programming logic. The program picks a number from 1 to 100 and the player has 7 attempts, with higher/lower hints after each guess and graceful handling of invalid input.
