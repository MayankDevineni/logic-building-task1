messages = ["Hi", "Welcome to the platform", "OK"]

for message in messages:
    message_length = len(message)
    print("Message:", message)
    print("Length:", message_length)
    
    if message_length > 10:
        print("FLAG: This message is too long!")
    print()