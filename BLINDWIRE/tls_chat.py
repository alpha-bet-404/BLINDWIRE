import os
import sys
import time
import subprocess
from colorama import Fore
from tor_manager import CheckTorService, GeneratingOnionURL, GetOnionLink


def Handlinginput(Input, InputCheck):
	if Input == 1:
		while True:
			QuestionForOnionUrl = input(Fore.MAGENTA + '[?] Do you want to regenerate the Onion token? (y/n) >> ').strip()
			if QuestionForOnionUrl in ('y', 'yes'):
				os.system('rm -rf /var/lib/tor/onion')
				break				

			elif QuestionForOnionUrl in ('n', 'no'):
				break
			else:
				print(Fore.YELLOW + '[!] Please enter y or n')
				continue
			
		os.system('rm -rf /tmp/key.pem /tmp/cert.pem')

		cert_cmd = subprocess.run(["openssl","req","-x509","-newkey","rsa:4096","-keyout","/tmp/key.pem","-out","/tmp/cert.pem","-sha256","-days","3650","-nodes","-subj","/C=XX/ST=null/L=null/O=null/OU=null/CN=null"], capture_output=True)
		fp_cmd = subprocess.run(["openssl", "x509", "-in", "/tmp/cert.pem", "-noout", "-fingerprint", "-sha256"],capture_output=True,text=True)
		server_fp = fp_cmd.stdout.split("=")[1].strip()

		if cert_cmd.returncode != 0:
			print(Fore.RED + "[x] Failed To Generate SSL Certificate")
			return
		os.system("clear")
		print(Fore.YELLOW + "[^] Starting Local TLS Server on 127.0.0.1:8080")

		ServerStatus = subprocess.Popen(["openssl","s_server","-cert","/tmp/cert.pem","-key","/tmp/key.pem","-accept","127.0.0.1:8080","-quiet"], stderr=subprocess.DEVNULL)
		time.sleep(1)
		if ServerStatus.poll() is not None:
			print(Fore.RED + "[x] Local Server Failed To Start (Port 8080 may be in use)")
			print(Fore.YELLOW + "[!] Try to identify the service running on port 8080 and disable it")
			print(Fore.YELLOW + "[!] You can find out what the service is by using the command { sudo ss -tulpn | grep 8080 }")
			print(Fore.YELLOW + "[!] You can stop it by command { sudo kill -9 <PID> } ")
			sys.exit()

		CheckTorService()
		GeneratingOnionURL()
		Onion_Token = GetOnionLink()
		
		time.sleep(2)
		
		if Onion_Token:
			print(Fore.MAGENTA + f"[*] Certificate SHA-256 Fingerprint: {server_fp}")
			print(Fore.GREEN + f"[*] Server is listening on 127.0.0.1:8080 -> {Onion_Token}:443")
			print(Fore.YELLOW + "[!] Press Ctrl+C to stop the server and exit")
			print('\n')
			try:
				ServerStatus.wait()
			except KeyboardInterrupt:
				print(Fore.YELLOW + "\n[^] Stopping server...")
				ServerStatus.terminate()
				ServerStatus.wait()
				print(Fore.GREEN + "[*] OK")
				print(Fore.YELLOW + "\n[^] Stopping Tor Service...")
				StopTorStatus = subprocess.run(["service", "tor", "stop"], capture_output=True)
				if StopTorStatus.returncode == 0:
						print(Fore.GREEN + "[*] OK")
						sys.exit()
				else:
					print(Fore.RED + "[X] Tor Service Stop Failed")
					print(Fore.YELLOW + '[!] Try Stoping It Manually Using The Command { sudo service tor stop }')
					sys.exit()

	elif Input == 2:
		os.system("clear")
		CheckTorService()
		while True:
			try:
				TakeOnionToken = input(Fore.RED + 'Enter the onion token >> ').strip()
			except (KeyboardInterrupt, EOFError):
				os.system('clear')
				print(Fore.YELLOW + "\n[!] type 'exit' to exit" + Fore.WHITE)
				continue

			if InputCheck(TakeOnionToken):
				continue
			elif not TakeOnionToken.endswith(".onion"):
				print(Fore.YELLOW + "[x] Invalid .onion address")
				continue

			expected_fp = None

			while True:
				QuestionForOnionCert = input(Fore.MAGENTA + '[?] Do you want to verify the certificate? (y/n) >> ').strip().lower()
				if QuestionForOnionCert in ('y', 'yes'):
					expected_fp = input(Fore.MAGENTA + 'Enter server SHA-256 fingerprint >> ').strip().upper().replace(":", "")
					if not expected_fp:
						print(Fore.YELLOW + '[!] Fingerprint cannot be empty')
						continue
					break
				elif QuestionForOnionCert in ('n', 'no'):
					break
				else:
					print(Fore.YELLOW + '[!] Please enter y or n')
					continue

			print(Fore.GREEN + "[*] Trying Connect To The Server")
			print(Fore.YELLOW + "[!] Please Wait")

			if expected_fp:
				ClientStatus = subprocess.Popen(["torsocks","stdbuf","-oL","openssl","s_client","-connect",f"{TakeOnionToken}:443","-ign_eof"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)


				cert = ""
				for line in ClientStatus.stdout:
					if cert or "-----BEGIN CERTIFICATE-----" in line:
						cert += line
					if "-----END CERTIFICATE-----" in line:
						break

				if not cert:
					print(Fore.RED + "[x] Failed to retrieve server certificate")
					ClientStatus.terminate()
					continue

				GET_CERT = subprocess.run(["openssl", "x509", "-noout", "-fingerprint", "-sha256"], input=cert, capture_output=True, text=True)

				if GET_CERT.returncode != 0 or "=" not in GET_CERT.stdout:
					print(Fore.RED + "[x] Failed to retrieve server certificate fingerprint")
					ClientStatus.terminate()
					sys.exit()

				actual_fp = GET_CERT.stdout.strip().split("=", 1)[1].strip().upper()
				clean_actual = actual_fp.replace(":", "")

				if clean_actual != expected_fp:
					print(Fore.RED + "[x] Fingerprint mismatch! Connection aborted.")
					print(Fore.YELLOW + f"[!] Expected: {expected_fp}")
					print(Fore.YELLOW + f"[!] Actual:   {actual_fp}")
					ClientStatus.terminate()
					sys.exit()
				print(Fore.GREEN + "[*] Fingerprint verified successfully!")
			else:
				ClientStatus = subprocess.Popen(["torsocks","openssl","s_client","-connect",f"{TakeOnionToken}:443",'-quiet'], stderr=subprocess.DEVNULL)

			time.sleep(5)

			if ClientStatus.poll() is None:
				print(Fore.GREEN + "[*] Connected To Server Over Tor + TLS")
				print(Fore.YELLOW + "[!] Press Ctrl+C to stop the connection and exit")
				print('\n')
				try:
					if expected_fp:
						hide = False
						for line in ClientStatus.stdout:
							if line.startswith("subject=") or line.startswith("Post-Handshake New Session Ticket"):
								hide = True
							if line.strip() == "read R BLOCK":
								hide = False
								continue
							if line.strip() == "---":
								continue
							if not hide:
								print(line, end="")
					ClientStatus.wait()

				except KeyboardInterrupt:
					print(Fore.YELLOW + "\n[^] Stopping Connection...")
					ClientStatus.terminate()
					ClientStatus.wait()
					print(Fore.GREEN + "[*] OK")
					print(Fore.YELLOW + "\n[^] Stopping Tor Service...")
					StopTorStatus = subprocess.run(["service", "tor", "stop"], capture_output=True)

					if StopTorStatus.returncode == 0:
						print(Fore.GREEN + "[*] OK")
						sys.exit()
					else:
						print(Fore.RED + "[X] Tor Service Stop Failed")
						print(Fore.YELLOW + '[!] Try Stoping It Manually Using The Command { sudo service tor stop }')
						sys.exit()

			else:
				print(Fore.RED + f"[x] Connection Failed (Exit Code: {ClientStatus.returncode})")
				continue
		
		
	else:
		os.system('clear')
		print(Fore.RED + '[x] Incorrect Number')
		return True

