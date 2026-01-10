# filepath: app/auth/routes.py
from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash
from ..models import User
from .. import db

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    # Implementazione del login
    pass

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    # Implementazione della registrazione
    pass
