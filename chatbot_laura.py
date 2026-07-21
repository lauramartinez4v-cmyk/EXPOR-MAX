#requisitos Interfase Anaconda libreria OPENAI #licencia activa para el API OPENAI

import os
import openai

print("OpenAI instalado correctamente")


def cargar_clave():
    try:
        with open("clave_api.txt", encoding="utf-8") as archivo:
            api_key = archivo.readline().strip()
    except FileNotFoundError:
        api_key = ""

    if not api_key:
        raise ValueError("No se encontró una clave válida en clave_api.txt")

    return api_key


try:
    openai.api_key = cargar_clave()
except ValueError as exc:
    print(f"Error: {exc}")
    raise SystemExit(1)

with open("productos_Tienda Deportiva.csv", encoding="utf-8") as archivo:
    producto_csv = archivo.read()

with open("reglas.txt", encoding="utf-8") as archivo:
    reglas = archivo.read()

# Creamos la memoria temporal
contexto = [{"role": "system", "content": f"{reglas}\n{producto_csv}"}]


# enviamos mensaje al modelo
def enviar_mensajes(messages, model="gpt-4", temperature=0):
    response = openai.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
    )
    return response.choices[0].message.content


# leemos el mensaje + agregamos al contexto | enviamos el contexto | + agregar respuesta al contexto
def recargar_mensajes(charla):
    contexto.append({"role": "user", "content": charla})
    response = enviar_mensajes(contexto, temperature=0.7)
    contexto.append({"role": "assistant", "content": response})
    print()
    print(response)


def main():
    while True:
        print()
        mensaje = input("Por favor, ingresa un mensaje (o 'exit' para salir): ")

        if mensaje.lower() == "exit":
            break

        recargar_mensajes(mensaje)


if __name__ == "__main__":
    main()
