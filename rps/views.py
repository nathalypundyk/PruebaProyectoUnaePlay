from urllib import request
from django.shortcuts import render

# Create your views here.
import random
from django.shortcuts import render, redirect
from game_constants import RPS_ROUNDS, RPS_WIN, RPS_DRAW, RPS_LOSS

CHOICES = ["rock", "paper", "scissors"]

# Complejidad: O(1) por ronda (comparaciones constantes).


def _init_session(request):
	request.session.setdefault('rps_round', 0)
	request.session.setdefault('rps_player_score', 0)
	request.session.setdefault('rps_cpu_score', 0)




def reset(request):
	for key in ['rps_round', 'rps_player_score', 'rps_cpu_score']:
		request.session.pop(key, None)
	return redirect('rps:play')




def play(request):
	_init_session(request)

	context = {
		'round': request.session['rps_round'],
		'player_score': request.session['rps_player_score'],
		'cpu_score': request.session['rps_cpu_score'],
		'rounds_total': RPS_ROUNDS,
		'finished': False,
		'last_result': None,
		'player_choice': None,
		'cpu_choice': None,
	}

	if request.method == 'POST' and request.session['rps_round'] < RPS_ROUNDS:
		player_choice = request.POST.get('choice')
		if player_choice not in CHOICES:
			return redirect('rps:play')

		cpu_choice = random.choice(CHOICES)
		context['player_choice'] = player_choice
		context['cpu_choice'] = cpu_choice

		if player_choice == cpu_choice:
			context['last_result'] = 'Empate'
			request.session['rps_player_score'] += RPS_DRAW
			request.session['rps_cpu_score'] += RPS_DRAW
		elif (
			(player_choice == 'rock' and cpu_choice == 'scissors') or
			(player_choice == 'scissors' and cpu_choice == 'paper') or
			(player_choice == 'paper' and cpu_choice == 'rock')
		):
			context['last_result'] = 'Ganaste'
			request.session['rps_player_score'] += RPS_WIN
		else:
			context['last_result'] = 'Perdiste'
			request.session['rps_cpu_score'] += RPS_LOSS # 0

		request.session['rps_round'] += 1
		context['round'] = request.session['rps_round']
		context['player_score'] = request.session['rps_player_score']
		context['cpu_score'] = request.session['rps_cpu_score']

	# ¿Terminó el match?
	if request.session['rps_round'] >= RPS_ROUNDS:
		context['finished'] = True

	return render(request, 'rps/play.html', context)