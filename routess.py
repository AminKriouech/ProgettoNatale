from flask import Blueprint, render_template, request, redirect, url_for
from ..models import Game
from .. import db

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    # Mostra la lista dei giochi
    pass

@main_bp.route('/add', methods=['GET', 'POST'])
def add_game():
    # Aggiungi un nuovo gioco
    pass
