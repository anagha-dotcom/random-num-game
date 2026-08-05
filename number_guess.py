import random
def main():
    print("----NUMBER GUESSING CHALLENGE----")
    play_again="y"
    while play_again.lower()=="y":
        secret=random.randint(1,50)
        max_attempt=6
        attempt=0 
        print("\nGUESS THE SECRET NUMBER BETWEEN 1 AND 50")
        print("YOU HAVE",max_attempt ,"ATTEMPTS!")
        while attempt<max_attempt :
            guess=int(input("\nENTER YOUR GUESS :"))
            

            if guess < 1 or guess > 50:
                attempt+=1
                print("OOPS! THATS OUTSIDE THE GAMEZONE")
                print("PLEASE ENTER A NUMBER BETWEEN 1 AND 50!")  
                print("YOU HAVE",max_attempt-attempt,"CHANCES LEFT\n")
                                    

            elif guess > secret :
                attempt +=1
                print("TOO HIGH ! AIM LOWER !")
                print("YOU HAVE",max_attempt-attempt,"CHANCES LEFT\n")
                print("TRY A SMALLER NUMBER.GOOD LUCK!")
                  
            elif guess < secret:

                attempt +=1
                print("TOO LOW ! SHOOT HIGHER!")
                print("YOU HAVE",max_attempt-attempt,"CHANCES LEFT\n")
                print("INCREASE YOUR GUESS AND TRY AGAIN...")
                
            else :

                print("\nCONGRATULATIONS! YOU GOT IT.")
                print("THE SECRET NUMBER WAS ",secret)
                print("YOU CRACKED IT  IN",attempt+1,"ATTEMPTS\n")
                break
            

        if attempt==max_attempt:

            print("\nGAME OVER")
            print("YOU USED ALL YOUR ATTEMPTS")
            print("THE SECRET NUMBER WAS",secret)
            print("BETTER LUCK NEXT TIME!")

        play_again=input("\nDO YOU WANT TO PLAY AGAIN(Y/N):")

    print("\nTHANK YOU FOR PLAYING....")

main()
