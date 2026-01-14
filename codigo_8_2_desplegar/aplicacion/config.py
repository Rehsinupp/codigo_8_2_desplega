import os

SECRET_KEY = 'A0Zr98j/3yX R~XHH!jmN]LWX/,?RT'
PWD = os.path.abspath(os.curdir)

DEBUG = True # En despliegue esto pasa a FALSE
#SQLALCHEMY_DATABASE_URI = 'sqlite:///{}/dbase.db'.format(PWD)
SQLALCHEMY_TRACK_MODIFICATIONS = False

# Ejemplo basico de postgresql
# Comparalo con ejemplo de Mysql
SQLALCHEMY_DATABASE_URI= 'postgresql+psycopg2://usuario:esQ0VPJObXAu7rNS97hiBjnn6xgVi8Jq@dpg-d5fm7h5actks739nsqi0-a.virginia-postgres.render.com/tienda_8ins'
#SQLALCHEMY_TRACK_MODIFICATIONS=False
