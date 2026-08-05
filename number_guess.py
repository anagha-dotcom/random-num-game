import random
def main():
    print("----NUMBER GUESSING GAME----")
    play_again="y"
    while play_again.lower()=="y":
        secret=random.randint(1,50)
        max_attempt=6
        attempt=0 
        print("\nENTER A NUMBER BETWEEN 1 AND 50")
        while attempt<max_attempt :
            guess=int(input("\nENTER YOUR GUESS :"))
            

            if guess < 1 or guess > 50:
                print("INVALID INPUT! PLEASE ENTER A NUMBER BETWEEN 1 AND 50.")  

            elif guess > secret :
                attempt +=1
                print("TOO HIGH,TRY A LITTLE LOWER")
                print("YOU HAVE",max_attempt-attempt,"CHANCES LEFT\n")
                    
            elif guess < secret:

                attempt +=1
                print("TOO LOW ,TRY A LITTLE HIGHER")
                print("YOU HAVE",max_attempt-attempt,"CHANCES LEFT\n")

            else :

                print("\nCONGRATULATIONS")
                print("THE SECRET NUMBER WAS ",secret)
                print("YOU GUESSED IT  IN",attempt+1,"ATTEMPTS\n")
                break
            

        if attempt==max_attempt:

            print("\nGAME OVER")
            print("YOU HAVE USED ALL YOUR ATTEMPTS")
            print("THE SECRET NUMBER WAS",secret)

        play_again=input("\nDO YOU WANT TO PLAY AGAIN(Y/N):")

    print("\nTHANK YOU FOR PLAYING....")

main()