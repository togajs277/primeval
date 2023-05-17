from core.models import Bidang_K3, Lhpp, Company, Equipment, Riksa, Suket
import csv, sqlite3


def run():
    '''
    execute at command promt:
    py manage.py runscript load_data
    '''

    # define a list consisting of all models
    # iterate on list items 
    modelnames = ['Bidang_K3', 'Lhpp', 'Company', 'Equipment', 'Riksa', 'Suket']
    for x in modelnames:
        modelname = x.lower()
        with open('data/'+modelname+'.csv') as file:
            reader = csv.reader(file)
            next(reader)  # Advance past the header

            modelname+'.objects.all().delete()'

            for row in reader:
                print(row)

                x_model = x+'.objects.get_or_create(name=row[-1])'

                #film = Film(title=row[0],
                #            length=row[1],
                #            year=row[2],
                #            genre=genre)
                x_model.save()
    