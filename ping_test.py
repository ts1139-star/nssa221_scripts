#!/usr/bin/env python3
#Author: Tihan Sheehy
#9/5/25
#Notes: I used this video for clarification on subprocess (https://youtu.be/2Fp1N6dof0Y), and used python docs for os and subprocess.
#After seeing the demo script I also used the docs to find out how to hide the actual pings so that the user only sees if the test worked or not
# I also hardcoded the gateway for this assignment
import subprocess
import os


GATEWAY = '192.168.207.254'

def menu(): #menu display with everything to do with user input 1-5
    wcont = True
    while(wcont):

        print("Please type a number in order to do the selected action.")
        print("1. Display the default gateway")
        print("2. Test local connectivity")
        print("3. Test remote connectivity")
        print("4. Test DNS resolution")
        print("5. Exit/quit the script")

        UserInput = int(input("Command: "))

        if (UserInput == 5):
            print("Exiting...")
            wcont = False
        elif (UserInput == 1):
            display_gateway()
        elif (UserInput == 2):
            test_local_connectivity()
        elif (UserInput == 3):
            test_remote_connectivity()
        elif (UserInput == 4):
            test_dns_resolution()
        else:
            print("Invalid input, please enter a number from 1-5.")

#Tests local connectivity using the default gateway
def test_local_connectivity():
    print("----------\nTesting...\n----------")
    try:
        #subprocess.run('ping', GATEWAY) windows
        subprocess.run(['ping', '-c', '4', GATEWAY], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)#linux
        print("----------\nTell your administrator the test was successful.\n----------")
    except subprocess.CalledProcessError:
        print("----------\nTell your administrator the test failed.\n----------")
    except:
        print("Tell your administrator there was an unexpected error.")


#Tests dns resolution using www.gooogle.com
def test_dns_resolution():
    print("----------\nTesting...\n----------")
    try:
        #subprocess.run('ping www.google.com') windows
        subprocess.run(['ping', '-c', '4', 'www.google.com'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)#linux
        print("----------\nTell your administrator the test was successful.\n----------")
    except subprocess.CalledProcessError:
        print("----------\nTell your administrator the test failed.\n----------")
    except:
        print("Tell your administrator there was an unexpected error.")




#Prints hardcoded default gateway.
def display_gateway():
        print('----------\nDefault gateway is ' + GATEWAY + '.\n----------')



#Tests remote connectivity using 192.21.3.17, derived from assignment requirements
def test_remote_connectivity():
    print("----------\nTesting...\n----------")
    try:
        #subprocess.run('ping 129.21.3.17') windows
        subprocess.run(['ping', '-c', '4', '129.21.3.17'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) #linux
        print("----------\nTell your administrator the test was successful.\n----------")
    except subprocess.CalledProcessError:
        print("----------\nTell your administrator the test failed.\n----------")
    except:
        print("Tell your administrator there was an unexpected error.")
#Main program
def main():
    os.system('clear')
    print("Welcome!")
    menu()


main()