import requests
import json

BASE_URL = "https://reqres.in/api"
HEADERS = {
    "Content-Type": "application/json",
    "x-api-key": "reqres-free-v1"
}


def crear_dispositivo(nombre, trabajo):
    data = {"name": nombre, "job": trabajo}
    response = requests.post(f"{BASE_URL}/users", headers=HEADERS, data=json.dumps(data))
    return response

def listar_dispositivos():
    response = requests.get(f"{BASE_URL}/users", headers=HEADERS)
    return response


def actualizar_dispositivo(user_id, nombre, trabajo):
    data = {"name": nombre, "job": trabajo}
    response = requests.put(f"{BASE_URL}/users/{user_id}", headers=HEADERS, data=json.dumps(data))
    return response


def eliminar_dispositivo(user_id):
    response = requests.delete(f"{BASE_URL}/users/{user_id}", headers=HEADERS)
    return response


if __name__ == "__main__":

    r = crear_dispositivo("Router1", "Networking")
    print("POST:", r.status_code, r.json())


    r = listar_dispositivos()
    print("GET:", r.status_code, r.json())


    r = actualizar_dispositivo(2, "Router1-Update", "Infraestructura")
    print("PUT:", r.status_code, r.json())


    r = eliminar_dispositivo(2)
    print("DELETE:", r.status_code)
