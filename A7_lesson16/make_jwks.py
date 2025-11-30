from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.backends import default_backend
import jwcrypto.jwk as jwk
pub_pen = open("public_key.pem", "rb").read()
key = jwk.JWK.from_pem(pub_pen)
key_dict = {"keys": [key.export_public(as_dict = True)]}
import json
print(json.dumps(key_dict))
