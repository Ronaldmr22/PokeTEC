# ==============================
# IMPORTACIÓN DE LIBRERÍAS
# ==============================
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from os import path
from tkinter import messagebox
import random

# ==============================
# VARIABLES GLOBALES
# ==============================
tarea = None
avatar_pkmn = ""
equipo_pkmn = ""
avatar_maquina = ""
equipo_maquina = ""
pkmn_maquina_batalla = ""
puntaje = 0
jugador_nombre_texto = ""

# ==============================
# VENTANA PRINCIPAL
# ==============================

#Creacion y configuración de ventana principal
ventana_prin = Tk()
ventana_prin.title("POKEMON")
ventana_prin.state("zoomed")
#ventana_prin.attributes("-fullscreen", True)
ventana_prin.resizable(width=NO, height=NO)
 
#Creacion del Canvas principal
ancho = ventana_prin.winfo_screenwidth()
alto = ventana_prin.winfo_screenheight()
C_principal = Canvas(ventana_prin, highlightthickness=0, width=ancho, height=alto, bg='white')
C_principal.place(x=0,y=0)

# ==============================
# FUNCION PARA CARGAR IMAGENES
# ==============================
def cargar_imagen(nombre, anch, alt):
    ancho = ventana_prin.winfo_screenwidth()
    alto = ventana_prin.winfo_screenheight()
    ruta  = path.join('imagenes/', nombre)
    img= Image.open(ruta).resize((anch, alt))
    imgtk = ImageTk.PhotoImage(img)
    return imgtk
 
# ==============================
# CLASE POKEMON
# ==============================
class pokemon:
    def __init__(self, nombre, vida, vida_llena, ataque, defensa, velocidad,  ataques, img_poke, img_poke_espalda, img_poke_maquina):
        self.nombre = nombre
        self.vida = vida
        self.vida_llena = vida_llena
        self.ataque = ataque
        self.defensa = defensa
        self.velocidad = velocidad
        self.ataques = ataques
        self.img_poke = img_poke
        self.img_poke_espalda = img_poke_espalda
        self.img_poke_maquina = img_poke_maquina
    
    # Calcula el daño considerando ataque y defensa
    def daño_total(self, pokepc):
        daño = self.ataque - pokepc.defensa
        if daño < 15:
            daño = 15
        return daño
    
    # Ejecuta un ataque
    def atacar(self, pokepc):
        daño = self.daño_total(pokepc)
        pokepc.vida = pokepc.vida - daño
        
        if not pokepc.sigue_vivo():
            pokepc.muere()
            
    # Verifica si sigue con vida
    def sigue_vivo(self):
        return self.vida > 0
    
    # Acción cuando muere
    def muere(self):
        self.vida = 0

# ==============================
# CREACION DE POKEMONS JUGADOR
# ==============================
blaziken  = pokemon("Blaziken",  80, 80, 120, 70, 80, "Gancho alto",   cargar_imagen("blaziken.png", 100, 100),   cargar_imagen("blaziken_espalda.png", 200, 200), cargar_imagen("blaziken.png", 200, 200) )
gengar    = pokemon("Gengar",    90, 90, 80, 80, 110, "Bomba lodo",       cargar_imagen("gengar.png", 100, 100),     cargar_imagen("gengar_espalda.png", 200, 200), cargar_imagen("gengar.png", 200, 200))
machamp   = pokemon("Machamp",   90, 90, 130, 80, 55,  "Golpe karate",         cargar_imagen("machamp.png", 100, 100),    cargar_imagen("machamp_espalda.png", 200, 200), cargar_imagen("machamp.png", 200, 200))
metagross = pokemon("Metagross", 80, 80, 100, 135, 70, "Garra Metal",    cargar_imagen("metagross.png", 100, 100),  cargar_imagen("metagross_espalda.png", 200, 200), cargar_imagen("metagross.png", 200, 200))
kingdra   = pokemon("Kingdra",   75, 75, 95, 95, 85,  "Cascada",          cargar_imagen("kingdra.png", 100, 100),    cargar_imagen("kingdra_espalda.png", 200, 200), cargar_imagen("kingdra.png", 200, 200))
incineroar= pokemon("Incineroar",95, 95, 115, 90, 60,  "Puño fuego",    cargar_imagen("incineroar.png", 100, 100), cargar_imagen("incineroar_espalda.png", 200, 200), cargar_imagen("incineroar.png", 200, 200))
snorlax   = pokemon("Snorlax",   130, 130, 110, 65, 30,  "Puño trueno",        cargar_imagen("snorlax.png", 100, 100),    cargar_imagen("snorlax_espalda.png", 200, 200), cargar_imagen("snorlax.png", 200, 200))
togekiss  = pokemon("Togekiss",  85, 85, 100, 95, 80,  "Tajo Aéreo",   cargar_imagen("togekiss.png", 100, 100),   cargar_imagen("togekiss_espalda.png", 200, 200), cargar_imagen("togekiss.png", 200, 200))
rillaboom = pokemon("Rillaboom", 100, 100, 100, 90, 85,  "Batería asalto",       cargar_imagen("rilaboom.png", 100, 100),   cargar_imagen("rillaboom_espalda.png", 200, 200), cargar_imagen("rilaboom.png", 200, 200))
swampert  = pokemon("Swampert",  100, 100, 100, 90, 60,  "Cascada",            cargar_imagen("swampert.png", 100, 100),   cargar_imagen("swampert_espalda.png", 200, 200), cargar_imagen("swampert.png", 200, 200))

# ==============================
# CREACION DE POKEMONS MÁQUINA
# ==============================
blaziken2  = pokemon("Blaziken",  80, 80, 120, 70, 80,  "Gancho alto",   cargar_imagen("blaziken.png", 100, 100),   cargar_imagen("blaziken_espalda.png", 200, 200), cargar_imagen("blaziken.png", 200, 200) )
gengar2    = pokemon("Gengar",    90, 90, 80, 80, 110, "Bomba lodo",       cargar_imagen("gengar.png", 100, 100),     cargar_imagen("gengar_espalda.png", 200, 200), cargar_imagen("gengar.png", 200, 200))
machamp2   = pokemon("Machamp",   90, 90, 130, 80, 55,  "Golpe karate",         cargar_imagen("machamp.png", 100, 100),    cargar_imagen("machamp_espalda.png", 200, 200), cargar_imagen("machamp.png", 200, 200))
metagross2 = pokemon("Metagross", 80, 80, 100, 135, 70, "Garra Metal",    cargar_imagen("metagross.png", 100, 100),  cargar_imagen("metagross_espalda.png", 200, 200), cargar_imagen("metagross.png", 200, 200))
kingdra2   = pokemon("Kingdra",   75, 75, 95, 95, 85,  "Cascada",          cargar_imagen("kingdra.png", 100, 100),    cargar_imagen("kingdra_espalda.png", 200, 200), cargar_imagen("kingdra.png", 200, 200))
incineroar2 = pokemon("Incineroar",95, 95, 115, 90, 60,  "Puño fuego",    cargar_imagen("incineroar.png", 100, 100), cargar_imagen("incineroar_espalda.png", 200, 200), cargar_imagen("incineroar.png", 200, 200))
snorlax2   = pokemon("Snorlax",   130, 130, 110, 65, 30,  "Puño trueno",        cargar_imagen("snorlax.png", 100, 100),    cargar_imagen("snorlax_espalda.png", 200, 200), cargar_imagen("snorlax.png", 200, 200))
togekiss2  = pokemon("Togekiss",  85, 85, 100, 95, 80,  "Tajo Aéreo",   cargar_imagen("togekiss.png", 100, 100),   cargar_imagen("togekiss_espalda.png", 200, 200), cargar_imagen("togekiss.png", 200, 200))
rillaboom2 = pokemon("Rillaboom", 100, 100, 100, 90, 85,  "Batería asalto",       cargar_imagen("rilaboom.png", 100, 100),   cargar_imagen("rillaboom_espalda.png", 200, 200), cargar_imagen("rilaboom.png", 200, 200))
swampert2  = pokemon("Swampert",  100, 100, 100, 90, 60,  "Cascada",            cargar_imagen("swampert.png", 100, 100),   cargar_imagen("swampert_espalda.png", 200, 200), cargar_imagen("swampert.png", 200, 200))


# ==============================
# LISTAS Y DICCIONARIOS
# ==============================
# Lista global con todos los pokemons
lista_pokemons = [blaziken, gengar, machamp, metagross, kingdra,incineroar, snorlax, togekiss, rillaboom, swampert]
lista_pokemons_pc = [blaziken2, gengar2, machamp2, metagross2, kingdra2, incineroar2, snorlax2, togekiss2, rillaboom2, swampert2]
 
# Diccionario auxiliar para buscar un objeto pokemon por nombre rápidamente
dicc_pokemons = {"Blaziken"  : blaziken, "Gengar"    : gengar, "Machamp"   : machamp, "Metagross" : metagross, "Kingdra"   : kingdra, "Incineroar": incineroar, "Snorlax"   : snorlax, "Togekiss"  : togekiss, "Rillaboom" : rillaboom, "Swampert"  : swampert}

dic_avatares = {
    "Azul" : {
        "img_avatar" : cargar_imagen("Azul.png", 80, 80),
        "img_avatar_batalla": cargar_imagen("Azul.png", 200, 200),
        "img_avatar_ganador": cargar_imagen("Azul.png", 300, 300)
    },
    "Cintia" : {
        "img_avatar" : cargar_imagen("Cintia.png", 80, 80),
        "img_avatar_batalla": cargar_imagen("Cintia.png", 200, 200),
        "img_avatar_ganador": cargar_imagen("Cintia.png", 300, 300)
    },
    "Erico" : {
        "img_avatar" : cargar_imagen("Erico.png", 80, 80),
        "img_avatar_batalla": cargar_imagen("Erico.png", 200, 200),
        "img_avatar_ganador": cargar_imagen("Erico.png", 300, 300)
    },
    "Lance" : {
        "img_avatar" : cargar_imagen("Lance.png", 80, 80),
        "img_avatar_batalla": cargar_imagen("Lance.png", 300, 300),
        "img_avatar_ganador": cargar_imagen("Lance.png", 300, 300)
    },
    "SoldadoR" : {
        "img_avatar" : cargar_imagen("SoldadoR.png", 80, 80),
        "img_avatar_batalla": cargar_imagen("SoldadoR.png", 200, 200),
        "img_avatar_ganador": cargar_imagen("SoldadoR.png", 300, 300)
    },
}


# ==============================
# FONDO PRINCIPAL
# ==============================
imagen_carga = Image.open("imagenes/poketecfondo.jpg")
imagen_carga = imagen_carga.resize((ancho,alto))
imagenprin_fondo = ImageTk.PhotoImage(imagen_carga)
C_principal.create_image(0, 0, image = imagenprin_fondo, anchor="nw")
 
 
#Creación del botón cerrar
def cerrar_ventana(event):
    ventana_prin.destroy()
 
 
# ==============================
# MENU PRINCIPAL
# ==============================
def jugar(event):
    ventana_menu = Toplevel()
    ventana_menu.attributes("-fullscreen", True)
    ventana_menu.resizable(width=NO, height=NO)
    elementos_menu(ventana_menu)
    
# ==============================
# BOTON JUGAR
# ==============================
imagen_boton_jg = Image.open("imagenes/jugar.png")
imagen_boton_jg = imagen_boton_jg.resize((430,200))
imagen_btn_jugar = ImageTk.PhotoImage(imagen_boton_jg)
btn_jugar = C_principal.create_image(680,600, image=imagen_btn_jugar)
C_principal.tag_bind(btn_jugar, "<Button-1>", jugar)

 
# ==============================
# MENU PRINCIPAL - CONFIGURACIÓN
# ==============================
def elementos_menu(ventana_menu):
        C_menu = Canvas(ventana_menu, highlightthickness=0, width=ancho, height=alto)
        C_menu.place(x=0,y=0)

        # Fondo del menú
        imagenmenu_carga = Image.open("imagenes/fondomenu.png")
        imagenmenu_carga = imagenmenu_carga.resize((ancho,alto))
        imagenmenu_fondo = ImageTk.PhotoImage(imagenmenu_carga)
        C_menu.create_image(0, 0, image = imagenmenu_fondo, anchor="nw")
        C_menu.imagen = imagenmenu_fondo
 
        #Creacion de un botón para ir hacia atrás
        def atras_menu(event):
            ventana_menu.destroy()
        btn_atras_img = cargar_imagen('atras.png', 150, 100)
        btn_atras = C_menu.create_image(50,50, image = btn_atras_img)
        C_menu.tag_bind(btn_atras, "<Button-1>", atras_menu)
        C_menu.imagen1 = btn_atras_img
 
        #Entrada de nombre imagen
        img_nombre = cargar_imagen('nombre.png', 400, 300)
        C_menu.create_image(280,100, image = img_nombre)
        C_menu.image1 = img_nombre

        # ==============================
        # SELECCIONES
        # ==============================
        jugador_nombre = Entry(C_menu, width=10, font=("Pokemon Classic", 30))
        jugador_nombre.place(x=430, y=60)
 
        #Seleccion de Pokemons Imagen
        img_selpokemon = cargar_imagen('seleccion.png', 400, 300)
        C_menu.create_image(280,300, image = img_selpokemon)
        C_menu.image2 = img_selpokemon
 
        #Seleccion Avatares Imagen
        img_avatar = cargar_imagen('avatar.png', 400, 300)
        C_menu.create_image(1080,300, image = img_avatar)
        C_menu.image3 = img_avatar
 
        #Treeview de Avatares
        columna_avatar = ["nombre"]
        sel_avat= ttk.Treeview(C_menu, columns=columna_avatar)
        sel_avat.place(x=900, y=380, height=300)
 
        #Configuracion de columnas del avatar
        sel_avat.column("#0", width= 110, anchor="center")
        sel_avat.column("nombre", width= 250, anchor="center")
        sel_avat.heading("#0", text="", anchor="center")
        sel_avat.heading("nombre", text="PERSONAJES", anchor="center")
 
        sel_avat.insert("", "end", text="", image=dic_avatares["Azul"]["img_avatar"],           values=("Azul"))
        sel_avat.insert("", "end", text="", image=dic_avatares["Cintia"]["img_avatar"],         values=("Cintia"))
        sel_avat.insert("", "end", text="", image=dic_avatares["Erico"]["img_avatar"],          values=("Erico"))
        sel_avat.insert("", "end", text="", image=dic_avatares["Lance"]["img_avatar"],          values=("Lance"))
        sel_avat.insert("", "end", text="", image=dic_avatares["SoldadoR"]["img_avatar"], values=("SoldadoR"))
        sel_avat.imagenes = dic_avatares
 

        etq_avatar = Label(C_menu, text="", width=10, font=("Pokemon Classic", 25), bg="white")
        etq_avatar.place(relx=0.375, rely=0.4)

        #https://runebook.dev/en/docs/python/library/tkinter.ttk/tkinter.ttk.Treeview.focus
        # ==============================
        # FUNCIÓN SELECCIÓN AVATAR
        # ==============================
        def seleccion_avatar(event):
            avatar_seleccionado = sel_avat.focus()
            seleccion = sel_avat.item(avatar_seleccionado, "values")
            global avatar_pkmn
            avatar_pkmn = seleccion[0]
            etq_avatar.config(text=avatar_pkmn)
        sel_avat.bind("<<TreeviewSelect>>", seleccion_avatar)
 
        #TREEVIEW POKÉMON
        columna_pokes = ["nombre"]
        sel_poke = ttk.Treeview(C_menu, columns=columna_pokes, selectmode="extended")
        sel_poke.place(x=100, y=380, height=300)
 
        sel_poke.column("#0", width= 110, anchor="center")
        sel_poke.column("nombre", width= 250, anchor="center")
        sel_poke.heading("#0", text="", anchor="center")
        sel_poke.heading("nombre", text="POKEMON", anchor="center")
 
        diseno = ttk.Style()
        diseno.configure("Treeview", rowheight=90, font=("Pokemon Classic", 15))
        diseno.configure("Treeview.Heading", font=("Pokemon Classic", 15))
 
        # Insertar cada pokemon en el treeview
        imagenes_lista = []  
        for poke in lista_pokemons:
            sel_poke.insert("", "end", text="", image=poke.img_poke, values=(poke.nombre))
            imagenes_lista.append(poke.img_poke)
        sel_poke.imagenes = imagenes_lista
 
        #Seleccion del equipo del jugador
        global equipo_pkmn
        equipo_pkmn = []
        etq_equipo = Label(C_menu, text="", width=10, height=5, font=("Pokemon Classic", 25), bg="white")
        etq_equipo.place(relx=0.375, rely=0.5)
 
        # ==============================
        # FUNCIÓN SELECCIÓN EQUIPO JUGADOR
        # ==============================
        def seleccion_pokes(event):
            pokes_seleccionados = sel_poke.selection()
            for id in pokes_seleccionados:
                poke_val = sel_poke.item(id, "values")
                if poke_val:
                    nombrepokemon = poke_val[0]
                    if nombrepokemon not in equipo_pkmn:
                        equipo_pkmn.append(nombrepokemon)
                        
 
            if len(equipo_pkmn) > 3:
                equipo_pkmn.clear()
                messagebox.showwarning("ERROR", "Debes seleccionar solo 3 pokemons", parent=C_menu)
                sel_poke.selection_remove(sel_poke.selection())
 

        # ========================================
        # FUNCIÓN SELECCIÓN EQUIPO RANDOM MÁQUINA
        # ========================================
        #Seleccion del equipo y avatar maquina
        global equipo_maquina
        global avatar_maquina
        equipo_maquina = []
        avatar_maquina = []
 
        def seleccion_equipo_maquina():
            global equipo_maquina, avatar_maquina
            equipo_maquina = random.sample(lista_pokemons_pc, 3)
            avatar_maquina = random.choice(list(dic_avatares.keys()))
 
        def actualizar_label():
            global tarea
            etq_equipo.config(text="\n".join([pkmn.nombre if isinstance(pkmn, pokemon) else pkmn for pkmn in equipo_pkmn]))
            tarea = C_menu.after(100, actualizar_label)
        actualizar_label()
 
        sel_poke.bind("<<TreeviewSelect>>", seleccion_pokes)
 
        # ==============================
        # INICIAR BATALLA
        # ==============================
        def batalla(event):
            seleccion_equipo_maquina()
            global tarea, jugador_nombre_texto
            jugador_nombre_texto = jugador_nombre.get()
            if tarea:
                C_menu.after_cancel(tarea)
                tarea = None

            #Funcion de cambiar strings de los quipos a objetos
            indice = 0
            for p in equipo_pkmn:
                equipo_pkmn[indice] = dicc_pokemons[equipo_pkmn[indice]]
                indice += 1

            # ==============================
            # VERIFICACIÓN DE ENTRADAS
            # ==============================
            if avatar_pkmn and len(equipo_pkmn) == 3 and jugador_nombre.get() != "":
                ven_batalla = Toplevel()
                ven_batalla.attributes("-fullscreen", True)
                ven_batalla_config(ven_batalla)
            else:
                equipo_pkmn.clear()
                messagebox.showwarning(message="Has dejado algún campo vacío", parent=C_menu)
                sel_poke.selection_remove(sel_poke.selection())
            
            actualizar_label()

 
        img_batalla = cargar_imagen('batalla.png', 300, 200)
        btn_batalla = C_menu.create_image(680, 700, image=img_batalla)
        C_menu.tag_bind(btn_batalla, "<Button-1>", batalla)
        C_menu.imagenes = img_batalla
 
        # =============================================
        # VENTANA DE BATALLA - DISEÑO Y CONFIGURACIÓN
        # =============================================
        def ven_batalla_config(ven_batalla):
            global tarea
            if tarea:
                C_menu.after_cancel(tarea)
                tarea = None
            global equipo_pkmn, avatar_pkmn, avatar_maquina, equipo_maquina

            C_batalla = Canvas(ven_batalla, highlightthickness=0, width=ancho, height=alto)
            C_batalla.place(x=0,y=0)
            nombre_actual_txt = C_batalla.create_text(500,500, text=equipo_pkmn[0], fill="white", anchor="w")
 
            fondo_batalla_img = cargar_imagen('fondobatalla1.png', ancho, alto)
            C_batalla.create_image(0, 0, image=fondo_batalla_img, anchor="nw")
            C_batalla.imagenfondo = fondo_batalla_img
            
            #20 de abril progressbar https://youtu.be/Grbx15jRjQA
            estilo_barra = ttk.Style() #https://tkinterttkstyle.readthedocs.io/en/latest/simple/style-configure.html
            estilo_barra.theme_use('default')
            estilo_barra.configure('Barra_de_progreso.Horizontal.TProgressbar', background="Green", troughcolor="white", bordercolor="white", borderwidth=5, thickness= 510)


            # Mostrar primer pokemon del jugador (espalda) y su avatar
            pkmn_batalla = C_batalla.create_image(350, 630,image=equipo_pkmn[0].img_poke_espalda, anchor="center", tags="pokemon")
            C_batalla.create_image(130, 650, image=dic_avatares[avatar_pkmn]["img_avatar_batalla"])
 
            # Mostrar primer pokemon de la máquina (frente) y su avatar
            pkmn_maquina_batalla = C_batalla.create_image(1000, 400,image=equipo_maquina[0].img_poke_maquina,anchor="center")
            C_batalla.create_image(1200, 400,image=dic_avatares[avatar_maquina]["img_avatar_batalla"])
            

            #Info del pokemon Jugador
            C_batalla.create_rectangle(30, 430, 430, 530, fill="#1a1a2e", outline="#CDEB2F", width=2)
            C_batalla.create_text(45, 448, text="TU POKÉMON", font=("Pokemon Classic", 9), fill="#CDEB2F", anchor="w")
            nombre_actual_txt = C_batalla.create_text(45, 472, text=equipo_pkmn[0].nombre, font=("Pokemon Classic", 14), fill="white", anchor="w") #Necesita actualizar
            vida_pokemon = ttk.Progressbar(C_batalla, orient=HORIZONTAL, length=300, style='Barra_de_progreso.Horizontal.TProgressbar', maximum=equipo_pkmn[0].vida_llena, value=equipo_pkmn[0].vida)
            vida_pokemon.place(x=90, y=490, height=35)
            C_batalla.create_text(45, 505, text="HP", font=("Pokemon Classic", 11), fill="#2FEB45", anchor="w")
            Puntaje_txt = C_batalla.create_text(200, 446, text="Puntaje:", font=("Pokemon Classic", 14), fill="#CDEB2F", anchor="w")
            Puntaje = C_batalla.create_text(350, 446, text=puntaje, font=("Pokemon Classic", 14), fill="#CDEB2F", anchor="w")

            #Info del pokemon Maquina
            C_batalla.create_rectangle(930, 150, 1330, 250, fill="#1a1a2e", outline="#CDEB2F", width=2)
            C_batalla.create_text(950, 170, text="POKEMON PC", font=("Pokemon Classic", 9), fill="#CDEB2F", anchor="w")
            maquina_actual_txt = C_batalla.create_text(950, 192, text=equipo_maquina[0].nombre, font=("Pokemon Classic", 14), fill="white", anchor="w") #Necesita actualizar
            vida_pokemon_pc = ttk.Progressbar(C_batalla, orient=HORIZONTAL, length=300, style='Barra_de_progreso.Horizontal.TProgressbar', maximum=equipo_pkmn[0].vida_llena, value=equipo_pkmn[0].vida)
            vida_pokemon_pc.place(x=1000, y=210, height=35)
            C_batalla.create_text(950, 220, text="HP", font=("Pokemon Classic", 11), fill="#2FEB45", anchor="w")

            C_batalla.create_rectangle( 730, 630, 1130, 730, fill="", outline="#b8860b", width=5)
            C_batalla.create_rectangle(734, 634, 1126, 726, fill="", outline="#FFD700", width=2)
            

            def actualizar_todo():
                if equipo_pkmn:
                    C_batalla.itemconfig(nombre_actual_txt, text=equipo_pkmn[0].nombre)
                    btn_pelea.config(text=equipo_pkmn[0].ataques)
                if equipo_maquina:
                    C_batalla.itemconfig(maquina_actual_txt, text=equipo_maquina[0].nombre)

            # ========================
            # FUNCIÓN CAMBIAR POKEMON
            # ========================
            def cambiar_pkmn():
                cambia_pkmn = Toplevel()
                cambia_pkmn.attributes("-fullscreen", True)
                C_cambio = Canvas(cambia_pkmn, highlightthickness=0, width=ancho, height=alto, bg='white')
                C_cambio.place(x=0,y=0)
                fondo_cambio_img = cargar_imagen('cambio2.png', ancho, alto)
                C_cambio.create_image(0, 0, image=fondo_cambio_img, anchor="nw")
                C_cambio.imagenfondo = fondo_cambio_img
                
                def borra_e_inserta(nombre):
                    equipo_pkmn.remove(nombre)
                    equipo_pkmn.insert(0, nombre)
                    vida_pokemon['value'] = equipo_pkmn[0].vida
                    if len(equipo_maquina) > 0:
                        vida_pokemon_pc['value'] = equipo_maquina[0].vida
                        vida_pokemon_pc['maximum'] = equipo_maquina[0].vida_llena
                        vida_pokemon['value'] = equipo_pkmn[0].vida
                        vida_pokemon['maximum'] = equipo_pkmn[0].vida_llena
                        C_cambio.destroy()
                        actualizar_todo()

                    C_batalla.itemconfig(pkmn_batalla, image=nombre.img_poke_espalda)
                    cambia_pkmn.destroy()
                    C_cambio.destroy()

 
                ytamaño = 83
                ypokemon = 100
                for nombre in equipo_pkmn[0:]:
                    C_cambio.create_image(485, ypokemon, image=nombre.img_poke)
                    btn_cambio = Button(cambia_pkmn, text=nombre.nombre, command=lambda p=nombre: borra_e_inserta(p), bg="#CDEB2F", width=15, font=("Pokemon Classic", 15), bd=0, highlightthickness=0, relief="flat")
                    btn_cambio.place(x=570, y=ytamaño)
                    ytamaño += 140
                    ypokemon += 140 

            btn_cambiar_pokemon = Button(C_batalla, text="🔄 CAMBIAR", font=("Press Start 2P", 20), bg="#FFD700", fg="#000000", activebackground="#FFC200", activeforeground="#000000", relief="flat", bd=0, cursor="hand2", command=cambiar_pkmn)
            btn_cambiar_pokemon.place(x=750, y=650)
 
            # ==============================
            # FUNCIONES DE COMBATE
            # ==============================

            # ==============================
            # FUNCIONES DE ATAQUE JUGADOR
            # ==============================
            def ataque_jugador(poke, pokepc):
                global puntaje, jugador_nombre_texto
                
                poke[0].atacar(pokepc[0])
                vida_pokemon['value'] = poke[0].vida      
                vida_pokemon_pc['value'] = pokepc[0].vida
                if pokepc[0].sigue_vivo():
                    return
                else:
                    puntaje +=1
                    C_batalla.itemconfig(Puntaje, text=puntaje)
                    pokepc[0].vida = pokepc[0].vida_llena
                    pokemon_muerto = pokepc.pop(0)
                    poke.append(pokemon_muerto)
                    actualizar_todo()


                    if len(pokepc) == 0:
                        C_batalla.destroy()
                        victoria(jugador_nombre_texto, puntaje)
                        ven_batalla.destroy()
                        return
                    
                    if len(pokepc) > 0:
                        vida_pokemon_pc['maximum'] = pokepc[0].vida_llena
                        vida_pokemon_pc['value'] = pokepc[0].vida
                        C_batalla.itemconfig(pkmn_maquina_batalla, image=pokepc[0].img_poke_maquina)
                        actualizar_todo()


            # ==============================
            # FUNCIONES DE ATAQUE MÁQUINA
            # ==============================
            def ataque_maquina(poke, pokepc):
                pokepc[0].atacar(poke[0])
                vida_pokemon['value'] = poke[0].vida      
                vida_pokemon_pc['value'] = pokepc[0].vida
                if poke[0].sigue_vivo():
                    return
                else:
                    poke[0].vida = poke[0].vida_llena
                    pokemon_muerto = poke.pop(0)
                    pokepc.append(pokemon_muerto)

                    if len(poke) == 0:
                        C_batalla.destroy()
                        pierdes()
                        ven_batalla.destroy()
                        return
                    
                    if len(poke) > 0:
                        vida_pokemon['maximum'] = poke[0].vida_llena
                        vida_pokemon['value'] = poke[0].vida
                        vida_pokemon_pc['value'] = pokepc[0].vida
                        cambiar_pkmn()
                        C_batalla.itemconfig(pkmn_batalla, image=poke[0].img_poke_espalda)
                        actualizar_todo()

            # ==============================
            # FUNCIONES DE PELEA GENERAL
            # ==============================
            def pelea(poke, pokepc):
                
                if len(pokepc) == 0 or len(poke) == 0:
                    if len(poke) == 0:
                        messagebox.showwarning("Has Perdido")
                    elif len(pokepc) == 0:
                        messagebox.showwarning("Has Ganado")
                        equipo_pkmn.clear()
                        equipo_maquina.clear()
                    return
                    

                vida_pokemon['maximum'] = poke[0].vida_llena
                vida_pokemon_pc['maximum'] = pokepc[0].vida_llena 
                vida_pokemon['value'] = poke[0].vida
                vida_pokemon_pc['value'] = pokepc[0].vida
                if poke[0].velocidad > (pokepc[0]).velocidad:
                    pokemonpc_actual = pokepc[0]
                    ataque_jugador(poke, pokepc)
                    if pokepc and pokepc[0] is pokemonpc_actual and pokepc[0].sigue_vivo():
                        C_batalla.after(1000, lambda: ataque_maquina(poke, pokepc))
                elif pokepc[0].velocidad > (poke[0]).velocidad:
                    pokemon_jugador_actual = poke[0]
                    ataque_maquina(poke, pokepc)
                    if poke[0] is pokemon_jugador_actual and poke[0].sigue_vivo():
                        C_batalla.after(1000, lambda: ataque_jugador(poke, pokepc))
                else:
                    pokemonpc_actual = pokepc[0]
                    ataque_jugador(poke, pokepc)
                    if pokepc and pokepc[0] is pokemonpc_actual and pokepc[0].sigue_vivo():
                        C_batalla.after(1000, lambda: ataque_maquina(poke, pokepc))
                
            btn_pelea = Button(C_batalla,text=equipo_pkmn[0].ataques, font=("Press Start 2P", 20), bg="#FFD700", fg="#000000", activebackground="#FFC200", activeforeground="#000000", relief="flat", bd=0, cursor="hand2",command=lambda: pelea(equipo_pkmn, equipo_maquina))
            btn_pelea.place(x=950, y=650)
            
# ==============================
# VICTORIA
# ==============================
def victoria(nombre_jugador, puntaje_final):
    ven_victoria = Toplevel()
    ven_victoria.attributes("-fullscreen", True)

    #Canvas principal de Ventana Victoria y fondo
    C_final = Canvas(ven_victoria, highlightthickness=0, width=ancho, height=alto)
    C_final.place(x=0, y=0)
    imagen_victoria_carga = Image.open("imagenes/fondo_final.png")
    imagen_victoria_carga = imagen_victoria_carga.resize((ancho,alto))
    imagenvictoria_fondo = ImageTk.PhotoImage(imagen_victoria_carga)
    C_final.create_image(0, 0, image = imagenvictoria_fondo, anchor="nw")
    C_final.imagenfondo = imagenvictoria_fondo


    with open("Ranking.txt", "a", encoding="utf-8") as rank:
        rank.write(f"{puntaje_final},{nombre_jugador},{avatar_pkmn}\n")

    with open("Ranking.txt", "r", encoding="utf-8") as ranking:
        texto_ranking = ranking.readlines()
        matriz = []
        for linea in texto_ranking:
            elementos = linea.strip().split(",")
            elementos[0] = int(elementos[0])
            matriz.append(elementos)
        matriz.sort(reverse=True)


    diseno = ttk.Style()
    diseno.configure("Treeview", rowheight=90, font=("Pokemon Classic", 15))
    diseno.configure("Treeview.Heading", font=("Pokemon Classic", 15))
    columnas = ["nombre", "puntaje"]
    ranking= ttk.Treeview(C_final, columns=columnas)
    ranking.place(x=800, y=200, height=500)

    ranking.column("#0", width=150, anchor="center")
    ranking.column("nombre", width=200, anchor="center")
    ranking.column("puntaje", width=150, anchor="center")
    ranking.heading("#0", text="Avatar")
    ranking.heading("nombre", text="Nombre")
    ranking.heading("puntaje", text="Puntos")

    imagenes = []
    for elemento in matriz[:10]:
        imagen = cargar_imagen(f"{elemento[2]}.png", 90, 90)
        imagenes.append(imagen)
        ranking.insert("", "end", image=imagen, values=(elemento[1], elemento[0]))
    ranking.imagenes = imagenes

    #Elementos visuales de la ventana
    imagen_ganaste = cargar_imagen("ganaste.png", 600, 500)
    C_final.create_image(400, 130, image=imagen_ganaste)
    C_final.imagenganaste = imagen_ganaste

    imagen_ranking = cargar_imagen("ranking.png", 400, 300)
    C_final.create_image(1000, 130, image=imagen_ranking)
    C_final.imagenranking = imagen_ranking

    C_final.create_image(420, 370, image=dic_avatares[avatar_pkmn]["img_avatar_ganador"])
    C_final.imagenavat = dic_avatares[avatar_pkmn]["img_avatar_ganador"]

    C_final.create_text(130, 550, text="Equipo ganador", fill="#FFE342", font=("Pokemon Classic", 30), anchor="w")
    x = 100
    for pkmn in equipo_pkmn:
        C_final.create_image(x, 650, image= pkmn.img_poke)
        x+= 100
    ven_victoria.after(10000, ven_victoria.destroy)
    jugador_nombre_texto
    equipo_pkmn.clear()
     

# ==============================
# DERROTA
# ==============================
def pierdes():
    ven_pierdes = Toplevel()
    ven_pierdes.attributes("-fullscreen", True)

    #Canvas principal de Ventana Pierdes y fondo
    C_final = Canvas(ven_pierdes, highlightthickness=0, width=ancho, height=alto)
    C_final.place(x=0, y=0)
    imagen_victoria_carga = Image.open("imagenes/fondo_final.png")
    imagen_victoria_carga = imagen_victoria_carga.resize((ancho,alto))
    imagenvictoria_fondo = ImageTk.PhotoImage(imagen_victoria_carga)
    C_final.create_image(0, 0, image = imagenvictoria_fondo, anchor="nw")
    C_final.imagenfondo = imagenvictoria_fondo


    with open("Ranking.txt", "r", encoding="utf-8") as ranking:
        texto_ranking = ranking.readlines()
        matriz = []
        for linea in texto_ranking:
            elementos = linea.strip().split(",")
            elementos[0] = int(elementos[0])
            matriz.append(elementos)
        matriz.sort(reverse=True)


    diseno = ttk.Style()
    diseno.configure("Treeview", rowheight=90, font=("Pokemon Classic", 15))
    diseno.configure("Treeview.Heading", font=("Pokemon Classic", 15))
    columnas = ["nombre", "puntaje"]
    ranking = ttk.Treeview(C_final, columns=columnas)
    ranking.place(x=800, y=200, height=500)

    ranking.column("#0", width=150, anchor="center")
    ranking.column("nombre", width=200, anchor="center")
    ranking.column("puntaje", width=150, anchor="center")
    ranking.heading("#0", text="Avatar")
    ranking.heading("nombre", text="Nombre")
    ranking.heading("puntaje", text="Puntos")

    imagenes = []
    for elemento in matriz[:10]:
        imagen = cargar_imagen(f"{elemento[2]}.png", 90, 90)
        imagenes.append(imagen)
        ranking.insert("", "end", image=imagen, values=(elemento[1], elemento[0]))
    ranking.imagenes = imagenes

    #Elementos visuales de la ventana
    imagen_ganaste = cargar_imagen("perdiste.png", 600, 500)
    C_final.create_image(400, 130, image=imagen_ganaste)
    C_final.imagenganaste = imagen_ganaste

    imagen_ranking = cargar_imagen("ranking.png", 400, 300)
    C_final.create_image(1000, 130, image=imagen_ranking)
    C_final.imagenranking = imagen_ranking

    C_final.create_image(420, 370, image=dic_avatares[avatar_pkmn]["img_avatar_ganador"])
    C_final.imagenavat = dic_avatares[avatar_pkmn]["img_avatar_ganador"]

    C_final.create_text(130, 550, text="Equipo Perdedor 😆", fill="#FFE342", font=("Pokemon Classic", 30), anchor="w")
    x = 100
    for pkmn in equipo_pkmn:
        C_final.create_image(x, 650, image= pkmn.img_poke)
        x+= 100
    ven_pierdes.after(10000, ven_pierdes.destroy)
    equipo_pkmn.clear()
    
# ==============================
# EJECUCION PRINCIPAL
# ==============================
ventana_prin.mainloop()
