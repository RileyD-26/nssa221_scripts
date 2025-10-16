#!/usr/bin/env python3
#Riley DeLoughy
#September 11th 2025

import subprocess

def menu(): #Menu function displays the interface for the user
    print("1. Display the default gateway")
    print("2. Test Local Connectivity")
    print("3. Test Remote Connectivity")
    print("4. Test DNS Resolution")
    print("5. Exit/quit the script")

def gateway():
    output = subprocess.run("ip r", shell=True, capture_output=True, text=True) #Obtains the output of ip r
    for line in output.stdout.split(): #Loops through the lines of output to find the first IP Address
        if "." in line:
            print("Default gateway is: " + line)
            break

def local(): #Runs a ping locally then prints the output
    output = subprocess.run("ping 127.0.0.1 -c 4", shell=True)
    print(output)

def remote(): #Runs a ping remotely then prints the output
    output = subprocess.run("ping 129.21.3.17 -c 4", shell=True)
    print(output)

def resolution(): #Runs the dig command for a DNS resolution test
    output = subprocess.run("dig www.google.com", shell=True)
    print(output)

subprocess.run("clear")
while True:
    menu()
    user = input("")
    if user == "1":
        gateway()
    elif user == "2":
        local()
    elif user == "3":
        remote()
    elif user == "4":
        resolution()
    elif user == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid command. Try again")