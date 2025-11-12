# Made with love by Chase Manzella

# Let's have some fun, shall we?
# I will say, I'm quite proud of this.
# Ignore my sarcasm and wittiness thoughout. 

# If I had the motivation, I would actually hide the final passphrase.
# I would encrypt it and have the computer check the answer encrypted another way
# so it wouldn't be possible to simply look at the code for the answer. Could have hashed it or something.
# Instead I explicitly stated the answers at the end for your convenience... if you're even reading this...

# If you DO happen to be reading this and play this game and get stuck, all of the answers to the
# puzzles will be down at the very bottom of the program, along with why I chose them. 

# globals, these exist literally just because I said so. They don't have to, they just do because I hold
# all power over this realm and am free to do as I please. 
# (also maybe in part because I intended to use them differently but am too lazy to change it and if it 
# works, DON'T TOUCH IT!)
left_solved = False
back_solved = False
right_solved = False
current_out = ""

# yeah if you're looking, foreshadowing
attempts = 3

# just gonna plop these here to help myself
# nothing to see here, these don't mean anything yet
# (23, 19109)
# (8999, 19109)
# 14978, 8481, 6790, 11927, 17269, 15053, 1997, 8402, 11927

# Start with what I already have
def rsa_decrypt(message, d, n):
    '''
    This function decrypts messages that are encrypted using RSA
    It takes a list input of integers, raises them to a power under
    modulo n, converts them back into their unicode counterparts, adds
    them to a decrypted lists, and makes them back into a string. 
    
    Args: message, d (decryption number), n (modulus number)
    Returns: decrypted message
    '''
    message = [int(c) for c in message.split(",")]

    decrypted_message = []
    for c in message:
        m = pow(c, d, n)
        decrypted_message.append(chr(m))
    return ''.join(decrypted_message)

def display_room():
    '''
    Displays the room and the choices and stuff. Easier to make a function specifically to do that and to handle
    user inputs when making a selection
    Args: none
    Returns: choice'''
    while True:
        print("\nWhat would you like to do?\nTIP: You can type \"back\" at any time to return to this room.")
        print("\n1. Go to the room on the left")
        print("2. Go to the room behind you")
        print("3. Go to the room on the right")
        print("4. Inspect the device")
        print("5. Enter a message into the terminal")
        action = input("6. Quit\n\n").strip()
        try:
            action = int(action)
        except ValueError:
            print("\nPlease enter an integer corresponding to your desired action.")
            continue
        except Exception as e:
            print(f"\nAn unexpected error ({e}) has occured. Please try again.")
            continue
        else:
            return action

def left_room(solved):
    '''
    This is the first of the rooms
    Contains a puzzle
    Takes the user's input, validates it, and responds accoringly

    Args: solved (so this puzzle knows if it has been previously solved or not)
    Returns: True (if solved, otherwise none)
    '''
    if solved:
        print("\nYou have already solved this puzzle. The piece of information you got is\nd = 8999")
        return True
    else:
        print("\nThere is a puzzle on the wall. The lock on the box accepts a numerical input.\n")
        print("The solution to this puzzle will provide you the value you need!")
        while True:
            response = input("\nI am a positive number. If you add 6 to me, I become 5.\nWhat number am I? (Type \"Hint\" for a hint)\n").lower().strip()
            if response == "back": return False
            if response != "hint":
                try:
                    response = int(response)
                except ValueError:
                    print("\nYou must enter a number.")
                    continue
                except Exception as e:
                    print(f"\nAn unexpected error ({e}) occurred. Please try again.")
                    continue
                else:
                    if response == 11:
                        print("\nThat worked! You found:\nd = 8999")
                        return True
                    else:
                        print("\nIncorrect. Try again.")
                        continue
            elif response == "hint":
                print("\nI wonder what time it is...")
                continue
            else:
                print("\nYou must enter a number.")
                continue

def back_room(solved):
    # The second room. Same as the first
    if solved:
        print("\nYou have already solved this puzzle. The piece of information you got is:\nn = 19109")
        return True
    else:
        print("\nOn the wall, there is some text. The lock on this box has a three letter input. ")
        while True:
            print("\nthe answer you seek is starinG you in the face.\nlook closely, and you Shall find the solution.\nmake no mistake, everything is Done with intention.")
            response = input("\nEnter your guess: ").lower().strip()
            if response == "back": return False
            length = len(response)
            try:
                response = int(response)
            except ValueError:
                if length > 3:
                    print("\nToo many letters")
                    continue
                elif length < 3:
                    print("\nNot enough letters")
                    continue
                elif length == 3:
                    if response == "gsd":
                        print("\nThat worked! You found:\nn = 19109")
                        return True
                    else:
                        print("\nThat didn't work. Try again.")
                elif response == "back":
                    return False
                elif response == "hint":
                    print("\nIt's interesting how things are capitalized...")
                    continue
                else:
                    print("\nAn unknown error occurred. Please try again.")
                    continue
            except Exception as e:
                print(f"\nAn unexpected error ({e}) has occurred. Please try again")
                continue
            else:
                print("\nThis lock only accepts letters.")
                continue

def right_room(solved):
    # you know the drill
    if solved:
        print("\nYou have already solved this puzzle. The piece of information you got is:\nm = 14978, 8481, 6790, 11927, 17269, 15053, 1997, 8402, 11927")
    else:
        print("\nWritten on the wall, you find a riddle. The lock on the box takes a single word input.\n")
        print("The solution to the puzzle will give you the word you seek!")
        while True:
            print("\nDog goes woof, cat goes meow, bird goes tweet, and mouse goes squeak.")
            print("Cow goes moo, frog goes croak, and the elephant goes toot.")
            print("Ducks say quack, and fish go blub, and the seal goes ow, ow, ow")
            response = input("However, no one knows my sound. What am I? (Type \"hint\" for a hint)\n").lower().strip()
            if response == "back": return False
            response = response.strip()
            try:
                response = int(response)
            except ValueError:
                if response == "fox":
                    print("\nThat worked! You found:\nm = 14978, 8481, 6790, 11927, 17269, 15053, 1997, 8402, 11927")
                    return True
                elif "hint" in response:
                    print("\nHint: Ylvis")
                    continue
                else:
                    print("\nHm... that doesn't seem to have worked. Try again.")
                    continue
            except Exception as e:
                print(f"\nAn unexpected error ({e}) occurred. Please try again.")
                continue
            else:
                print("\nThis lock only accepts words, not numbers.")
                continue

def inspect_device(left, back, right):
    '''This is the function for the device you find
    It's how you get the password to escape
    It also displays the clues you've already collected to make life easier
    
    Args: solve status of the left, back, and right rooms
    Returns: output
    '''
    print("\nLooking at the device, you find it lists known information.")
    print("\nKNOWN INFORMATION:\n")
    if left: 
        print("d = 8999") 
    else: 
        print("d = UNKNOWN")
    if back: 
        print("n = 19109")
    else:
        print("n = UNKNOWN")
    if right:
            print("m = 14978, 8481, 6790, 11927, 17269, 15053, 1997, 8402, 11927")
    else:
        print("m = UNKNOWN")
    while True:
        print("\nThe device is asking for three inputs.")
        while True:
            d = input("\nd = ").lower().strip()
            if d == "back": return
            try:
                d = int(d)
            except ValueError:
                print("\nERROR: INTEGER INPUT ONLY")
                continue
            except Exception as e:
                print(f"\nAn unexpected error ({e}) has occurred. Please try again.")
                continue
            else:
                break
        while True:
            n = input("\nn = ").lower().strip()
            if n == "back": return
            try:
                n = int(n)
            except ValueError:
                print("\nERROR: INTEGER INPUT ONLY")
                continue
            except Exception as e:
                print(f"\nAn unexpected error ({e}) has occurred. Please try again.")
                continue
            else:
                break
        while True:
            m = input("\nm = ").lower().strip()
            if m == "back": return
            try:
                m = m
            except Exception as e:
                print(f"\nAn unexpected error ({e}) has occurred. Please try again.")
                continue
            else:
                break
        try:
            output = rsa_decrypt(m, d, n)
        except Exception as e:
            print("\nERROR. TRY AGAIN.")
            continue
        else:
            print(f"\nOUTPUT: {output}")
            return output

def terminal(decrypted):
    '''This here is how you escape
    Does all the fun jazz and gives you three attempts
    to get the password right
    
    Args: the device's output, so it can be displayed here to make life easier
    Returns: whether you escaped, failed to escape and are forever stuck in the room, or nothing (if you go back)
    '''
    global attempts
    print(f"\nLooking at the terminal, you see:\nATTEMPTS REMAINING: {attempts}\n\nProceed with caution, lest you be unable to escape!\nRemember, you can enter \"back\" at any time to go back to the main room")
    while True:
        if attempts > 0:
            print(f"\nEarlier, you got \"{decrypted}\" from the device you found.")
            response = input("\nPassword (Case Sensitive): ").strip()
            if response.lower() == "back":
                return "no"
            elif response == "Stay Foxy":
                print("\nPASSWORD ACCEPTED")
                return "yes"
            else:
                attempts -= 1
                print(f"\nINCORRECT. {attempts} ATTEMPTS REMAINING.")
                continue
        else:
            print("\nPERMANENT LOCKDOWN")
            return "failed"

def play():
    '''
    Handles the running of each function and also the introduction to the game

    Args: none
    Returns: win status
    '''

    global left_solved, back_solved, right_solved, current_out

    print("\nYou wake up in a cold, dark, stone room. Directly in front of you you see a terminal.")
    print("Next to it is a thick steel door that will not budge. It has three inch thick steel electronic bolt locks.")
    print("The terminal awaits a password. If the correct password is entered, the door will open.")
    print("Around you, there are pathways that lead to rooms with locked boxes containing parts of the solution.")
    print("On the ground, there is a device which you will use to put the clues together and get the password.")
    print("Only by collecting every clue and using the device will you find the passphrase which will lead to your freedom.")

    while True:
        ready = input("\nWhen you're ready, type \"ready\"\n").lower().strip()
        if ready == "ready":
            break
        else:
            continue

    while True:
        action = display_room()
        if action == 1:
            left_solved = left_room(left_solved)
            continue
        elif action == 2:
            back_solved = back_room(back_solved)
            continue
        elif action == 3:
            right_solved = right_room(right_solved)
            continue
        elif action == 4:
            current_out = inspect_device(left_solved, back_solved, right_solved)
            continue
        elif action == 5:
            escaped = terminal(current_out)
            if escaped == "yes":
                return 1
            elif escaped == "failed":
                return 3
            else:
                continue
        elif action == 6:
            return 2
        else:
            print("An unexpected error occurred. Please try again.")
            continue

success = play()

# congratulatory/death message
if success == 1:
    print("\nThe password worked and opened the door! You're free!\n")
elif success == 2:
    print("\nYou gave up and quit...\n")
else:
    print("\nYou failed to escape the room and are now locked in there forever!\n")


# One may be considered a cheater for looking here...
# Also, yes, I am aware ''' ''' can do multi line comments. I am using the # because I prefer the green
# color and I call the shots. 
# 
# Answers and reasonings:
#
# Left room: 11
# Reason: I asked AI for a riddle involving numbers and got that. That is the whole and
# entire reason. So essentially, no reason at all.
#
# Back room: GSD
# Reason: I chose GSD to stand for "German Shepherd Dog," my favorite breed of
# dog. 
#
# Right room: Fox
# Reason: I love foxes. I always have, and think they are beautiful animals. I admire their
# smarts and sharpness, and hope to one day be able to take care of some. Also I have a slight
# obsession with "What Does the Fox Say" by Ylvis. 
#
# Final password: Stay Foxy
# Reason: This one serves as a kind of message to the player. Not only does it give me another way
# to incorporate foxes into the program, but it also fits the theme of escape rooms. You have to
# be sharp and attentive, and put your brain to use solving puzzles. By saying to "Stay Foxy," I'm
# sending a message to the player to stay sharp and not let their minds dull.
#
#
# Closing remarks:
# I've put a whole other world in this program using comments, all to put my personality
# into the code. Though I've been sarcastic and witty throughout, I have been sure to include an
# actually good message into this. Did I intend this at the beginning? No, no I did not, but sometimes
# the best things come by accident. I hope this program was a fun little challenge and overall
# entertaining, and that you continue to sharpen your greatest tool: your mind. Though some portray
# and percieve foxes as cunning and tricky, I see them as admirably intelligent, creatively solving the
# world like a puzzle. Sharpen your mind. Be creative. Be bold. And remember, 
# Stay Foxy!