import flet as ft

CORREO_CORRECTO = "usuario@correo.com"
CONTRASENA_CORRECTA = "contraseña123"

def main(page: ft.Page):
    page.title = "Inicio de Sesión"
    page.bgcolor = "green"

    # Centrar todo
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    correo = ft.TextField(label="Correo Electrónico", width=300)
    contraseña = ft.TextField(label="Contraseña", password=True, width=300)
    mensaje = ft.Text("", size=18)

    def iniciar_sesion(e):
        if correo.value == CORREO_CORRECTO and contraseña.value == CONTRASENA_CORRECTA:
            nombre_usuario = correo.value.split("@")[0]
            mensaje.value = f"¡Bienvenido {nombre_usuario}!"
            mensaje.color = "white"
        else:
            mensaje.value = "Correo o contraseña incorrectos"
            mensaje.color = "red"

        page.update()

    def recuperar_contraseña(e):
        mensaje.value = "Recuperación de contraseña solicitada"
        mensaje.color = "yellow"
        page.update()

    imagen = ft.Image(
        src="https://cdn-icons-png.flaticon.com/512/5087/5087579.png",
        width=120,
        height=120,
        fit="contain"   # 🔹 solución al error
    )

    boton = ft.ElevatedButton("Iniciar sesión", width=300, on_click=iniciar_sesion)
    enlace = ft.TextButton("¿Olvidaste tu contraseña?", on_click=recuperar_contraseña)

    formulario = ft.Column(
        [
            imagen,
            ft.Text("Inicio de Sesión", size=28, weight="bold", color="white"),
            correo,
            contraseña,
            boton,
            mensaje,
            enlace,
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=15,
    )

    page.add(formulario)

ft.app(target=main)
