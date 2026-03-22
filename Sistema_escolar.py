import json
import os

ARCHIVO_DATOS = "datos_escolares.json"

def cargar_datos():
    if os.path.exists(ARCHIVO_DATOS):
        with open(ARCHIVO_DATOS, 'r', encoding='utf-8') as file:
            return json.load(file)
    return {"alumnos": {}, "docentes": {}}

def guardar_datos(datos):
    with open(ARCHIVO_DATOS, 'w', encoding='utf-8') as file:
        json.dump(datos, file, indent=4, ensure_ascii=False)

def mostrar_mensaje_promedio(promedio):
    """Muestra el mensaje según el promedio"""
    if promedio > 60:
        print("APROBADO 🎉🎉")
    elif promedio == 60:
        print("Calificacion baja aprobatoria 🙀😮")
    elif promedio < 60:
        print("Reprobado recursa año 😢🥀")

# Al inicio del programa
datos_escolares = cargar_datos()

alumno = {}
calificaciones = {}

print("=" * 20)
print("Calculo de promedio!!!")
print("=" * 20)

while True:
    usuario = input(" 1.Docente \n 2.Alumno \n 3.Tutor \n Que tipo de usuario eres :")
    
    if usuario == "1":
        print("*" * 20)
        print("Bienvenido maestr@")
        print(" * " * 20)
        print("Ejemplo para ingresar al sistema de nombre y clave : Lorenzo_000")
        print(" * " * 20)
        nombre = input("Ingrese su nombre maestr@ y clave  :")
        
        def Calcular_promedio(calificaciones):
            return sum(calificaciones.values()) / len(calificaciones)
        
        # docentes de secundaria por docencia de grupo
        if nombre == "Fernando_123":
            print("Bienvenido docente de 1A !!! \n comenzamos con las carga de calificaciones !!")
            print("=" * 20)
            print("Ingrese las calificaciones del semestre ")
            alumno["Alumno"] = input("Ingrese el nombre del alumno:")
            # las calificaciones se basaran en un rango de 0 a 100 puntos , ya que estípule que > a 60 es aprobado = a 60 el alumno nececsita ayuda y < a 5.99 esta reprobado
            calificaciones["Matematicas"] = float(input("Matematicas :"))
            calificaciones["Fisica"] = float(input("Fisica :"))
            calificaciones["Ingles"] = float(input("Ingles :"))
            calificaciones["Historia"] = float(input("Historia :"))
            
            # Guardar en el sistema de datos persistente
            if alumno["Alumno"] not in datos_escolares["alumnos"]:
                datos_escolares["alumnos"][alumno["Alumno"]] = {}
            
            datos_escolares["alumnos"][alumno["Alumno"]]["calificaciones"] = calificaciones.copy()
            datos_escolares["alumnos"][alumno["Alumno"]]["grupo"] = "1A"
            guardar_datos(datos_escolares)
            
            resultado = Calcular_promedio(calificaciones)
            print(f"El alumno: {alumno['Alumno']}")
            print(f" Su promedio es de  :{resultado:.2f}")
            mostrar_mensaje_promedio(resultado)
                      
        elif nombre == "Gerardo_456":
            print("Bienvenido docentes de 2A!!!")
            print("=" * 20)
            print("Ingrese las calificaciones del semestre ")
            
            alumno["Alumno"] = input("Ingrese el nombre del alumno:")
            calificaciones["Matematicas"] = float(input("Matematicas :"))
            calificaciones["Fisica"] = float(input("Fisica :"))
            calificaciones["Ingles"] = float(input("Ingles :"))
            calificaciones["Historia"] = float(input("Historia :"))
            
            # Guardar en el sistema de datos persistente
            if alumno["Alumno"] not in datos_escolares["alumnos"]:
                datos_escolares["alumnos"][alumno["Alumno"]] = {}
            
            datos_escolares["alumnos"][alumno["Alumno"]]["calificaciones"] = calificaciones.copy()
            datos_escolares["alumnos"][alumno["Alumno"]]["grupo"] = "2A"
            guardar_datos(datos_escolares)
            
            resultado = Calcular_promedio(calificaciones)
            print(f"El alumno: {alumno['Alumno']}")
            print(f"Su promedio es :{resultado:.2f}")
            mostrar_mensaje_promedio(resultado)
            
        elif nombre == "Samuel_789":
            print("Bienvenido docente de 3A")
            print("=" * 20)
            print("Ingrese las calificaciones del semestre ")
            
            alumno["Alumno"] = input("Ingrese el nombre del alumno:")
            calificaciones["Matematicas"] = float(input("Matematicas :"))
            calificaciones["Fisica"] = float(input("Fisica :"))
            calificaciones["Ingles"] = float(input("Ingles :"))
            calificaciones["Historia"] = float(input("Historia :"))
            
            # Guardar en el sistema de datos persistente
            if alumno["Alumno"] not in datos_escolares["alumnos"]:
                datos_escolares["alumnos"][alumno["Alumno"]] = {}
            
            datos_escolares["alumnos"][alumno["Alumno"]]["calificaciones"] = calificaciones.copy()
            datos_escolares["alumnos"][alumno["Alumno"]]["grupo"] = "3A"
            guardar_datos(datos_escolares)
            
            resultado = Calcular_promedio(calificaciones)
            print(f"El alumno: {alumno['Alumno']}")
            print(f"Su promedio es :{resultado:.2f}")
            mostrar_mensaje_promedio(resultado)
            
        else:
            print("Datos incorrectos")
            
    elif usuario == "2":
        print("=" * 20)
        print("Bienvenido Alumn@")
        print("=" * 20)
        
        nombre_alumno = input("Ingresa tu nombre completo: ")
        
        # Buscar si el alumno existe en el sistema
        if nombre_alumno in datos_escolares.get("alumnos", {}):
            print(f"\n📚 Hola {nombre_alumno}")
            print("1. Ver mi promedio")
            print("2. Ver horario de clases")
            print("3. Ver calificaciones por materia")
            
            opcion = input("¿Qué deseas realizar? (1/2/3): ")
            
            if opcion == "1":
                califs = datos_escolares["alumnos"][nombre_alumno]["calificaciones"]
                promedio = sum(califs.values()) / len(califs)
                print(f"📊 Tu promedio es: {promedio:.2f}")
                mostrar_mensaje_promedio(promedio)
                
            elif opcion == "2":
                grupo = datos_escolares["alumnos"][nombre_alumno].get("grupo", "1A")
                print(f"\n🕒 Horario de clases - Grupo {grupo} (Lunes a Viernes)")
                print("8:00 - 9:00 | Matemáticas")
                print("9:00 - 10:00 | Física")
                print("10:00 - 11:00 | Inglés")
                print("11:00 - 12:00 | Historia")
                print("12:00 - 13:00 | Recreo")
                print("13:00 - 14:00 | Tutoría")
                
            elif opcion == "3":
                califs = datos_escolares["alumnos"][nombre_alumno]["calificaciones"]
                print("\n📝 Calificaciones:")
                for materia, nota in califs.items():
                    estado = "✅" if nota >= 60 else "❌"
                    print(f"  {materia}: {nota} {estado}")
        else:
            print("❌ Alumno no encontrado en el sistema")
    
    elif usuario == "3":
        print("=" * 20)
        print("Bienvenido Tutor")
        print("=" * 20)
        print("Función en desarrollo...")
        # Aquí puedes agregar la funcionalidad para tutores
    
    else:
        print("Opción no válida")
    
    # Preguntar si desea continuar
    continuar = input("\n¿Deseas realizar otra operación? (s/n): ")
    if continuar.lower() != 's':
        print("\n¡Gracias por usar el sistema escolar!")
        break