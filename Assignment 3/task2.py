# Define small prime field and curve parameters for ECC
p = 17   # Prime modulus (finite field size)
a = 2    # Curve parameter 'a'
b = 2    # Curve parameter 'b'

# Function for point addition on elliptic curve
def point_add(P, Q):
    if P == (None, None): return Q   # If P is infinity, return Q
    if Q == (None, None): return P   # If Q is infinity, return P
    if P[0] == Q[0] and (P[1] + Q[1]) % p == 0:
        return (None, None)          # P and Q are inverses, result is infinity

    if P != Q:
        # Slope for point addition
        m = ((Q[1] - P[1]) * pow(Q[0] - P[0], -1, p)) % p
    else:
        # Slope for point doubling
        m = ((3 * P[0]**2 + a) * pow(2 * P[1], -1, p)) % p

    # Calculate resulting point coordinates
    x_r = (m**2 - P[0] - Q[0]) % p
    y_r = (m * (P[0] - x_r) - P[1]) % p
    return (x_r, y_r)

# Scalar multiplication (repeated addition)
def scalar_mult(k, P):
    R = (None, None)   # Start with point at infinity
    for _ in range(k):
        R = point_add(R, P)
    return R

# Example base point on curve
G = (5, 1)
# Generate private and public keys
private_key = 7                  # Randomly chosen private key
public_key = scalar_mult(private_key, G)  # Public key = private_key * G

print("Private Key:", private_key)
print("Public Key:", public_key)

# Simplified EC-ElGamal encryption
def encrypt(msg, pub_key, G):
    k = 3  # Random session key
    C1 = scalar_mult(k, G)                # First part of ciphertext
    C2 = (msg + scalar_mult(k, pub_key)[0]) % p  # Second part of ciphertext
    return (C1, C2)

# Decryption using private key
def decrypt(cipher, priv_key):
    C1, C2 = cipher
    S = scalar_mult(priv_key, C1)         # Shared secret
    msg = (C2 - S[0]) % p                 # Recover original message
    return msg

# Test with a numeric message
message = 9
cipher = encrypt(message, public_key, G)
print("Ciphertext:", cipher)

decrypted = decrypt(cipher, private_key)
print("Decrypted message:", decrypted)
