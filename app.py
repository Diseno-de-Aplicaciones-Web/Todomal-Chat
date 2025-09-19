import sqlite3
from flask import Flask, request, abort, redirect

app = Flask(__name__)
app.secret_key = b'dont_tell_anybody'

db_connection = sqlite3.connect('db.sqlite')
db = db_connection.cursor()
db.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR(25),
        password VARCHAR(25)
    );
''')
db.execute('''
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        content VARCHAR(25),
        user_id INTEGER,
        FOREIGN KEY (user_id)
            REFERENCES users (id)
    );
''')
db_connection.commit()
db_connection.close()

# MAIN PAGE
@app.route('/')
def home():
    return '''
        <h1>Chat</h1>
        <ul>
            <li>
                <a href='/register'>
                    Rexistro
                </a>
            </li>
            <li>
                <a href='/login'>
                    Iniciar sesión
                </a>
            </li>
            <li>
                <a href='/chat'>
                    Chat
                </a>
            </li>
        </ul>
    '''

# SIGN UP
@app.route('/register', methods = ['POST', 'GET'])
def register():
    if request.method == 'GET':
        return '''
            <h1>Chat</h1>
            <h2>Formulario de rexistro</h2>
            <form action="" method="post">
                <label for="name">Nome: </label>
                <input type="text" id="name" name="name" /><br>
                <label for="password">Contrasinal: </label>
                <input type="text" id="password" name="password" /><br>
                <input type="submit" id="send" name="send" value="Rexistrar" />
            </form>
        '''    
    if request.method == "POST":
        db_connection = sqlite3.connect('db.sqlite')
        db = db_connection.cursor()
        db.execute(f'''
            INSERT INTO users (name, password)
            VALUES ('{request.form['name']}', '{request.form['password']}');
        ''')
        db_connection.commit()
        db_connection.close()
        return f'''
            <h1>Chat</h1>
            <h2>Ola {request.form['name']}.</h2>
            <ul>
                <li>
                    <a href='/'>
                        Inicio
                    </a>
                </li>
                <li>
                    <a href='/login'>
                        Iniciar sesión
                    </a>
                </li>
            </ul>
        '''
    abort(400)

# LOG IN
@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'GET':
        if request.cookies.get('username') != None:
            return redirect('/chat')
        else:
            return '''
                <h1>Chat</h1>
                <h2>Iniciar sesión</h2>
                <form action="" method="post">
                    <label for="name">Nome: </label>
                    <input type="text" id="name" name="name" /><br>
                    <label for="password">Contraseña: </label>
                    <input type="text" id="password" name="password" /><br>
                    <input type="submit" id="send" name="send" value="Iniciar sesión" />
                <form>
            '''    
    if request.method == "POST":
        db_connection = sqlite3.connect('db.sqlite')
        db = db_connection.cursor()
        query = f'\
            SELECT id, name FROM users\
            WHERE name = "{request.form['name']}"\
            AND password = "{request.form['password']}"\
        '
        print(query)
        db.execute(query)
        query_results = db.fetchone()
        if query_results == None:
            return f'''
                <h1>Chat</h1>
                <h2>Usuario ou contrasinal non válidos</h2>
                <ul>
                    <li>
                        <a href='/login'>
                            Iniciar sesión
                        </a>
                    </li>
                </ul>

            '''
        response = redirect('/chat')
        response.set_cookie('id', str(query_results[0]))
        response.set_cookie('username', query_results[1])
        return response
    abort(400)

@app.route('/chat', methods=['POST', 'GET'])
def chat():

    if request.cookies.get('username') == None:
        return redirect('/login')

    db_connection = sqlite3.connect('db.sqlite')
    db = db_connection.cursor()

    query = f'\
        SELECT content, name  FROM messages\
        INNER JOIN users\
            ON messages.user_id = users.id\
        WHERE name like "%{ request.args.get('filter') if request.args.get('filter') else ''}%"\
        ORDER BY messages.id DESC\
        LIMIT 50\
    '

    print(query)
    
    if request.method == 'GET':
        db.execute(query)
        query_results = db.fetchall()
        messages_list = ''
        for message, username in query_results:
            messages_list = f'<dt>{username}</dt><dd>{message}</dd>' + messages_list
        return f'''
            <h1>Chat</h1>
            <a href='/logout'>Pechar sesión</a>
            <dl>
                {messages_list}
            </dl>
            <form action="" method="post">
                <label for="message">Mensaxe: </label>
                <input type="text" id="message" name="message" /><br>
                <input type="submit" id="send" name="send" value="Enviar" />
            </form>
            <form action="" method="get">
                <label for="filter">Filtrar por usuarios (ana, xan): </label>
                <input type="text" id="filter" name="filter" value="{request.args.get('filter') if request.args.get('filter') else ''}"/><br>
                <input type="submit" id="send" value="Filtrar" />
            </form>
        '''

    if request.method == 'POST':
        user_id = request.cookies.get('id')
        if user_id == None:
            abort(500)

        db.execute(f'''
            INSERT INTO messages (content, user_id)
            VALUES ('{request.form['message']}', {int(user_id)})
        ''')
        db_connection.commit()
        db_connection.close()
        return redirect('/chat')

    abort(400)

@app.route('/logout', methods = ['GET'])
def logout():
    response = redirect('/')
    response.delete_cookie('id')
    response.delete_cookie('username')
    return response