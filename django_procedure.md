## Create Project primeval
at project directory, it will create mysite directory
```
$ django-admin startproject primeval

- primeval
  - primeval ->where setting reside
  - manage.py
  - db.sqlite3
```

## Create App core
```
$ cd mysite
$ python manage.py startapp core
```

## Register core
```
mysite.settings.py

# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'core',
]

```

## Development web server 
```
$ python manage.py runserver
$ python manage.py runserver 8080
$ python manage.py runserver 0:8000
```

## Creating Polls app
```
$ python manage.py startapp polls
```