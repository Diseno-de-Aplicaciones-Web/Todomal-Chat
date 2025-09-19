# Todomal Chat:

## Install
```shell
python -m venv venv
source ./venv/bin/activate
pip install -r requirements.txt
```

## Run
```shell
source ./venv/bin/activate
flask run -h 0.0.0.0 -p 8080
```

## Log SQL
O backend imprimen as consultas SQL do login e a carga de mensaxes para poder analizar cómo están alterando as consultas as inxeccións de SQL.

## Errores y payloads
Ademáis dos recollidos a continuación, os propios alunos poderán sinalar outros erros como non ocultar os contrasinais nos formularios, non pedir repetir o contrasinal no rexistro, non establecer un medio para recuperar o contrasinal...

### /register
* Spoofing: e posible rexistrar un nobre de usuario xa existente, dando pe a suplantación de identidade.

### /login
* Sql injection en Nome: `" OR 1 = 1; --`

### /chat
* Code injection (XSS) en Mensaxe: `Mensaxe envelenada <script>alert("Hacked!💀")</script>`
* SQL injection en Filtrar:
  * `" UNION SELECT password, concat('>>>', name) FROM users; --`

### URL
* SQL injection: é posible aplicar a inxección vista previamente nos parámetros da URL `?filter=" UNION SELECT password, concat('>>>', name) FROM users; --`

### cookies
* Spoofing, authentication bypass: é posible crear as cookies 'id' e 'username' ou modificar os seus valores perminto evitar o proceso de login e suplantar a identidade de usuarios.