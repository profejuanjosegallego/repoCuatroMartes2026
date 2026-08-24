import random

def registerUsers(usersNumber):
    users = []
    for _ in range(usersNumber):
        user = {
            'name': input('Ingrese el nombre: '),
            'email': input('Ingrese el correo: '),
            'password': input('Ingrese la contraseña: ')
        }
        users.append(user)
    return users

def recordMeasurements(measuresNumber):
    measures = []
    for _ in range(measuresNumber):
        measure = random.randint(1, 450)
        measures.append(measure)
    return measures

def averageMeasurements(measures):
    average = sum(measures) / len(measures)
    return average

def classifyAverage(average):
    if average > 0 and average <= 250:
        return 'Operando a media carga'
    elif average > 250 and average <= 450:
        return 'Operando normalmente'
    elif average > 450:
        return 'Alarma, apagar turbina'
    else:
        return 'Medida inválida'