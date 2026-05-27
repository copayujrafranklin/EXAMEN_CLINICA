import os

class Config:
    SECRET_KEY = 'clave-secreta-para-medicontrol'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///clinica.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False