# Programacion_orientada_objetos_Actividad_6
Repositorio dedicado al desarrollo de la actividad 6 de POO
s

**Universidad Nacional de Colombia — Sede Medellín**

---

### Detalles del Proyecto

* **Actividad:** Ejercicios Actividad 6
* **Estudiante:** Juan Diego Cifuentes Oliva
* **Docente:** Walter H. Arboleda

---

### Descripción
Este repositorio contiene la solución y el código fuente correspondiente a la **Actividad 6** de la asignatura Programación Orientada a Objetos.

# Gestion de Contactos con Interfaz Grafica y Archivos de Texto

## Estructura del Proyecto

El codigo fuente se encuentra organizado en el archivo principal `gestion_contactos.py`, separando claramente las responsabilidades del modelo y la vista:

- **Clase `Contacto` (Modelo)**: Representa la entidad de datos con los atributos `nombre` y `numero`, e incluye los metodos de conversion hacia y desde el formato de texto `Nombre!Numero`.
- **Clase `GestorContactos` (Modelo)**: Administra la persistencia en el archivo `Contact.txt` y gestiona las operaciones CRUD utilizando un archivo auxiliar `temp.txt` para las actualizaciones y eliminaciones seguras.
- **Clase `InterfazContactos` (Vista)**: Construye la ventana grafica con estilos `ttk`, valida las entradas del usuario mediante cuadros de dialogo (`messagebox`) y sincroniza los registros en una tabla `Treeview`.
## Funcionalidades Implementadas

1. **Create (Crear contacto)**: Valida que el nombre y el numero no esten vacios ni existan previamente en el archivo, agregando el nuevo registro en formato `Nombre!Numero`.
2. **Read (Leer contactos)**: Lee linea por linea el archivo `Contact.txt` y despliega todos los contactos almacenados en la tabla visual de la aplicacion.
3. **Update (Actualizar contacto)**: Busca un contacto existente por su nombre y actualiza su numero telefonico reescribiendo el archivo mediante un archivo temporal.
4. **Delete (Eliminar contacto)**: Solicita confirmacion al usuario y elimina el registro coincidente por nombre del archivo de texto.

## Requisitos del Sistema

- Python 3.10
- Libreria `tkinter`
## Instrucciones de Ejecucion

1. Clonar o descargar este repositorio en el equipo local
2. python gestion_contactos.py
