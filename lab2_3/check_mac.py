import base64
import hmac

if __name__ == '__main__':
    print("Enter message with salt:")
    message = input().encode("utf-8")
    print("Enter key in base64:")
    key = base64.b64decode(input())

    print("HMAC in base64:")
    received = base64.b64decode(input())
    expected = hmac.digest(key, message, 'sha256')

    if hmac.compare_digest(expected, received):
        print("Valid HMAC")
        print("Original message:")
        print(message[:-8].decode("utf-8"))
    else:
        print("Invalid HMAC")
