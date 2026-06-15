import random
import string
import pyfiglet
import argparse
from rich import print 

 


description =  pyfiglet.figlet_format('password')
parser = argparse.ArgumentParser(description=description)
parser.add_argument("command",choices=["help", "add","show"])
args = parser.parse_args()

def help():
   print ('*************************') 
   print ('**Direct by abdelhakim**')
   print ('*******15/06/2026*******')
   print ('**************************') 
   print ('[bold][yellow] help : [/][/] -help')    
   print ('[bold][yellow] -add : [/][/] add a password')    
   print ('[bold][yellow] -show : [/][/] show  the passwords')    
      

def show():
    with open ("passwords.txt","r") as f :
          read  = f.read()
          print (read)

def add():
    website = input('web site : ')
    name  = input("name  : ")
    password = ""
    for i in range(len(name)):
                password += f'{name[i]}{random.choice("@?!$")}{random.choice(string.digits)}'            

    info = f'\n---------------\nweb site : {website}\npassword : {password} \n ---------------'

    with open('passwords.txt','a') as f: 
        f.write(info)

if args.command == 'help':
    help()

if args.command == 'show':
    show()

if args.command == 'add':
    add()

