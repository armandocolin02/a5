from ds_messenger import DirectMessenger


def test_my_messenger():
    server = "168.235.86.101"
    user = ""
    password = ""

    print("logging in .......")
    
    messenger = DirectMessenger(server, user, password)
    
    if messenger.token:
        print("good, token")
    else:
        print("no token, try again please")

    print("\n--- testing send ---")
    target = "username's"
    my_msg = "testing my messenger"

    if messenger.send(my_msg, target):
        print(f"sent successfully to {target}")
    else:
        print("not able to send")


