#!/usr/bin/env python3

import os
import sys

try:
	from colorama import Fore,init

except ModuleNotFoundError:
	print('[x] colorama Library Not Installed')
	print('[!] Install It Using The Command { pip install -r requirements.txt }')
	sys.exit()

from tls_chat import Handlinginput

init(autoreset=True)


def CheckRootPriv():
	if os.geteuid() != 0:
		print(Fore.RED + '[x] Not running as root. Please run with sudo')
		sys.exit()

CheckRootPriv()


def InputCheck(Input):
	Cmd = Input.strip().lower()
	if Cmd in ('clear','cls'):
		os.system('clear')
		return True
	elif Cmd == 'exit':
		print(Fore.RED + 'bye')
		sys.exit()
	elif Cmd == '':
		os.system('clear')
		return True
	else:
		return False


while True:
	try:
		UserName = input(Fore.RED + 'Enter your username >> ').strip()
	except (KeyboardInterrupt , EOFError):
		os.system('clear')
		print(Fore.RED + "\n[!] type 'exit' to exit" + Fore.WHITE)
		continue
	if InputCheck(UserName): continue
	if len(UserName) <= 20 and UserName.isprintable() and ':' not in UserName:
		break
	print(Fore.YELLOW + '[!] Username must be 20 characters or less and cannot contain ":"')

os.system('clear')

while True:
	try:
		print(Fore.GREEN + 'Choices: ')
		print(Fore.BLUE + '[1] Open Server')
		print(Fore.BLUE + '[2] Connect To Server')
		Choice = input(Fore.RED + '>> ')
		try:
			if InputCheck(Choice): continue
			Choice = int(Choice.strip())
			if Handlinginput(Choice, InputCheck, UserName): continue
			os.system('clear')

		except SystemExit: 
			raise

		except ValueError:
			os.system('clear')
			print(Fore.YELLOW + '[!] Please enter a number' + Fore.WHITE)
	except (KeyboardInterrupt , EOFError):
		os.system('clear')
		print(Fore.RED + "\n[!] type 'exit' to exit" + Fore.WHITE)
		continue





