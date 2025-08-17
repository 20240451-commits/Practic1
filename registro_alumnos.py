    class CredencialPDF(FPDF):
      def header(self):
        self.set_y(10)  # Asegura que el encabezado esté dentro del margen
        self.set_font("Arial", "B", 14)
        self.cell(0, 10, "Credencial de Estudiante", ln=True, align="C", border='B')
        self.ln(5)
    
    pdf = CredencialPDF(format=(200, 150))
    pdf.add_page()
    pdf.set_font("Arial", size=10)
    pdf.set_y(25)  # Espacio debajo del encabezado

    pdf.cell(0, 10, f"Matrícula: {id_matricula}", ln=True, border='B')
    pdf.cell(0, 10, f"Nombre: {nombre_completo}", ln=True, border='B')
    pdf.cell(0, 10, f"Fecha Nac.: {fecha_nac}", ln=True, border='B')
    pdf.cell(0, 10, f"Sexo: {sexo}", ln=True, border='B')
    pdf.cell(0, 10, f"Dirección: {direccion}", ln=True, border='B')
    pdf.cell(0, 10, f"Carrera: {carrera}", ln=True, border='B')
    
    
        id_matricula = valores[0]
    nombre_completo = valores[1]
    fecha_nac = valores[2]
    sexo = valores[3]
    direccion = valores[4]
    carrera = valores[5]


    cn = mysql.connector.connect(host="localhost", user="root", port=3306, password="", database="escuela")
    cursor = cn.cursor()
    cursor.execute("SELECT Imagen FROM registros WHERE id_Matricula = %s", (id_matricula,))
    resultado = cursor.fetchone()
    cursor.close()
    cn.close()

    if not resultado or not resultado[0]:
        messagebox.showwarning("Sin imagen", "Este alumno no tiene imagen registrada."
        return
        
        import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

from tkinter import filedialog
from PIL import Image, ImageTk
from fpdf import FPDF
import mysql.connector
from tkinter import messagebox
import io
from PIL import Image



def generar_credencial_pdf():
    seleccion = tabla.selection()
    if not seleccion:
        messagebox.showwarning("Sin selección", "Debes seleccionar un alumno para generar la credencial.")
        return

    fila = seleccion[0]
    valores = tabla.item(fila, "values")

    id_matricula = valores[0]
    nombre_completo = valores[1]
    fecha_nac = valores[2]
    sexo = valores[3]
    direccion = valores[4]
    carrera = valores[5]


    cn = mysql.connector.connect(host="localhost", user="root", port=3306, password="", database="escuela")
    cursor = cn.cursor()
    cursor.execute("SELECT Imagen FROM registros WHERE id_Matricula = %s", (id_matricula,))
    resultado = cursor.fetchone()
    cursor.close()
    cn.close()

    if not resultado or not resultado[0]:
        messagebox.showwarning("Sin imagen", "Este alumno no tiene imagen registrada.")
        return

    imagen_data = resultado[0]
    imagen_stream = io.BytesIO(imagen_data)
    imagen = Image.open(imagen_stream)
    imagen_path = f"temp_imagen_{id_matricula}.jpg"
    imagen = imagen.convert("RGB")
    imagen.save(imagen_path)


    class CredencialPDF(FPDF):
     def header(self):
        self.set_y(10)
        self.set_font("Arial", "B", 14)
        self.cell(0, 10, "Credencial de Estudiante", ln=True, align="C", border='B')
        self.ln(5)


    pdf = CredencialPDF(format=(200, 150))
    pdf.add_page()


    pdf.rect(x=5, y=5, w=190, h=140)

    pdf.set_font("Arial", size=10)
    pdf.set_y(30)  


    pdf.cell(0, 10, f"Matrícula: {id_matricula}", ln=True, border='B')
    pdf.cell(0, 10, f"Nombre: {nombre_completo}", ln=True, border='B')
    pdf.cell(0, 10, f"Fecha Nac.: {fecha_nac}", ln=True, border='B')
    pdf.cell(0, 10, f"Sexo: {sexo}", ln=True, border='B')
    pdf.cell(0, 10, f"Dirección: {direccion}", ln=True, border='B')
    pdf.cell(0, 10, f"Carrera: {carrera}", ln=True, border='B')


    pdf.image(imagen_path, x=140, y=30, w=40, h=40)

    nombre_pdf = f"Credencial_{id_matricula}.pdf"
    pdf.output(nombre_pdf)
    messagebox.showinfo("PDF generado", f"Se ha creado el archivo {nombre_pdf}.")


    imagen_data = resultado[0]