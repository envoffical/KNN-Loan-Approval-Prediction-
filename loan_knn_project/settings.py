from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY='demo'
DEBUG=True
ALLOWED_HOSTS=[]
INSTALLED_APPS=['django.contrib.staticfiles','loanapp']
MIDDLEWARE=[]
ROOT_URLCONF='loan_knn_project.urls'
TEMPLATES=[{'BACKEND':'django.template.backends.django.DjangoTemplates',
'DIRS':[BASE_DIR/'loanapp'/'templates'],'APP_DIRS':True,'OPTIONS':{}}]
WSGI_APPLICATION='loan_knn_project.wsgi.application'
DATABASES={'default':{'ENGINE':'django.db.backends.sqlite3','NAME':BASE_DIR/'db.sqlite3'}}
STATIC_URL='/static/'
