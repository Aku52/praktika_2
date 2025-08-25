
import base64  # Библиотека для кодирования и декодирования 

# Класс шифра Цезаря
class CaesarCipher:
    def __init__(self, input_text: str, shift: int):
        self.input_text = input_text  # Исходный текст
        self.shift = shift            # Сдвиг по алфавиту

    # Зашифровать текст
    def encrypt(self):
        return "".join(
            # Если символ — заглавная буква
            chr(((ord(c.lower()) - ord('a') + self.shift) % 26) + ord('a')).upper()
            if c.isupper()
            # Если символ — строчная буква
            else chr(((ord(c) - ord('a') + self.shift) % 26) + 97)
            # Если не буква — оставляем как есть
            if c.isalpha() else c
            for c in self.input_text
        )

    # Расшифровать текст
    def decrypt(self):
        return "".join(
            chr(((ord(c.lower()) - ord('a') - self.shift) % 26) + ord('a')).upper()
            if c.isupper()
            else chr(((ord(c) - ord('a') - self.shift) % 26) + 97)
            if c.isalpha() else c
            for c in self.input_text
        )

    def __del__(self):
        print("Del done") 


# Класс шифра Вернама 
class VernamCipher(CaesarCipher):
    def __init__(self, input_text=None, key_word=None, cipher_text=None):
        super().__init__(input_text or "", shift=0)  
        self.key_word = key_word                     # Ключ для шифрования
        self.cipher_text = cipher_text               # Зашифрованный текст (если есть)

    # Метод шифрования с XOR и Base64
    def encrypt(self):
        cipher_chars = []
        for i in range(len(self.input_text)):
            pt_char = self.input_text[i]     # Символ исходного текста
            key_char = self.key_word[i]      # Символ ключа
            cipher_code = ord(pt_char) ^ ord(key_char)  # XOR по ASCII
            cipher_chars.append(chr(cipher_code))       # Преобразуем обратно в символ

        cipher_bytes = ''.join(cipher_chars).encode('utf-8')  # Преобразуем в байты
        return base64.b64encode(cipher_bytes).decode('utf-8') # Кодируем в Base64

    # Метод расшифровки
    def decrypt(self):
        cipher_bytes = base64.b64decode(self.cipher_text)     # Декодируем из Base64
        cipher_text = cipher_bytes.decode('utf-8')             # Преобразуем в строку

        plain_chars = []
        for i in range(len(cipher_text)):
            cipher_char = cipher_text[i]    
            key_char = self.key_word[i]      
            pt_code = ord(cipher_char) ^ ord(key_char)  # XOR для расшифровки
            plain_chars.append(chr(pt_code))            # Преобразуем обратно в символ

        return ''.join(plain_chars)  # Собираем расшифрованный текст



if __name__ == "__main__":
    print("Caesar Cipher")
    caesar = CaesarCipher("Ebiil, Tloia!", -3) # Сдвиг равен -3
    print("Зашифровано:", caesar.encrypt())     
    print("Расшифровано:", caesar.decrypt())    

    print("\nVernam Cipher")
    vernam = VernamCipher(input_text="Hello", key_word="XMCKL")
    encrypted = vernam.encrypt()                
    print("Зашифровано:", encrypted)

    vernam_decrypt = VernamCipher(cipher_text=encrypted, key_word="XMCKL")
    print("Расшифровано:", vernam_decrypt.decrypt())  
