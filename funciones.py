import random

def registrar_usuarios(numero_usuarios):
    usuarios=[]
    for _ in range(numero_usuarios):
        usuario={
            "nombre":input("😁ingrese nombre: "),
            "correo":input("📧ingrese correo: "),
            "contraseña":input("🛅ingrese contraseña: ")
        }
        usuarios.append(usuario)
    return usuarios
       
def registrar_medidas(numero_medidas):
    medidas=[]
    for _ in range(numero_medidas):
        medida=random.randint(1,450)
        medidas.append(medida)
    return medidas
    
def promediar_medidas(medidas):
    promedio=sum(medidas)/len(medidas)
    return promedio
    
def clasificar_promedio(promedio):
    if promedio>0 and promedio<=250:
        return "operando a media carga"
    elif promedio >250 and promedio<=450:
        return "operando normalmente"
    elif promedio >450:
        return "Alarma, apagar turbina ☠️"
    else:
        return "Medida invalida"