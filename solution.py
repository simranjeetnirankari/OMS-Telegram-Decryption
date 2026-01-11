import binascii
from Crypto.Cipher import AES
from Crypto.Util import Counter

def decrypt_oms_aes_ctr():
    # --- Inputs ---
    key_hex = "4255794d3dccfd46953146e701b7db68"
    
    # Payload provided
    payload_hex = (
        "a144c5142785895070078c20607a9d00902537ca231fa2da5889be8df367"
        "3ec136aebfb80d4ce395ba98f6b3844a115e4be1b1c9f0a2d5ffbb92906aa"
        "388deaa82c929310e9e5c4c0922a784df89cf0ded833be8da996eb5885409"
        "b6c9867978dea24001d68c603408d758a1e2b91c42ebad86a9b9d28788008"
        "3bb0702850574d7b51e9c209ed68e0374e9b01febfd92b4cb9410fdeaf7fb"
        "526b742dc9a8d0682653"
    )

    # --- 1. Header Parsing (Unencrypted) ---
    raw_data = bytes.fromhex(payload_hex)
    
    # Extract fields for Nonce
    m_field = raw_data[2:4]    # Manufacturer (C5 14) -> BSE
    a_field = raw_data[4:8]    # ID (27 85 89 50)
    ver = raw_data[8:9]        # Version (70)
    dev_type = raw_data[9:10]  # Type (07) -> Water
    access_no = raw_data[11:12] # Access No (20)

    # --- 2. AES-CTR Nonce Construction ---
    # OMS Annex A: Manuf + ID + Ver + Medium + AccNo + 00 00 00
    padding = b'\x00\x00\x00'
    nonce = m_field + a_field + ver + dev_type + access_no + padding
    
    print(f"Nonce (Hex): {binascii.hexlify(nonce).decode()}")

    # --- 3. Decryption ---
    # Encrypted data starts at byte 15
    ciphertext = raw_data[15:]
    
    # AES-CTR Setup
    key = bytes.fromhex(key_hex)
    # Counter starts at 0, Big Endian standard for CTR
    ctr = Counter.new(32, prefix=nonce, initial_value=0, big_endian=True)
    
    cipher = AES.new(key, AES.MODE_CTR, counter=ctr)
    decrypted_bytes = cipher.decrypt(ciphertext)
    
    # --- 4. Output ---
    print(f"Decrypted Hex Snippet: {binascii.hexlify(decrypted_bytes).decode()[:64]}...")

if __name__ == "__main__":
    decrypt_oms_aes_ctr()