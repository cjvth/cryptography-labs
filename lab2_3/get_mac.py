import base64
import hmac
import random

if __name__ == '__main__':
    print("Enter message:")
    message = input().encode("utf-8")
    print("Enter key in base64:")
    key = base64.b64decode(input())

    message += bytearray([random.randint(ord('A'), ord('z')) for i in range(8)])
    print("Added 8 bytes of salt")
    print("Message with salt:")
    print(message.decode("utf-8"))

    hmac_code = hmac.digest(key, message, 'sha256')
    print("HMAC in base64:")
    print(base64.b64encode(hmac_code).decode("utf-8"))
