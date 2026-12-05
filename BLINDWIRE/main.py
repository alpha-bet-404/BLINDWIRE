#!/usr/bin/env python3

import os
import sys
from tls_chat import Handlinginput

try:
	from colorama import Fore,init

except ModuleNotFoundError:
	print('[!] colorama Library Not Installed, Trying To Install ')
	status = os.system(f'"{sys.executable}" -m pip install colorama')
	if status == 0:
		os.system("clear")
		os.execv(sys.executable, [sys.executable] + sys.argv)
	else:
		print('[x] Installation Failed. Try Installing It Manually Using The Command { pip install colorama }')
		sys.exit()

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
		print(Fore.GREEN + 'Choices: ')
		print(Fore.BLUE + '[1] Open Server')
		print(Fore.BLUE + '[2] Connect To Server')
		Choice = input(Fore.RED + '>> ')
		try:
			if InputCheck(Choice): continue
			Choice = int(Choice.strip())
			if Handlinginput(Choice, InputCheck): continue
			os.system('clear')

		except SystemExit: 
			raise

		except:
			os.system('clear')
			print(Fore.YELLOW + '[!] Please enter a number' + Fore.WHITE)
	except (KeyboardInterrupt , EOFError):
		os.system('clear')
		print(Fore.RED + "\n[!] type 'exit' to exit" + Fore.WHITE)
		continue



