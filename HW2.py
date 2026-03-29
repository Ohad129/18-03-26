def crack_lock(secret_code: list):
    while True:
        cnt = 0
        for i in secret_code:
            guess = int(input("enter combination number: "))
            if guess == i:
                print("correct, next number")
                cnt += 1
                continue
            print("you have entered a wrong number, try again from the top")
            break
        if cnt == len(secret_code):
            print("you have successfully entered the code")
            break




secret_code = [77, 12, 43, 100, 51]
crack_lock(secret_code)