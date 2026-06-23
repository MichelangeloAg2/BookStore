#Importare le librerie Flask
from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.utils import secure_filename
import os
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
import math

#Importare il modulo per la connessione al DB-MySQL
import mysql.connector

#Inizializza l'applicazione Flask
app = Flask(__name__, template_folder='templates')
app.secret_key = "bookstore_secret_key"
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


"""Creare il DB e le tabelle per il software.
Funzione per creare il Database e le tabelle se non esistono"""

def create_database():
    try:
        #Connessione al server MySQLper eseguire la query
        connection = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="",
            port=3306
        )
        #creazione del cursore per eseguire la query
        cursor = connection.cursor()

        #Creazione Query per creare il DB se non esiste
        cursor.execute("CREATE DATABASE IF NOT EXISTS libreria")

        #Query per la creazione delle tabelle SE non esistono
        #Richiamiamo oggetto cursor.
        cursor.execute("USE libreria")
        cursor.execute("CREATE TABLE IF NOT EXISTS libri (id INT AUTO_INCREMENT PRIMARY KEY, titolo VARCHAR (255), autore VARCHAR(255), genere VARCHAR(255), descrizione TEXT, copertina VARCHAR(255), prezzo DECIMAL (10,2))")
        cursor.execute("CREATE TABLE IF NOT EXISTS utenti (id INT AUTO_INCREMENT PRIMARY KEY, nome VARCHAR (25), password VARCHAR(50))")
        cursor.execute("CREATE TABLE IF NOT EXISTS eventi (id INT AUTO_INCREMENT PRIMARY KEY, titolo VARCHAR (25), descrizione TEXT, data_evento DATE, luogo VARCHAR(255), immagine VARCHAR(255))")
        cursor.execute("CREATE TABLE IF NOT EXISTS workshop (id INT AUTO_INCREMENT PRIMARY KEY, titolo VARCHAR(50), descrizione TEXT, data_workshop DATE, luogo VARCHAR(255), immagine VARCHAR(255))")
        cursor.execute("CREATE TABLE IF NOT EXISTS vendite (id INT AUTO_INCREMENT PRIMARY KEY, libro_id INT, quantita INT, data_vendita DATE, FOREIGN KEY (libro_id) REFERENCES libri(id), prezzo_unitario DECIMAL(10,2))")
        cursor.execute("CREATE TABLE IF NOT EXISTS ingressi (id INT AUTO_INCREMENT PRIMARY KEY, data_ingresso DATE, numero_clienti INT)")
        cursor.execute("CREATE TABLE IF NOT EXISTS carousel_home( id INT AUTO_INCREMENT PRIMARY KEY, libro_id INT, ordine_visualizzazione INT,FOREIGN KEY(libro_id) REFERENCES libri(id));")
        #Conferma delle modifiche al DB
        connection.commit()
        #Chiudi la connessione al DB
        cursor.close()
        connection.close()

        print("Database e tabelle creati con successo!")
    except Exception as e:
        print("Si è verificato un errore durante la creazione del DB:", e)

#Esecuzione della funzione per creare il DB e le tabelle a esso associate
create_database()

#Configurazione della connessione al DB
db = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="",
    database="libreria",
    port=3306
)

#Creazione del cursore per eseguire le query sull'oggetto DB
cursor = db.cursor()

#Vista per la visualizzazione della pagina index
@app.route("/")
def index():
    print("INDEX CHIAMATA")

    cursor.execute("SELECT * FROM libri")
    libri = cursor.fetchall()
    #DIV per il top seller
    cursor.execute(" SELECT libri.titolo, libri.copertina, libri.descrizione, libri.prezzo,  SUM(vendite.quantita) AS totale FROM vendite JOIN libri ON libri.id = vendite.libro_id GROUP BY libri.id ORDER BY totale DESC LIMIT 1")
    top_seller = cursor.fetchone()

    #DIV per il libro del mese
    cursor.execute("SELECT libri.* FROM libro_del_mese JOIN libri ON libri.id = libro_del_mese.libro_id ORDER BY anno DESC, mese DESC LIMIT 1")
    libro_mese = cursor.fetchone()

    #DIV per il carousel
    cursor.execute(" SELECT libri.titolo, libri.copertina FROM carousel_home JOIN libri ON libri.id = carousel_home.libro_id ORDER BY carousel_home.ordine_visualizzazione")

    carousel_libri = cursor.fetchall()

    #DIV per il BookClub
    # BOOKCLUB
    cursor.execute(
        " SELECT book_club.id, libri.id, libri.titolo, libri.copertina, libri.descrizione, book_club.data_incontro, book_club.orario, book_club.luogo FROM book_club JOIN libri ON libri.id = book_club.libro_id LIMIT 1 ")

    book_club = cursor.fetchone()

    return render_template(
        "public/index.html",libri=libri,top_seller=top_seller, libro_mese=libro_mese, carousel_libri=carousel_libri, book_club=book_club)

#Vista per la visualizzazione della pagina degli eventi
@app.route('/eventi')
def eventi():
    cursor.execute("SELECT * FROM eventi ORDER BY data_evento")
    eventi = cursor.fetchall()
    return render_template("public/eventi.html", eventi = eventi)

#Vista per la pagina La Nostra Storia
@app.route('/storia')
def storia():
    return render_template("public/storia.html")


#Vista per la pagina dei Workshop
@app.route('/workshop')
def workshop():
    cursor.execute("SELECT * FROM workshop ORDER BY data_workshop")
    workshops = cursor.fetchall()

    return render_template("public/workshop.html", workshops=workshops)

#Vista per la pagina dei contatti
@app.route('/contatti')
def contatti():
    return render_template("public/contatti.html")

"""
AREA AMMINISTAZIONE DEL SITO. 
Qui si può trovare la pagina di login, la dashboard e i blocchi di codice per l'amministrazione. 
"""
#Route per il Login

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        nome=request.form['nome']
        password=request.form['password']

        print(nome)
        print(password)

        cursor.execute("SELECT * FROM utenti WHERE nome=%s AND password=%s",
                       (nome, password)
                       )
        utente = cursor.fetchone()
        print(utente)
        if utente:
            session['logged_in'] = True
            session['nome'] = nome

            return redirect(url_for('admin'))
        else:
            print("Utente non trovato")
            return render_template('admin/login.html', errore="Credenziali non valide")
    return render_template('admin/login.html')


#Route per il Logout

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/admin')
def admin():
    sezione_attiva = request.args.get(
        'sezione',
        'dashboard'
    )

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    # LIBRI + PAGINAZIONE

    ricerca = request.args.get('q', '')
    genere = request.args.get('genere', '')

    pagina = int(request.args.get('pagina', 1))
    per_pagina = 10

    offset = (pagina - 1) * per_pagina

    # COUNT LIBRI

    query_count = "SELECT COUNT(*) FROM libri WHERE (titolo LIKE %s OR autore LIKE %s)"

    valori_count = [ f"%{ricerca}%", f"%{ricerca}%" ]

    if genere:
        query_count += " AND genere=%s"
        valori_count.append(genere)

    cursor.execute( query_count, tuple(valori_count))

    totale_libri_db = cursor.fetchone()[0]
    print("TOTALE LIBRI DB =", totale_libri_db)
    print("PER PAGINA =", per_pagina)

    # LIBRI PAGINATI

    query = " SELECT * FROM libri WHERE (titolo LIKE %s OR autore LIKE %s) "

    valori = [f"%{ricerca}%", f"%{ricerca}%"]

    if genere:
        query += " AND genere=%s"
        valori.append(genere)

    query += " LIMIT %s OFFSET %s"

    valori.append(per_pagina)
    valori.append(offset)

    cursor.execute( query, tuple(valori))

    libri = cursor.fetchall()

    totale_pagine = math.ceil( totale_libri_db / per_pagina) if totale_libri_db > 0 else 1

    #EVENTI
    cursor.execute("SELECT * FROM eventi ORDER BY data_evento")
    eventi = cursor.fetchall()

    #WORKSHOP
    cursor.execute("SELECT * FROM workshop ORDER BY data_workshop")
    workshops = cursor.fetchall()

    #VENDITE
    cursor.execute(""" SELECT  libri.titolo, SUM(vendite.quantita) AS totale FROM vendite JOIN libri ON libri.id = vendite.libro_id GROUP BY libri.id ORDER BY totale DESC LIMIT 1 """)
    top = cursor.fetchone()

    if top:
        top_seller = top[0]
    else:
        top_seller = "Nessun dato"

    #INCASSI
    cursor.execute("""SELECT SUM( quantita * prezzo_unitario ) FROM vendite""")
    incasso = cursor.fetchone()

    #SCONTRINO MEDIO
    cursor.execute("""SELECT AVG( quantita * prezzo_unitario ) FROM vendite""")
    media= cursor.fetchone()
    scontrino_medio = round(media[0], 2) if media and media[0] is not None else 0

    #INCASSO TOTALE
    cursor.execute("""
    SELECT SUM(quantita * prezzo_unitario)
    FROM vendite
    WHERE MONTH(data_vendita) = 5
    AND YEAR(data_vendita) = 2026
    """)
    risultato = cursor.fetchone()

    incasso_totale= round(risultato[0], 2) if risultato[0] else 0

    #TOP SELLER
    cursor.execute("SELECT libri.titolo, SUM(vendite.quantita) as totale FROM vendite JOIN libri ON libri.id = vendite.libro_id GROUP BY libri.id ORDER BY totale DESC LIMIT 1")
    top = cursor.fetchone()
    top_seller = top[0] if top else "Nessun dato"

    #LOW SELLER
    cursor.execute("SELECT libri.titolo, SUM(vendite.quantita) AS totale FROM vendite JOIN libri ON libri.id = vendite.libro_id GROUP BY libri.id ORDER BY totale ASC LIMIT 1")

    low = cursor.fetchone()

    if low:
        low_seller = low[0]
        low_vendite = low[1]
    else:
        low_seller = "Nessun dato"
        low_vendite = 0

    # TOTALE INGRESSI

    cursor.execute("SELECT SUM(numero_clienti) FROM ingressi WHERE MONTH(data_ingresso)=5 AND YEAR(data_ingresso)=2026 ")

    tot_ingressi = cursor.fetchone()[0] or 0

    # TOTALE SCONTRINI

    cursor.execute("""SELECT COUNT(*) FROM vendite WHERE MONTH(data_vendita)=5 AND YEAR(data_vendita)=2026""")

    tot_scontrini = cursor.fetchone()[0] or 0
    totale_vendite = tot_scontrini

    # CONVERSION RATE

    if tot_ingressi > 0:
        conversion_rate = round((tot_scontrini / tot_ingressi) * 100,2 )
    else:
        conversion_rate = 0


    #VENDITE GIORNALIERE
    cursor.execute(" SELECT DAY(data_vendita), SUM(quantita * prezzo_unitario) FROM vendite WHERE MONTH(data_vendita)=5 AND YEAR(data_vendita)=2026 GROUP BY DAY(data_vendita) ORDER BY DAY(data_vendita) ")
    vendite_giornaliere = cursor.fetchall()
    giorni = []
    incassi = []

    for riga in vendite_giornaliere:
        giorni.append(riga[0])
        incassi.append(float(riga[1]))

    #SEZIONE HOMEPAGE-CAROUSEL
    cursor.execute(" SELECT carousel_home.id, libri.titolo, libri.copertina, carousel_home.ordine_visualizzazione FROM carousel_home JOIN libri ON libri.id = carousel_home.libro_id ORDER BY ordine_visualizzazione")

    carousel = cursor.fetchall()

    #SEZIONE BOOKCLUB
    cursor.execute(" SELECT book_club.id, libri.id,libri.titolo,libri.copertina,libri.descrizione, book_club.data_incontro,book_club.orario,book_club.luogo FROM book_club JOIN libri ON libri.id = book_club.libro_id LIMIT 1")

    book_club = cursor.fetchone()


    # MACHINE LEARNING

    cursor.execute("SELECT libri.id, libri.titolo,libri.genere, libri.prezzo, SUM(vendite.quantita) as vendite FROM libri JOIN vendite ON libri.id = vendite.libro_id GROUP BY libri.id ")

    dati = cursor.fetchall()

    # Codifica generi

    mappa_generi = {
        "Fantasy": 1,
        "Romanzo": 2,
        "Giallo": 3,
        "Horror": 4,
        "Noir": 5
    }

    X = []
    y = []

    for libro in dati:
        genere = libro[2]
        prezzo = float(libro[3])
        vendite = int(libro[4])

        genere_codificato = mappa_generi.get(genere, 0)

        X.append([prezzo,genere_codificato])
        if vendite >= 25:
            y.append(1)
        else:
            y.append(0)

    # Addestramento

    X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42 )

    model = DecisionTreeClassifier(max_depth=3, random_state=42)

    model.fit(X_train, y_train)

    accuracy = model.score(X_test, y_test)

    # Probabilità di successo

    probabilita = model.predict_proba(X)

    candidati = []

    for i in range(len(dati)):
        id_libro = dati[i][0]
        titolo = dati[i][1]

        score = probabilita[i][1]

        candidati.append( (id_libro, titolo,score))

    # Ordinamento per probabilità

    candidati.sort( key=lambda x: x[2], reverse=True )

    # Esclusione del top seller

    titolo_ml = "Nessun suggerimento"

    if len(candidati) > 1:

        titolo_ml = candidati[1][1]

    elif len(candidati) == 1:

        titolo_ml = candidati[0][1]

    score_ml = round(candidati[1][2] * 100, 2) if len(candidati) > 1 else 0

    totale_libri = totale_libri_db
    totale_eventi = len(eventi)
    totale_workshops = len(workshops)
    totale_vendite = tot_scontrini

    return render_template('admin/dashboard.html', libri=libri, eventi=eventi, workshops=workshops,
                           totale_libri=totale_libri, totale_eventi=totale_eventi, totale_workshops=totale_workshops,
                           totale_vendite=totale_vendite, incasso_totale=incasso_totale,
                           top_seller=top_seller, scontrino_medio=scontrino_medio, conversion_rate=conversion_rate,
                           giorni=giorni, incassi=incassi,  titolo_ml=titolo_ml, accuracy=round(accuracy * 100, 2),
                           low_seller = low_seller,low_vendite = low_vendite, pagina=pagina, totale_pagine=totale_pagine,
                           sezione_attiva=sezione_attiva, carousel=carousel, book_club=book_club,)


#Vista per aggiunta di un nuovo libro
@app.route('/admin/libri/aggiungi', methods=['POST'])
def aggiungi_libro():

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    titolo = request.form['titolo'].strip()
    autore = request.form['autore'].strip()
    genere = request.form['genere'].strip()
    descrizione = request.form['descrizione'].strip()

    if not titolo:
        return "Titolo obbligatorio"

    if not autore:
        return "Autore obbligatorio"

    copertina = ""

    # URL immagine

    if request.form.get('copertina_url'):
        copertina = request.form['copertina_url']

    # Upload file

    file = request.files.get('copertina_file')

    if file and file.filename:

        filename = secure_filename(file.filename)

        file.save(os.path.join(app.config['UPLOAD_FOLDER'],filename))

        copertina = f"/static/uploads/{filename}"

    cursor.execute("""INSERT INTO libri(titolo, autore, genere, descrizione,copertina )VALUES(%s,%s,%s,%s,%s)""",(titolo, autore, genere, descrizione, copertina))
    db.commit()

    return redirect(url_for('admin', sezione='libri'))

#Vista per la modifica di un libro
@app.route('/admin/libri/modifica/<int:id>',methods=['POST'])
def modifica_libro(id):

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    titolo = request.form['titolo']
    autore = request.form['autore']
    genere = request.form['genere']
    descrizione = request.form['descrizione']
    prezzo = request.form['prezzo']


    if titolo.strip() == "":
        return "Titolo obbligatorio"

    if autore.strip() == "":
        return "Autore obbligatorio"

    # Recupero copertina attuale

    cursor.execute("SELECT copertina FROM libri WHERE id=%s", (id,) )
    risultato = cursor.fetchone()
    copertina = risultato[0] if risultato else ""

    # Nuovo upload eventuale
    file = request.files.get('copertina_file')

    if file and file.filename:
         filename = secure_filename(file.filename)

         file.save( os.path.join( app.config['UPLOAD_FOLDER'],filename ) )
         copertina = f"/static/uploads/{filename}"

    cursor.execute(""" UPDATE libri SET titolo=%s, autore=%s, genere=%s, descrizione=%s,copertina=%s, prezzo=%s  WHERE id=%s """,( titolo, autore, genere, descrizione, copertina, prezzo, id ) )

    db.commit()

    return redirect(url_for('admin', sezione='libri'))
#Vista per l'eliminazione del libro
@app.route(
    '/admin/libri/elimina/<int:id>',methods=['POST'])
def elimina_libro(id):

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    cursor.execute("DELETE FROM libri WHERE id=%s",(id,))

    db.commit()

    return redirect(url_for('admin', sezione='libri'))


#Route per EVENTI
#Vista per l'aggiunta di un evento
@app.route('/admin/eventi/aggiungi', methods=['POST'])
def aggiungi_evento():

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    titolo = request.form['titolo']
    data_evento = request.form['data_evento']
    luogo = request.form['luogo']
    descrizione = request.form['descrizione']

    if not titolo.strip():
        return "Titolo obbligatorio"

    immagine = ""

    file = request.files.get('img_evento')

    if file and file.filename:

        filename = secure_filename(file.filename)

        file.save( os.path.join( app.config['UPLOAD_FOLDER'], filename ))

        immagine = f"/static/uploads/{filename}"

    cursor.execute("""INSERT INTO eventi ( titolo,data_evento,luogo,descrizione,immagine) VALUES (%s,%s,%s,%s,%s)""",( titolo, data_evento, luogo, descrizione, immagine ) )

    db.commit()

    return redirect(url_for('admin', sezione='eventi'))

#Vista per la modifica di un evento
@app.route('/admin/eventi/modifica/<int:id>', methods=['POST'])
def modifica_evento(id):

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    titolo = request.form['titolo']
    data_evento = request.form['data_evento']
    descrizione = request.form['descrizione']
    luogo = request.form['luogo']

    if not titolo.strip():
        return "Titolo obbligatorio"

    if not descrizione.strip():
        return "Descrizione obbligatoria"

    if not luogo.strip():
        return "Luogo obbligatorio"

    if not data_evento:
        return "Data obbligatoria"

    # Recupero immagine attuale

    cursor.execute("SELECT immagine FROM eventi WHERE id=%s", (id,) )

    risultato = cursor.fetchone()

    immagine = risultato[0] if risultato else ""

    # Controllo se è stato caricato un nuovo file

    file = request.files.get('img_evento')

    if file and file.filename:

        filename = secure_filename(file.filename)

        file.save(os.path.join( app.config['UPLOAD_FOLDER'],filename))
        immagine = f"/static/uploads/{filename}"

    cursor.execute( """UPDATE eventi SET titolo=%s, descrizione=%s, data_evento=%s,immagine=%s, luogo=%s
        WHERE id=%s """,( titolo,descrizione, data_evento,immagine,luogo, id))

    db.commit()

    return redirect(url_for('admin', sezione='eventi'))


#Vista per l'eliminazione di un evento
@app.route( '/admin/eventi/elimina/<int:id>',methods=['POST'])
def elimina_evento(id):

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    cursor.execute("DELETE FROM eventi WHERE id=%s",(id,))

    db.commit()

    return redirect(url_for('admin'))

#Route per i Workshop
@app.route('/admin/workshop/aggiungi', methods=['POST'])
def aggiungi_workshop():

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    titolo = request.form['titolo']
    data_workshop = request.form['data_workshop']
    luogo = request.form['luogo']
    descrizione = request.form['descrizione']

    if not titolo.strip():
        return "Titolo obbligatorio"

    if not descrizione.strip():
        return "Descrizione obbligatoria"

    if not luogo.strip():
        return "Luogo obbligatorio"

    if not data_workshop:
        return "Data obbligatoria"


    immagine = ""
    file = request.files.get('img_workshop')
    if file and file.filename:
        filename = secure_filename(file.filename)
        file.save( os.path.join(app.config['UPLOAD_FOLDER'], filename) )
        immagine = f"/static/uploads/{filename}"

    cursor.execute("""INSERT INTO workshop(titolo, data_workshop,luogo,descrizione,immagine) VALUES (%s,%s,%s,%s,%s)""",
        (titolo,data_workshop,luogo,descrizione,immagine))

    db.commit()

    return redirect(url_for('admin', sezione='workshop'))

#Vista per la modifica dei Workshop
@app.route('/admin/workshop/modifica/<int:id>', methods=['POST'])
def modifica_workshop(id):

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    titolo = request.form['titolo']
    data_workshop = request.form['data_workshop']
    luogo = request.form['luogo']
    descrizione = request.form['descrizione']


    if not titolo.strip():
        return "Titolo obbligatorio"

    if not descrizione.strip():
        return "Descrizione obbligatoria"

    if not luogo.strip():
        return "Luogo obbligatorio"

    if not data_workshop:
        return "Data obbligatoria"

    # Recupero immagine attuale

    cursor.execute("SELECT immagine FROM workshop WHERE id=%s", (id,) )

    risultato = cursor.fetchone()

    immagine = risultato[0] if risultato else ""

    # Controllo se è stato caricato un nuovo file

    file = request.files.get('img_workshop')

    if file and file.filename:

        filename = secure_filename(file.filename)

        file.save(os.path.join( app.config['UPLOAD_FOLDER'],filename))
        immagine = f"/static/uploads/{filename}"

    cursor.execute( """UPDATE workshop SET titolo=%s, descrizione=%s, data_workshop=%s,immagine=%s, luogo=%s
        WHERE id=%s """,( titolo,descrizione, data_workshop,immagine,luogo, id ))

    db.commit()

    return redirect(url_for('admin', sezione='workshop'))


#Vista per l'eliminazione di un Workshop
@app.route('/admin/workshop/elimina/<int:id>',methods=['POST'])
def elimina_workshop(id):

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    cursor.execute("DELETE FROM workshop WHERE id=%s",(id,))

    db.commit()

    return redirect(url_for('admin', sezione='workshop'))

#Vista per l'aggiunta di libri al Carousel
@app.route('/admin/carousel/aggiungi', methods=['POST'])
def aggiungi_carousel():

    libro_id = request.form['libro_id']
    ordine = request.form['ordine']

    cursor.execute( "INSERT INTO carousel_home(libro_id,ordine_visualizzazione) VALUES(%s,%s) ",(libro_id, ordine))

    db.commit()

    return redirect( url_for('admin', sezione='carousel' ) )

#Vista per l'eliminazione di libri dal carousel
@app.route('/admin/carousel/elimina/<int:id>', methods=['POST'])
def elimina_carousel(id):

    cursor.execute("DELETE FROM carousel_home WHERE id=%s ",(id,))

    db.commit()

    return redirect(url_for('admin', sezione='carousel'))

#Vista per l'inserimento di un nuovo libro nel Bookclub
@app.route('/admin/bookclub/crea', methods=['POST'])
def crea_bookclub():

    libro_id = request.form['libro_id']
    data_incontro = request.form['data_incontro']
    orario = request.form['orario']
    luogo = request.form['luogo']

    cursor.execute("INSERT INTO book_club( libro_id,data_incontro, orario, luogo )VALUES(%s,%s,%s,%s)",( libro_id,data_incontro,orario,luogo ))

    db.commit()

    return redirect( url_for('admin',sezione='bookclub' ))

#Vista per la modifica del libro del mese
@app.route('/admin/bookclub/modifica', methods=['POST'])
def modifica_bookclub():

    libro_id = request.form['libro_id']
    data_incontro = request.form['data_incontro']
    orario = request.form['orario']
    luogo = request.form['luogo']

    cursor.execute(" UPDATE book_club SET libro_id=%s, data_incontro=%s, orario=%s, luogo=%s WHERE id=1 ", ( libro_id,data_incontro, orario,luogo))

    db.commit()

    return redirect( url_for(  'admin', sezione='bookclub'))

#Vista per l'invio dele messaggio nella sezione contatti
@app.route('/contatti/invia', methods=['POST'])
def contatti_invia():

    nome = request.form['nome']
    email = request.form['email']
    telefono = request.form['telefono']
    tipo = request.form['tipo_richiesta']
    messaggio = request.form['messaggio']

    cursor.execute("INSERT INTO richieste_contatto( nome, email, telefono, tipo_richiesta, messaggio, data_richiesta ) VALUES(%s,%s,%s,%s,%s,NOW())",(nome,email,telefono,tipo,messaggio))

    db.commit()

    return redirect(url_for('contatti'))




#Avvio dell'applicazione Flask in modalità debug. Una volta terminato il processo, togliere il debug.

if __name__ == '__main__':
    app.run(debug=True)
