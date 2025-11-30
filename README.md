Este proyecto contiene scripts y utilidades para resolver los ejercicios
de JWT de WebGoat (especialmente la lección A7 - JWT / JKU).

Instrucciones rápidas (PowerShell, Windows)

1) Crear y activar un virtualenv (recomendado)

```
cd 'C:\SEGURIDAD\JWT\JWT_Crack_Test'
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install PyJWT cryptography jwcrypto requests
```

2) Ejecutar el helper todo-en-uno (`A7_lesson16/run_all.py`)
- Genera claves RSA, crea JWKS, sirve el JWKS por HTTP y genera un JWT.
- Ejemplo (arranca servidor y mantiene en ejecución):

```
Set-Location 'C:\SEGURIDAD\JWT\JWT_Crack_Test\A7_lesson16'
python .\run_all.py --host 127.0.0.1 --port 5000 --dir . --pool us-east-1_testpool
```

- Si sólo quieres generar el token sin servir (útil para pruebas locales):

```
python .\run_all.py --host 127.0.0.1 --port 5000 --dir . --pool us-east-1_testpool --no-serve
```

3) Ejecutar el brute-force para JWT HS256 (`Brute_force_JWT.py`)
- Este script descarga una wordlist y prueba claves HMAC (HS256).

```
Set-Location 'C:\SEGURIDAD\JWT\JWT_Crack_Test'
python .\Brute_force_JWT.py
```

El script imprimirá progreso y, si encuentra la clave, la guardará en `found_secret.txt`.

4) Generar tokens manualmente (`create_token.py`)
- Usa la clave encontrada (por ejemplo `victory`) para crear un JWT con la API del paquete `jwt` instalado.

```
Set-Location 'C:\SEGURIDAD\JWT\JWT_Crack_Test'
python .\create_token.py
```

5) Comprobaciones útiles
- Verificar que el JWKS es accesible (desde la máquina que corre WebGoat):

```
curl -i http://127.0.0.1:5000/us-east-1_testpool/.well-known/malicius-jwks.json
```

- Decodificar un token sin verificar firma (local):

```
python - <<'PY'
from jwt import JWT
import json
token = "PEGA_AQUI_TU_TOKEN"
jwter = JWT()
print(json.dumps(jwter.decode(token, do_verify=False, algorithms={'RS256'}, do_time_check=False), indent=2))
PY
```

Buenas prácticas y seguridad (qué NO subir a GitHub)
- Nunca subas claves privadas ni tokens reales.
- Archivos que deberías ignorar en git (sugerido) :
	- `**/private.pem`
	- `**/public_key.pem` (opcional, pero suele considerarse sensible)
	- `found_secret.txt`
	- `brute_output.log`
	- entornos virtuales: `.venv/`, `Scripts/`, `Lib/`, `pyvenv.cfg`
	- `__pycache__/` y archivos `.pyc`

Recomendación: añade un `.gitignore` con las entradas anteriores antes de publicar el repositorio.

Si quieres, puedo añadir el `.gitignore` automáticamente y revisar los archivos del repo para ayudarte a eliminar (o rotar) cualquier dato sensible ya commiteado.

Contacta si quieres que prepare:
- un `.gitignore` y un script de limpieza, o
- una variante de `run_all.py` para generar múltiples `pool`/tokens automáticamente.