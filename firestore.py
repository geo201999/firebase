import firebase_admin
from firebase_admin import credentials, firestore

def main():
    
    # db connection
    cred = credentials.Certificate("C:/Users/002781659/Documents/AI/CursoAI/Nalakalu/FirebaseExample/credentials.json")
    firebase_admin.initialize_app(cred)
    db = firestore.client()
    
    #call collection
    procesos_ref = db.collection("Procesos Nalakalu")

    #add in my collection
    nuevo_proceso = {
    "Name": "Proceso de Evaluación Técnica",
    "KB": "KB-02",
    "Description": "Proceso para evaluar las habilidades técnicas de un candidato.",
    "Pasos_del_Proceso": "1. Prueba técnica escrita 2. Evaluación práctica 3. Revisión de resultados 4. Entrevista final"
    }
    
    doc_ref = procesos_ref.add(nuevo_proceso)
    
    #GET from database limit 100
    docs = procesos_ref.limit(100).stream()
    for doc in docs:
        data = doc.to_dict()
        print (data)



if __name__ == "__main__":
    main()
