import os
import sys
import time
from jwt import JWT
from jwt.jwk import OctetJWK

# Load secret from environment variable for safety
SECRET = os.environ.get("JWT_SECRET")
if not SECRET:
  print("ERROR: JWT_SECRET environment variable not set. Aborting.")
  sys.exit(1)

ALGO = "HS256"

# Bạn dán nguyên payload này hoặc adjust iat/exp nếu cần
payload = {
  "iss": "WebGoat Token Builder",
  "aud": "webgoat.org",
  "iat": 1761382817,
  "exp": 1761382877,
  "sub": "tom@webgoat.org",
  "username": "WebGoat",
  "Email": "tom@webgoat.org",
  "Role": ["Manager", "Project Administrator"]
}

now = int(time.time())
payload["iat"] = now
payload["exp"] = now + 300

# Usar la API correcta del paquete python-jwt
jwter = JWT()
key = OctetJWK(SECRET.encode("utf-8"))
token = jwter.encode(payload, key, alg=ALGO)
# python-jwt retorna str
print(token)