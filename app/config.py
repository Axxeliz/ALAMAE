import os

class Config:
    #Configuración base de Flask y SQLAlchemy.
    SQLALCHEMY_DATABASE_URI = 'sqlite:///faigothy.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.environ.get('SECRET_KEY', 'clave-secreta')
