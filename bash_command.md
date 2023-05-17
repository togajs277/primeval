## Start a project
```
django-admin startproject myproject
```

## Delete migrations  
Execute from project base directory. Delete all files, except __init__.py, inside folder named *migrations*:

```
project_dir$> find . -path "*/migrations/*.py" -not -name "__init__.py" -delete  

project_dir$> find . -path "*/migrations/*.pyc" -delete
```  
