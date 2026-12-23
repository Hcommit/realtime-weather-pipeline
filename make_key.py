from cryptography.hazmat.primitives import serialization as s
from cryptography.hazmat.primitives.asymmetric import rsa

# Make a PAIR of keys that belong together:
#   PRIVATE key = your secret. It proves "this really is me".
#   PUBLIC key  = safe to share. It can only CHECK that proof.
key = rsa.generate_private_key(public_exponent=65537, key_size=2048)

# Save the PRIVATE key on your PC as rsa_key.p8.
# consumer.py reads this file to log in to Snowflake.
# Never share it or upload it to GitHub.
open("rsa_key.p8", "wb").write(key.private_bytes(
    s.Encoding.PEM, s.PrivateFormat.PKCS8, s.NoEncryption()))

# Get the PUBLIC key as text.
# You give this to Snowflake with ALTER USER.
pub = key.public_key().public_bytes(
    s.Encoding.PEM, s.PublicFormat.SubjectPublicKeyInfo).decode()

# Print it as one line, without the BEGIN/END header lines,
# so it's ready to paste into Snowflake.
print("".join(pub.splitlines()[1:-1]))