gamevault/
├── app/
│   ├── __init__.py          # Application Factory
│   ├── auth/
│   │   ├── __init__.py      # Blueprint per autenticazione
│   │   ├── routes.py        # Rotte per login/registrazione
│   │   ├── forms.py         # Form per login/registrazione
│   ├── main/
│   │   ├── __init__.py      # Blueprint per funzionalità principali
│   │   ├── routes.py        # Rotte per CRUD giochi
│   │   ├── templates/       # Template HTML per il frontend
│   ├── models.py            # Modelli del database
│   ├── repositories/        # Repository Pattern per accesso ai dati
│   │   ├── __init__.py
│   │   ├── game_repository.py
│   │   ├── user_repository.py
├── migrations/              # Gestione migrazioni database
├── tests/                   # Test unitari
├── config.py                # Configurazione dell'app
├── run.py                   # File per avviare l'app
├── requirements.txt         # Dipendenze del progetto
└── README.md                # Documentazione del progetto
