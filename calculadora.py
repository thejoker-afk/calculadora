import tkinter as tk

def calculadora():
    print("-----------------------------------")
    print(" ¡Bienvenido a tu calculadora en Python!")
    print("-----------------------------------\n")
    
    continuar = True
    
    while continuar:
        try:
            entrada1 = input("Introduce el primer número: ")
            entrada2 = input("Introduce el segundo número: ")
            num1 = float(entrada1)
            num2 = float(entrada2)
        except ValueError:
            print("❌ Error: Por favor, introduce un número válido.\n")
            continue

        print("\n¿Qué operación deseas realizar?")
        print("+ : Sumar")
        print("- : Restar")
        print("* : Multiplicar")
        print("/ : Dividir")
        opcion = input("Tu elección: ")

        print("\n-----------------------------------")
        
        if opcion == "+":
            txt1 = str(int(num1)) if num1.is_integer() else str(num1)
            txt2 = str(int(num2)) if num2.is_integer() else str(num2)
            print(f"Resultado: {txt1} + {txt2} = {txt1 + txt2}")
        elif opcion == "-":
            print(f"Resultado: {num1} - {num2} = {num1 - num2}")
        elif opcion == "*":
            print(f"Resultado: {num1} * {num2} = {num1 * num2}")
        elif opcion == "/":
            if num2 != 0:
                print(f"Resultado: {num1} / {num2} = {num1 / num2}")
            else:
                print("❌ Error: No se puede dividir entre cero.")
        else:
            print("⚠ Opción no válida.")
            
        print("-----------------------------------\n")

        respuesta = input("¿Deseas hacer otra operación? (s/n): ").lower()
        if respuesta != "s":
            continuar = False
            print("\n¡Gracias por usar la calculadora! ¡Hasta pronto! 👋")


def click_boton(valor):
    pantalla.insert(tk.END, valor)

def borrar():
    pantalla.delete(0, tk.END)

def calcular():
    try:
        texto_pantalla = pantalla.get()
        if "+" in texto_pantalla:
            partes = texto_pantalla.split("+")
            resultado = "".join(partes)
            borrar()
            pantalla.insert(0, resultado)
        else:
            resultado = eval(texto_pantalla)
            borrar()
            pantalla.insert(0, str(resultado))
    except Exception:
        borrar()
        pantalla.insert(0, "Error")

# ==========================================
#  🎨 PALETA DE COLORES (Cámbialos a tu gusto)
# ==========================================
COLOR_FONDO = "#1E1E24"        # Fondo de la ventana (Negro azulado)
COLOR_PANTALLA = "#2A2B3D"     # Fondo de la pantalla
COLOR_TEXTO_PAN = "#FFFFFF"    # Texto de la pantalla
COLOR_NUMEROS = "#3E405B"      # Botones del 0 al 9
COLOR_OPERADORES = "#FF9F1C"   # Botones +, -, *, / (Naranja llamativo)
COLOR_BORRAR = "#E71D36"       # Botón C (Rojo)
COLOR_IGUAL = "#2EC4B6"        # Botón = (Turquesa)
COLOR_CLICK = "#5C5E7F"        # Color cuando presionas un número

# Configuración de la ventana principal
ventana = tk.Tk()
ventana.title("Calculadora Pro")
ventana.geometry("340x460")    # Un poco más ancha para que respire el diseño
ventana.configure(bg=COLOR_FONDO)

# Pantalla de texto estilizada
pantalla = tk.Entry(
    ventana, 
    font=("Segoe UI", 24),    # Fuente moderna y más grande
    justify="right", 
    bd=0,                      # Sin bordes interiores feos
    bg=COLOR_PANTALLA, 
    fg=COLOR_TEXTO_PAN,
    highlightthickness=2,      # Un borde exterior muy fino
    highlightbackground=COLOR_FONDO,
    highlightcolor=COLOR_IGUAL
)
# Añadimos margen alrededor de la pantalla para que no toque los bordes
pantalla.pack(fill=tk.BOTH, ipady=18, padx=15, pady=20)

# Diseño de los botones
botones = [
    ('7', '8', '9', '/'),
    ('4', '5', '6', '*'),
    ('1', '2', '3', '-'),
    ('C', '0', '=', '+')
]

# Crear y acomodar los botones de forma estética
for fila in botones:
    frame_fila = tk.Frame(ventana, bg=COLOR_FONDO)
    frame_fila.pack(expand=True, fill="both", padx=10) # Margen lateral en las filas
    for caracter in fila:
        # Asignar colores según el tipo de botón
        if caracter == "=":
            accion = calcular
            color_btn = COLOR_IGUAL
            color_txt = "white"
            color_act = "#25A196"
        elif caracter == "C":
            accion = borrar
            color_btn = COLOR_BORRAR
            color_txt = "white"
            color_act = "#C6182E"
        elif caracter in ["+", "-", "*", "/"]:
            accion = lambda x=caracter: click_boton(x)
            color_btn = COLOR_OPERADORES
            color_txt = "white"
            color_act = "#E08A13"
        else:
            accion = lambda x=caracter: click_boton(x)
            color_btn = COLOR_NUMEROS
            color_txt = "white"
            color_act = COLOR_CLICK

        # Crear el botón físico estilizado
        btn = tk.Button(
            frame_fila, 
            text=caracter, 
            font=("Segoe UI", 16, "bold"), # Texto en negrita y limpio
            bg=color_btn, 
            fg=color_txt, 
            relief="flat",                # Botón completamente plano
            activebackground=color_act,   # Efecto visual al hacer clic
            activeforeground="white",
            cursor="hand2",               # El cursor cambia a mano
            command=accion
        )
        # Añadimos un pequeño espacio (pady/padx) entre botón y botón para el efecto rejilla
        btn.pack(side=tk.LEFT, expand=True, fill="both", padx=4, pady=4)

ventana.mainloop()
calculadora()