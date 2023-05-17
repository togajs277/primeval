# docker-django-postgre

### Local environment
- docker 20.10
- docker-compose 1.27.4
- git 2.25

### Environment to create
- Python 3.9.10
- PostgreSQL 14.2
- nginx 1.20.1

### Service construction
```
$ docker-compose build
```

### Creating and launching a container
```
$ docker-compose up
```

### Connect to the app's container
```
$ docker-compose exec app bash
```

### Django installation command
```
$ docker-compose exec app django-admin.py startproject app .
```
