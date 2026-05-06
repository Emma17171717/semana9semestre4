import mysql.connector
import tkinter as Ventana
from tkinter import messagebox

class GestionPerfumeria:
    def __init__(self):
        self.host = "localhost"
        self.user = "root"
        self.password = ""
        self.db = "perfumeria"
        self.conexion = None

    def get_base_datos(self):
        return self.db

    def conectar(self):
        try:
            self.conexion = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.db
            )
            return self.conexion
        except:
            print("Error: No se pudo conectar a la perfumeria")

    def insertar_producto(self, nombre, precio):
        con = self.conectar()
        cursor = con.cursor()
        sql = "INSERT INTO productos (nombre, precio) VALUES (%s, %s)"
        valores = (nombre, precio)
        cursor.execute(sql, valores)
        con.commit()
        con.close()

    def eliminar_producto(self, id_prod):
        con = self.conectar()
        cursor = con.cursor()
        sql = f"DELETE FROM productos WHERE id = {id_prod}"
        cursor.execute(sql)
        con.commit()
        con.close()

class VentanaCRUD:
    def __init__(self):
        self.formulario = Ventana.Tk()
        self.formulario.title("CRUD Perfumería")
        self.formulario.geometry("500x500")
        self.logica = GestionPerfumeria()

    def ejecutar_vista(self):
        Ventana.Label(self.formulario, text="PRODUCTO:").pack()
        self.entry_nom = Ventana.Entry(self.formulario)
        self.entry_nom.pack()

        Ventana.Label(self.formulario, text="PRECIO:").pack()
        self.entry_pre = Ventana.Entry(self.formulario)
        self.entry_pre.pack()

        boton_add = Ventana.Button(self.formulario, text="Registrar", command=lambda: self.registrar())
        boton_add.pack()

        Ventana.Label(self.formulario, text="ID A BORRAR:").pack()
        self.entry_id = Ventana.Entry(self.formulario)
        self.entry_id.pack()

        boton_del = Ventana.Button(self.formulario, text="Eliminar", command=lambda: self.borrar())
        boton_del.pack()
        
        return self.formulario

    def registrar(self):
        n = self.entry_nom.get()
        p = self.entry_pre.get()
        self.logica.insertar_producto(n, p)
        messagebox.showinfo("Perfumería", "Guardado en la base de datos")

    def borrar(self):
        i = self.entry_id.get()
        self.logica.eliminar_producto(i)
        messagebox.showinfo("Perfumería", "Eliminado correctamente")

if __name__ == "__main__":
    obj_app = VentanaCRUD()
    form = obj_app.ejecutar_vista()
    form.mainloop()
