import tkinter as tk
import os

# tkinter es una libreria de python para crea interfases graficas

# tiene una clase especifica que son las ventanas, la renombramos

ventana = tk.Tk()

ventana.title("mi primera ventana")  # le ponemos nombre a la ventana

##################tamaño

ventana.geometry("400x300+100+100")  # define el tamaño inicial de la ventana con el anchoxalto y el lugar de aparicion con +x+y

ventana.minsize(200,200) # define el tamaño minimo de la ventana

ventana.maxsize(600,600) # define el tamaño maximo

ventana.resizable(False,False) # asi podemos bloquear el cambio de tamaño (orizontal,vertical)

ventana.configure(bg="lightblue")  #podemos cambiar el color


ruta = os.path.dirname(__file__)   # esta linea guarda la ruta hatsa el directorio de trabajo para esto sirve poner __file__
ruta_icono = os.path.join(ruta,'caraemi.png') # esta linea crea la ruta hasta la imagen que queremos usar de icono uniendo la ruta con el nombre del archivo

icono = tk.PhotoImage(file=ruta_icono) # esta linea guarda como variable photoimage el archivo que le ponemos

ventana.iconphoto(True,icono) # esta linea setea esa imagen como icono de la ventana






ventana.mainloop()  # esto ejecuta el loop que mantiene la ventana en la pantalla





