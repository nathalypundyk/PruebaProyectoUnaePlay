# game_constants.py
# mas facil de editar despues jiji


# Piedra, Papel o Tijera (rps)
RPS_ROUNDS = 3
RPS_WIN = 20
RPS_DRAW = 5
RPS_LOSS = 0


# Adivinar el número (guess)
GUESS_ATTEMPTS = 6
GUESS_WIN = 100


def GUESS_BONUS(attempts: int) -> int:
	"""
	Bonus por eficiencia: (10 - attempts) * 2
	attempts: cantidad de intentos usados.
	"""
	return max(0, (10 - attempts) * 2)