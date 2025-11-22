'''
0. import the neccessareies
1. generating the public and private keys
2.sign the message
3.veify the sign message
<<------ZAHRA BAKHSHABADI------>>
'''

#import statements
#RSA functions, padding for secure msg encoding
from cryptography.hazmat.primitives.asymmetric import rsa,padding

#Hashing SHA-256 to hash the msg before signature
from cryptography.hazmat.primitives import hashes

#convert the keys to or from bytes format for storage
from cryptography.hazmat.primitives import serialization

#spacify who will securely implement these proccesses that are involved
from cryptography.hazmat.backends import default_backend


#main logic of the progeam
# 2^16 +1 = 65537;2048 bits,backend
def generate_key():
    private_key=rsa.generate_private_key(public_exponent=65537,
     key_size=2048, backend=default_backend())
    public_key=private_key.public_key()

    #file input output to save the public & private keys pair
    with open("private_key.pem",'wb') as f:
        f.write(private_key.private_bytes(encoding=serialization.Encoding.PEM, 
        format=serialization.PrivateFormat.TraditionalOpenSSL,
        encryption_algorithm=serialization.NoEncryption()))

    #save the public key in a file
    with open("public_key.pem",'wb') as f:
        f.write(public_key.public_bytes(encoding=serialization.Encoding.PEM, 
        format=serialization.PublicFormat.SubjectPublicKeyInfo))


def sign_file(filename):
    with open("private_key.pem","rb") as f:
        private_key=serialization.load_pem_private_key(f.read(), password=None,
         backend=default_backend())

    with open(filename, "rb") as f:
        file_data = f.read()

    #sign the file using RSA + PSS padding + SHA-256 (MGF1) hash algorithem + salt
    signature= private_key.sign(file_data, padding.PSS(mgf=padding.MGF1(hashes.SHA256()),
     salt_length=padding.PSS.MAX_LENGTH),hashes.SHA256())
    
    #save the generated signature in  line 51
    with open("signature.sig", "wb") as f:
        f. write(signature)
    print("File has been signed successfully...")
    

def verify_signature(filename):
    with open("public_key.pem", "rb") as f:
        public_key= serialization.load_pem_public_key(f.read(),
                 backend=default_backend())

    with open(filename, "rb") as f:
        file_data= f.read()

    with open("signature.sig", "rb") as f:
        signature= f.read()


    #verify the signature
    try:
        public_key.verify(signature, file_data, 
        padding.PSS(mgf=padding.MGF1(hashes.SHA256()),
         salt_length=padding.PSS.MAX_LENGTH), hashes.SHA256())
        print("signature is valid...")

    except:
        print("signature is not valid...")

if __name__ == "__main__":
    generate_key()
    sign_file('testFile.txt')
    verify_signature('testFile.txt')



'''
ابتدا دو تابع اول را اجرا کن.1
2.بعد فقط تابع سوم را اجرا کن

اگر خواستی متن تکست را تغییر دهی و 
invalid دریافت کنی
بین کار 1و2 متن را تغییر بده و 
pem , sig هارا حدف کن

'''
