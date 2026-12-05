import os
import sys
import time
import shutil
import subprocess
from colorama import Fore


def CheckTorService():

	if not shutil.which("tor"):
		print(Fore.RED + '[x] Tor Is Not Installed')
		print(Fore.YELLOW + '[^] Trying To Install')
		status = os.system('apt install tor -y')

		if status == 0:
			os.system('clear')
			os.execv(sys.executable, [sys.executable] + sys.argv)
		else:
			print(Fore.RED + '[x] Installation Failed')
			print(Fore.YELLOW + '[!] Try Installing It Manually Using The Command { sudo apt install tor -y }')
			sys.exit()

	elif not shutil.which("torsocks"):
		print(Fore.RED + '[x] torsocks Is Not Installed')
		print(Fore.YELLOW + '[^] Trying To Install')
		status = os.system('apt install torsocks -y')

		if status == 0:
			os.system('clear')
			os.execv(sys.executable, [sys.executable] + sys.argv)
		else:
			print(Fore.RED + '[x] Installation Failed')
			print(Fore.YELLOW + '[!] Try Installing It Manually Using The Command { sudo apt install torsocks -y }')
			sys.exit()
			
	else:
		check = subprocess.run(["service", "tor", "status"], capture_output=True)
		if check.returncode == 0:
			print(Fore.GREEN + "[*] Tor Is Open")
		else:
			print(Fore.RED + "[x] Tor Not Open")
			print(Fore.YELLOW + '[^] Trying To Open Tor')
			OpenTorStatus = subprocess.run(["service", "tor", "start"], capture_output=True)

			if OpenTorStatus.returncode == 0:
				print(Fore.GREEN + '[*] Tor Is Open')
			else:
				print(Fore.RED + '[x] Failed To Open Tor')
				print(Fore.YELLOW + 'Try Opening It Manually Using The Command { service tor start }')
				sys.exit()


def GeneratingOnionURL():
	service_dir = "/var/lib/tor/onion"
	torrc_path = "/etc/tor/torrc"

	config_block = f"\nHiddenServiceDir {service_dir}\nHiddenServicePort 443 127.0.0.1:8080\n"
	with open(torrc_path, "r") as f:
		content = f.read()

	if service_dir not in content:
		print(Fore.YELLOW + '[^] Configure "torrc" File')
		with open(torrc_path, "a") as f:
			f.write(config_block)
		print(Fore.GREEN + '[*] Configuration Complete')

		print(Fore.YELLOW + '[^] Trying To Restart Tor')
		RestartTorStatus = subprocess.run(["service", "tor", "restart"], capture_output=True)
		if RestartTorStatus.returncode == 0:
			print(Fore.GREEN + '[*] Tor Has Been Successfully Restarted')
		else:
			print(Fore.RED + '[x] Tor Failed To Start')


def GetOnionLink():

	service_dir = "/var/lib/tor/onion"
	hostname_file = os.path.join(service_dir, "hostname")

	print(Fore.YELLOW + '[!] Trying To Retrieve The Onion Token, Please Wait')
	for i in range(10):
		if os.path.exists(hostname_file):
			with open(hostname_file, "r") as f:
				OnionToken = f.read().strip()
			print(Fore.GREEN + "[*] The Onion Token Was Successfully Retrieved")
			print(Fore.BLUE + "[*] Onion Token:", Fore.RED + f"{OnionToken}")
			return OnionToken
		time.sleep(1)

	print(Fore.RED + "[x] Failed To Retrieve Onion Token")


