import os
from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'uma-chave-muito-secreta'
    # ⚠️ REMOVA todas as outras opções e use APENAS esta:
    SQLALCHEMY_DATABASE_URI = f'sqlite:///{os.path.join(basedir, "todo_app.db")}'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevelopmentConfig(Config):
    DEBUG = True
    # ⚠️ Use o MESMO banco para desenvolvimento
    SQLALCHEMY_DATABASE_URI = f'sqlite:///{os.path.join(basedir, "todo_app.db")}'

config = {
    'development': DevelopmentConfig,
    'default': DevelopmentConfig
}