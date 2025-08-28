import urllib.request 
import tkinter as tk
from urllib.error import HTTPError , URLError

#creo la ventana
root=tk.Tk()
root.geometry('700x500+650+250')
root.title('Comprobador de webs')
root.config(bg='#be95c4')

#creo la entrada de texto y la etiqueta
etiqueta=tk.Label(root
                  ,text='Introduce la url que quieres comprobar:'
                  ,font=('calibri',17,'italic')
                  ,bg='#343a40'
                  ,fg='#affc41'
                  ,relief='raised'
                  ,borderwidth=3)
etiqueta.pack(pady=20)

entrada=tk.Entry(root,bg='#d6dfe6',font=('helvetica',13,'italic'),width=40)
entrada.pack(pady=10)

mensaje=tk.Label(root
                 ,text='Disponibilidad:'
                 ,font=('Arial',14,'normal')
                 ,bg='#f1dca7'
                 ,relief='sunken'
                 ,borderwidth=1
                 ,anchor='center'
                 ,height=2)
mensaje.place(x=350,y=245,anchor='center')

#obtengo el codigo http
def obtener_codigo():
    codigo=0
    url=entrada.get()
    try :
        with urllib.request.urlopen(url)as respuesta:
            codigo=respuesta.getcode()
    except ValueError as e:
        pass
    except HTTPError as e:
        codigo=e.code
    except URLError as e:
        pass
    
    #aca es donde voy a avisarle al usuario la disponibilidad de la web

    if codigo==200:
        mensaje.config(text='La web esta disponible.')
    elif codigo!=0:
        mensaje.config(text=f'La web NO esta disponible. Codigo de error: {codigo}.')
    else:
        mensaje.config(text='La web no esta disponible.')


#creo el boton para obtener el codigo
boton=tk.Button(root
                ,text='Obtener codigo HTTP'
                ,font=('Arial',14,'normal')
                ,borderwidth=4
                ,bg='#89c2d9'
                ,command=obtener_codigo)
boton.pack(pady=10)

root.mainloop()