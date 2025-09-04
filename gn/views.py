import random
from django.shortcuts import render, redirect
from game_constants import GUESS_ATTEMPTS, GUESS_WIN, GUESS_BONUS


# Complejidad: O(n) con n = intentos. Con intento máximo fijo (6), en práctica O(1).

def _init_session(request):
    request.session.setdefault('gn_number', random.randint(1, 100))
    request.session.setdefault('gn_attempts', 0)
    request.session.setdefault('gn_last_hint', '')

def reset(request):
    for key in ['gn_number', 'gn_attempts', 'gn_last_hint']:
        request.session.pop(key, None)
    return redirect('gn:play')


def play(request):
    _init_session(request)
    message = ''
    points = 0
    finished = False
    guess = None

    if request.method == 'POST':
        try:
            guess = int(request.POST.get('guess', ''))
        except ValueError:
            guess = None


    secret = request.session['gn_number']
    if guess is not None:
        request.session['gn_attempts'] += 1


    if guess == secret:
        attempts = request.session['gn_attempts']
        points = GUESS_WIN + GUESS_BONUS(attempts)
        message = f"¡Correcto! Era {secret}. Intentos usados: {attempts}."
        finished = True
    elif guess is not None and guess < secret:
        request.session['gn_last_hint'] = 'El número es más grande.'
    elif guess is not None and guess > secret:
        request.session['gn_last_hint'] = 'El número es más chico.'


    # Se acabaron los intentos
    if request.session['gn_attempts'] >= GUESS_ATTEMPTS and not finished:
        message = f"Se acabaron los intentos. El número era {secret}."
        finished = True

    if request.method == 'POST' and guess is None:
        request.session['gn_last_hint'] = 'Ingresá un número válido.'


    # Reiniciar para nueva partida en el próximo reset


    context = {
        'attempts': request.session['gn_attempts'],
        'attempts_max': GUESS_ATTEMPTS,
        'hint': request.session['gn_last_hint'],
        'message': message,
        'points': points,
        'finished': finished,
    }


    return render(request, 'guessnumber/play.html', context)