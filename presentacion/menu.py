from auxiliares import urls,nombre_app,menu,menu_principal_app


RECURSOS = {
    "1": ("posts", urls.url_posts),
    "2": ("comments", urls.url_comments),
    "3": ("albums", urls.url_albums),
    "4": ("photos", urls.url_photos),
    "5": ("todos", urls.url_todos),
    "6": ("users", urls.url_users),
}

OPERACIONES = {
    "1": "GET - listar todos",
    "2": "GET - consultar por ID",
    "3": "POST - crear",
    "4": "PUT - reemplazar por ID",
    "5": "DELETE - eliminar por ID",
}


def obtener_todos(url: str) -> None:
    """Obtener, mostrar en PrettyTable y ofrecer guardar sin duplicados."""
    raise NotImplementedError("Completa la solicitud GET para listar recursos.")


def obtener_por_id(url: str, id_recurso: int) -> None:
    """Obtener un recurso por su ID y mostrarlo."""
    raise NotImplementedError("Completa la solicitud GET por ID.")


def crear_recurso(url: str) -> None:
    """Enviar una solicitud POST para crear un recurso."""
    raise NotImplementedError("Completa la solicitud POST.")


def actualizar_recurso(url: str, id_recurso: int) -> None:
    """Enviar una solicitud PUT para reemplazar un recurso por su ID."""
    raise NotImplementedError("Completa la solicitud PUT.")


def eliminar_recurso(url: str, id_recurso: int) -> None:
    """Enviar una solicitud DELETE para eliminar un recurso por su ID."""
    raise NotImplementedError("Completa la solicitud DELETE.")


def _solicitar_id() -> int:
    while True:
        entrada = input("ID del recurso: ").strip()
        try:
            id_recurso = int(entrada)
        except ValueError:
            print("Ingresa un ID numérico.")
            continue

        if id_recurso > 0:
            return id_recurso

        print("El ID debe ser mayor que cero.")


def menu_principal() -> None:
    while True:
        print(f"\n{nombre_app} - {menu_principal_app}")
        print("=" * (len(nombre_app) + len(menu_principal_app) + 3))
        for opcion, (recurso, _) in RECURSOS.items():
            print(f"[{opcion}] - {recurso}")
        print("[0] - Salir")

        opcion_recurso = input(f"\nSelecciona un recurso [0-{len(RECURSOS)}]: ").strip()
        if opcion_recurso == "0":
            print("Hasta luego.")
            return

        recurso_seleccionado = RECURSOS.get(opcion_recurso)
        if recurso_seleccionado is None:
            print("Opción de recurso no válida.")
            continue

        recurso, url = recurso_seleccionado
        print(f"\n--- {menu} {recurso} ---")
        for opcion, operacion in OPERACIONES.items():
            print(f"{opcion}. {operacion}")
        print("0. Volver")

        opcion_operacion = input("\nSelecciona una operación: ").strip()
        if opcion_operacion == "0":
            continue
        if opcion_operacion not in OPERACIONES:
            print("Opción de operación no válida.")
            continue

        if opcion_operacion == "1":
            obtener_todos(url)
        elif opcion_operacion == "2":
            obtener_por_id(url, _solicitar_id())
        elif opcion_operacion == "3":
            crear_recurso(url)
        elif opcion_operacion == "4":
            actualizar_recurso(url, _solicitar_id())
        elif opcion_operacion == "5":
            eliminar_recurso(url, _solicitar_id())