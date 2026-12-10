from __future__ import annotations
import os
import tkinter as tk
from tkinter import messagebox, ttk
from typing import Optional


class Contacto:
    """Representa un contacto con nombre y numero telefonico."""

    def __init__(self, nombre: str, numero: int) -> None:
        self.nombre: str = nombre.strip()
        self.numero: int = numero

    def a_linea_archivo(self) -> str:
        """Convierte el contacto al formato Nombre!Numero para el archivo de texto."""
        return f"{self.nombre}!{self.numero}"

    @staticmethod
    def desde_linea_archivo(linea: str) -> Contacto:
        """Construye una instancia de Contacto a partir de una linea del archivo."""
        partes: list[str] = linea.strip().split("!")
        if len(partes) != 2:
            raise ValueError("Formato de linea invalido en el archivo de contactos.")
        nombre_leido: str = partes[0].strip()
        numero_leido: int = int(partes[1].strip())
        return Contacto(nombre_leido, numero_leido)


class GestorContactos:
    """Gestiona las operaciones CRUD sobre el archivo de texto plano."""

    def __init__(self, ruta_archivo: str = "Contact.txt") -> None:
        self.ruta_archivo: str = ruta_archivo
        self.ruta_temporal: str = "temp.txt"
        self._asegurar_archivo()

    def _asegurar_archivo(self) -> None:
        """Crea el archivo de contactos si aun no existe."""
        if not os.path.exists(self.ruta_archivo):
            with open(self.ruta_archivo, "w", encoding="utf-8") as archivo:
                archivo.write("")

    def leer_contactos(self) -> list[Contacto]:
        """Operacion Read: lee y retorna todos los contactos almacenados."""
        self._asegurar_archivo()
        contactos: list[Contacto] = []
        with open(self.ruta_archivo, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                linea_limpia: str = linea.strip()
                if linea_limpia:
                    contactos.append(Contacto.desde_linea_archivo(linea_limpia))
        return contactos

    def crear_contacto(self, nuevo_contacto: Contacto) -> tuple[bool, str]:
        """Operacion Create: agrega un contacto si el nombre o numero no existen."""
        contactos_actuales: list[Contacto] = self.leer_contactos()
        for contacto in contactos_actuales:
            if (
                contacto.nombre.lower() == nuevo_contacto.nombre.lower()
                or contacto.numero == nuevo_contacto.numero
            ):
                return False, "El nombre o el numero telefonico ya se encuentra registrado."

        with open(self.ruta_archivo, "a", encoding="utf-8") as archivo:
            archivo.write(nuevo_contacto.a_linea_archivo() + "\n")

        return True, "Contacto agregado correctamente."

    def actualizar_contacto(self, nombre_buscar: str, nuevo_numero: int) -> tuple[bool, str]:
        """Operacion Update: actualiza el numero de un contacto usando archivo temporal."""
        self._asegurar_archivo()
        contactos_actuales: list[Contacto] = self.leer_contactos()
        encontrado: bool = False

        for contacto in contactos_actuales:
            if contacto.nombre.lower() == nombre_buscar.strip().lower():
                encontrado = True
            elif contacto.numero == nuevo_numero:
                return False, "El nuevo numero ya pertenece a otro contacto registrado."

        if not encontrado:
            return False, "El nombre ingresado no existe en el archivo."

        with open(self.ruta_archivo, "r", encoding="utf-8") as archivo_origen, open(
            self.ruta_temporal, "w", encoding="utf-8"
        ) as archivo_temp:
            for linea in archivo_origen:
                linea_limpia: str = linea.strip()
                if not linea_limpia:
                    continue
                contacto_actual: Contacto = Contacto.desde_linea_archivo(linea_limpia)
                if contacto_actual.nombre.lower() == nombre_buscar.strip().lower():
                    contacto_actual.numero = nuevo_numero
                archivo_temp.write(contacto_actual.a_linea_archivo() + "\n")

        os.replace(self.ruta_temporal, self.ruta_archivo)
        return True, "Contacto actualizado correctamente."

    def eliminar_contacto(self, nombre_eliminar: str) -> tuple[bool, str]:
        """Operacion Delete: elimina un contacto por nombre usando archivo temporal."""
        self._asegurar_archivo()
        contactos_actuales: list[Contacto] = self.leer_contactos()
        encontrado: bool = any(
            c.nombre.lower() == nombre_eliminar.strip().lower() for c in contactos_actuales
        )

        if not encontrado:
            return False, "El nombre ingresado no existe en el archivo."

        with open(self.ruta_archivo, "r", encoding="utf-8") as archivo_origen, open(
            self.ruta_temporal, "w", encoding="utf-8"
        ) as archivo_temp:
            for linea in archivo_origen:
                linea_limpia: str = linea.strip()
                if not linea_limpia:
                    continue
                contacto_actual: Contacto = Contacto.desde_linea_archivo(linea_limpia)
                if contacto_actual.nombre.lower() == nombre_eliminar.strip().lower():
                    continue
                archivo_temp.write(contacto_actual.a_linea_archivo() + "\n")

        os.replace(self.ruta_temporal, self.ruta_archivo)
        return True, "Contacto eliminado correctamente."


class InterfazContactos:
    """Interfaz grafica para gestionar el archivo de contactos con operaciones CRUD."""

    def __init__(self, root: tk.Tk, gestor: GestorContactos) -> None:
        self.root: tk.Tk = root
        self.gestor: GestorContactos = gestor

        self.root.title("Gestion de Contactos")
        self.root.geometry("560x460")
        self.root.resizable(False, False)

        self.var_nombre: tk.StringVar = tk.StringVar()
        self.var_numero: tk.StringVar = tk.StringVar()

        self._configurar_estilos()
        self._construir_componentes()
        self.accion_leer(mostrar_alerta=False)

    def _configurar_estilos(self) -> None:
        """Define los estilos visuales limpios con ttk."""
        estilo: ttk.Style = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("Titulo.TLabel", font=("Segoe UI", 13, "bold"))
        estilo.configure("Campo.TLabel", font=("Segoe UI", 10))
        estilo.configure("Accion.TButton", font=("Segoe UI", 9, "bold"), padding=6)
        estilo.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
        estilo.configure("Treeview", font=("Segoe UI", 10), rowheight=25)

    def _construir_componentes(self) -> None:
        """Organiza los contenedores, campos de entrada, botones y tabla de datos."""
        marco_principal: ttk.Frame = ttk.Frame(self.root, padding=16)
        marco_principal.pack(fill=tk.BOTH, expand=True)

        lbl_titulo: ttk.Label = ttk.Label(
            marco_principal,
            text="Directorio de Contactos (Contact.txt)",
            style="Titulo.TLabel",
        )
        lbl_titulo.pack(pady=(0, 12))

        marco_formulario: ttk.LabelFrame = ttk.LabelFrame(
            marco_principal, text="Datos del Contacto", padding=12
        )
        marco_formulario.pack(fill=tk.X, pady=(0, 12))

        lbl_nombre: ttk.Label = ttk.Label(
            marco_formulario, text="Nombre del contacto:", style="Campo.TLabel"
        )
        lbl_nombre.grid(row=0, column=0, sticky=tk.W, padx=(0, 10), pady=5)

        self.entry_nombre: ttk.Entry = ttk.Entry(
            marco_formulario, textvariable=self.var_nombre, width=38
        )
        self.entry_nombre.grid(row=0, column=1, sticky=tk.EW, pady=5)

        lbl_numero: ttk.Label = ttk.Label(
            marco_formulario, text="Numero telefonico:", style="Campo.TLabel"
        )
        lbl_numero.grid(row=1, column=0, sticky=tk.W, padx=(0, 10), pady=5)

        self.entry_numero: ttk.Entry = ttk.Entry(
            marco_formulario, textvariable=self.var_numero, width=38
        )
        self.entry_numero.grid(row=1, column=1, sticky=tk.EW, pady=5)

        marco_formulario.columnconfigure(1, weight=1)

        marco_botones: ttk.Frame = ttk.Frame(marco_principal)
        marco_botones.pack(fill=tk.X, pady=(0, 12))

        btn_create: ttk.Button = ttk.Button(
            marco_botones,
            text="Create",
            style="Accion.TButton",
            command=self.accion_crear,
        )
        btn_create.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 4))

        btn_read: ttk.Button = ttk.Button(
            marco_botones,
            text="Read",
            style="Accion.TButton",
            command=lambda: self.accion_leer(mostrar_alerta=True),
        )
        btn_read.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=4)

        btn_update: ttk.Button = ttk.Button(
            marco_botones,
            text="Update",
            style="Accion.TButton",
            command=self.accion_actualizar,
        )
        btn_update.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=4)

        btn_delete: ttk.Button = ttk.Button(
            marco_botones,
            text="Delete",
            style="Accion.TButton",
            command=self.accion_eliminar,
        )
        btn_delete.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=4)

        btn_limpiar: ttk.Button = ttk.Button(
            marco_botones,
            text="Limpiar",
            style="Accion.TButton",
            command=self.limpiar_campos,
        )
        btn_limpiar.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(4, 0))

        marco_tabla: ttk.LabelFrame = ttk.LabelFrame(
            marco_principal, text="Registros Almacenados", padding=8
        )
        marco_tabla.pack(fill=tk.BOTH, expand=True)

        columnas: tuple[str, str] = ("nombre", "numero")
        self.tabla_contactos: ttk.Treeview = ttk.Treeview(
            marco_tabla, columns=columnas, show="headings", selectmode="browse"
        )
        self.tabla_contactos.heading("nombre", text="Nombre")
        self.tabla_contactos.heading("numero", text="Numero Telefonico")
        self.tabla_contactos.column("nombre", width=260, anchor=tk.W)
        self.tabla_contactos.column("numero", width=200, anchor=tk.CENTER)

        barra_scroll: ttk.Scrollbar = ttk.Scrollbar(
            marco_tabla, orient=tk.VERTICAL, command=self.tabla_contactos.yview
        )
        self.tabla_contactos.configure(yscrollcommand=barra_scroll.set)

        self.tabla_contactos.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        barra_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        self.tabla_contactos.bind("<<TreeviewSelect>>", self._al_seleccionar_fila)

    def _al_seleccionar_fila(self, _evento: tk.Event[tk.Misc]) -> None:
        """Carga los datos de la fila seleccionada en los campos de texto."""
        seleccion: tuple[str, ...] = self.tabla_contactos.selection()
        if not seleccion:
            return
        valores: tuple[str, ...] | str = self.tabla_contactos.item(seleccion[0], "values")
        if isinstance(valores, tuple) and len(valores) == 2:
            self.var_nombre.set(str(valores[0]))
            self.var_numero.set(str(valores[1]))

    def _validar_nombre(self) -> Optional[str]:
        """Valida que el campo nombre no este vacio ni contenga el separador."""
        nombre: str = self.var_nombre.get().strip()
        if not nombre:
            messagebox.showwarning(
                "Validacion de Campo", "El campo Nombre del contacto es obligatorio."
            )
            self.entry_nombre.focus()
            return None
        if "!" in nombre:
            messagebox.showwarning(
                "Caracter No Permitido",
                "El nombre no puede contener el simbolo '!' porque se usa como separador.",
            )
            self.entry_nombre.focus()
            return None
        return nombre

    def _validar_numero(self) -> Optional[int]:
        """Valida que el numero no este vacio, sea numerico valido y mayor a cero."""
        texto_numero: str = self.var_numero.get().strip()
        if not texto_numero:
            messagebox.showwarning(
                "Validacion de Campo", "El campo Numero telefonico es obligatorio."
            )
            self.entry_numero.focus()
            return None

        texto_normalizado: str = texto_numero.replace(",", ".")
        try:
            valor_flotante: float = float(texto_normalizado)
        except ValueError:
            messagebox.showerror(
                "Error de Formato",
                "El numero telefonico debe contener unicamente valores numericos.",
            )
            self.entry_numero.focus()
            return None

        if valor_flotante <= 0:
            messagebox.showwarning(
                "Rango Invalido", "El numero telefonico debe ser mayor a cero."
            )
            self.entry_numero.focus()
            return None

        if not valor_flotante.is_integer():
            messagebox.showwarning(
                "Formato Invalido",
                "El numero telefonico debe ser un numero entero positivo sin decimales.",
            )
            self.entry_numero.focus()
            return None

        return int(valor_flotante)

    def limpiar_campos(self) -> None:
        """Limpia las cajas de texto y deselecciona la tabla."""
        self.var_nombre.set("")
        self.var_numero.set("")
        for item in self.tabla_contactos.selection():
            self.tabla_contactos.selection_remove(item)
        self.entry_nombre.focus()

    def accion_crear(self) -> None:
        """Ejecuta la creacion de un nuevo contacto."""
        nombre: Optional[str] = self._validar_nombre()
        if nombre is None:
            return
        numero: Optional[int] = self._validar_numero()
        if numero is None:
            return

        nuevo_contacto: Contacto = Contacto(nombre, numero)
        try:
            exito, mensaje = self.gestor.crear_contacto(nuevo_contacto)
            if exito:
                messagebox.showinfo("Operacion Exitosa", mensaje)
                self.limpiar_campos()
                self.accion_leer(mostrar_alerta=False)
            else:
                messagebox.showwarning("Registro Duplicado", mensaje)
        except OSError as error:
            messagebox.showerror("Error de Archivo", f"No se pudo escribir en el archivo: {error}")

    def accion_leer(self, mostrar_alerta: bool = True) -> None:
        """Ejecuta la lectura del archivo y actualiza la tabla visual."""
        for item in self.tabla_contactos.get_children():
            self.tabla_contactos.delete(item)

        try:
            contactos: list[Contacto] = self.gestor.leer_contactos()
            for contacto in contactos:
                self.tabla_contactos.insert(
                    "", tk.END, values=(contacto.nombre, contacto.numero)
                )
            if mostrar_alerta:
                messagebox.showinfo(
                    "Lectura Completada",
                    f"Se cargaron {len(contactos)} contacto(s) desde {self.gestor.ruta_archivo}.",
                )
        except (OSError, ValueError) as error:
            messagebox.showerror("Error de Lectura", f"Error al leer el archivo: {error}")

    def accion_actualizar(self) -> None:
        """Ejecuta la actualizacion del numero de un contacto existente."""
        nombre: Optional[str] = self._validar_nombre()
        if nombre is None:
            return
        numero: Optional[int] = self._validar_numero()
        if numero is None:
            return

        try:
            exito, mensaje = self.gestor.actualizar_contacto(nombre, numero)
            if exito:
                messagebox.showinfo("Operacion Exitosa", mensaje)
                self.limpiar_campos()
                self.accion_leer(mostrar_alerta=False)
            else:
                messagebox.showwarning("Actualizacion Fallida", mensaje)
        except OSError as error:
            messagebox.showerror("Error de Archivo", f"No se pudo actualizar el archivo: {error}")

    def accion_eliminar(self) -> None:
        """Ejecuta la eliminacion de un contacto existente por nombre."""
        nombre: Optional[str] = self._validar_nombre()
        if nombre is None:
            return

        confirmacion: bool = messagebox.askyesno(
            "Confirmar Eliminacion",
            f"Desea eliminar el contacto '{nombre}' del archivo?",
        )
        if not confirmacion:
            return

        try:
            exito, mensaje = self.gestor.eliminar_contacto(nombre)
            if exito:
                messagebox.showinfo("Operacion Exitosa", mensaje)
                self.limpiar_campos()
                self.accion_leer(mostrar_alerta=False)
            else:
                messagebox.showwarning("Eliminacion Fallida", mensaje)
        except OSError as error:
            messagebox.showerror("Error de Archivo", f"No se pudo eliminar del archivo: {error}")


def main() -> None:
    """Inicializa el modelo y la interfaz grafica de la aplicacion."""
    ventana_principal: tk.Tk = tk.Tk()
    gestor: GestorContactos = GestorContactos("Contact.txt")
    InterfazContactos(ventana_principal, gestor)
    ventana_principal.mainloop()


if __name__ == "__main__":
    main()