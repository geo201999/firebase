import firebase_admin
from firebase_admin import credentials, db




def main():
    cred = credentials.Certificate("C:/Users/002781659/Documents/AI/CursoAI/Nalakalu/FirebaseExample/credentials.json")
    firebase_admin.initialize_app(cred, {
        'databaseURL': 'https://nalakalu-119d3-default-rtdb.firebaseio.com/'
    })


    ref = db.reference('usuarios')


    nuevo_usuario = {
        'nombre': 'Carlos Pérez',
        'email': 'carlos@example.com',
        'activo': True
    }
    
    ref.push(nuevo_usuario)
    
    
    usuarios = ref.get()
    print("Usuarios actuales:")
    print(usuarios)
    
    
if __name__ == "__main__":
    main()
