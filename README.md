# Number Guessing Game

A number guessing game in Python, built to practice programming logic.

The program picks a number from 1 to 100 and the player has 7 attempts. After each wrong guess, the game says whether the secret number is higher or lower and how many attempts are left. If the player types something that is not a number, the game asks again instead of crashing.

## How to run

```bash
python number_guessing_game.py
```

## What was practiced

- `for` with `range` to control the attempts
- `try`/`except` for invalid input handling
- `continue` and `break` for loop control
- `for`/`else` to detect when the attempts run out
- f-strings for the game messages

---

## Em português

Jogo de adivinhação em Python, feito para praticar lógica de programação. O programa sorteia um número de 1 a 100 e o jogador tem 7 tentativas, com dicas de maior ou menor a cada erro e tratamento de entrada inválida sem quebrar o jogo.

Para rodar, basta ter o Python 3 instalado e executar `python number_guessing_game.py`.
