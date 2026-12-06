import os
import sys
import time
import subprocess
import re
import shutil
import select
import tempfile
import threading
from colorama import Fore
from tor_manager import CheckTorService, GeneratingOnionURL, GetOnionLink


def CleanText(Text):
	return re.sub(r'[\x00-\x08\x0b-\x1f\x7f-\x9f]', '', Text).strip()


def ShowMessage(line):
	text = CleanText(line)
	if text:
		print(Fore.CYAN + text)


def ShowBanner(UserName):
	print(Fore.MAGENTA + '=' * 50)
	print(Fore.MAGENTA + f'  BLINDWIRE Chat  |  You are: {UserName}')
	print(Fore.MAGENTA + '=' * 50)
	print(Fore.YELLOW + '  Type a message and press Enter\n')


def SendInput(Process, UserName):
	while Process.poll() is None:
		if select.select([sys.stdin], [], [], 0.5)[0]:
			line = sys.stdin.readline()
			if not line:
				return
			text = CleanText(line)
			if not text:
				continue
			Message = f'{UserName}: {text}'
			try:
				Process.stdin.write(Message + '\n')
				Process.stdin.flush()
			except BrokenPipeError:
				return
			print('\033[F\033[K' + Fore.GREEN + Message)


def Handlinginput(Input, InputCheck, UserName):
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
			
		TempDir = tempfile.mkdtemp(prefix='blindwire-')
		key_path = os.path.join(TempDir, 'key.pem')
		cert_path = os.path.join(TempDir, 'cert.pem')

		cert_cmd = subprocess.run(["openssl","req","-x509","-newkey","rsa:4096","-keyout",key_path,"-out",cert_path,"-sha256","-days","7","-nodes","-subj","/C=XX/ST=null/L=null/O=null/OU=null/CN=null"], capture_output=True)

		if cert_cmd.returncode != 0:
			print(Fore.RED + "[x] Failed To Generate SSL Certificate")
			shutil.rmtree(TempDir)
			return
		fp_cmd = subprocess.run(["openssl", "x509", "-in", cert_path, "-noout", "-fingerprint", "-sha256"],capture_output=True,text=True)
		server_fp = fp_cmd.stdout.split("=")[1].strip()
		os.system("clear")
		print(Fore.YELLOW + "[^] Starting Local TLS Server on 127.0.0.1:8080")

		ServerStatus = subprocess.Popen(["stdbuf","-oL","openssl","s_server","-cert",cert_path,"-key",key_path,"-accept","127.0.0.1:8080","-quiet"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, errors="replace")
		time.sleep(1)
		shutil.rmtree(TempDir)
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
			ShowBanner(UserName)
			try:
				threading.Thread(target=SendInput, args=(ServerStatus, UserName), daemon=True).start()
				for line in ServerStatus.stdout:
					ShowMessage(line)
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

		else:
			print(Fore.YELLOW + "[^] Stopping Local TLS Server...")
			ServerStatus.terminate()
			ServerStatus.wait()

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
			elif not re.fullmatch(r"[a-z2-7]{56}\.onion", TakeOnionToken, re.IGNORECASE):
				print(Fore.YELLOW + "[x] Invalid .onion address (v3 address expected)")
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
					print(Fore.RED + '[!] Verification Skipped, The Server Identity Is Not Authenticated')
					break
				else:
					print(Fore.YELLOW + '[!] Please enter y or n')
					continue

			print(Fore.GREEN + "[*] Trying Connect To The Server")
			print(Fore.YELLOW + "[!] Please Wait")

			if expected_fp:
				ClientStatus = subprocess.Popen(["torsocks","stdbuf","-oL","openssl","s_client","-connect",f"{TakeOnionToken}:443","-ign_eof"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, errors="replace")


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
				ClientStatus = subprocess.Popen(["torsocks","stdbuf","-oL","openssl","s_client","-connect",f"{TakeOnionToken}:443",'-quiet'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, errors="replace")

			time.sleep(5)

			if ClientStatus.poll() is None:
				print(Fore.GREEN + "[*] Connected To Server Over Tor + TLS")
				print(Fore.YELLOW + "[!] Press Ctrl+C to stop the connection and exit")
				ShowBanner(UserName)
				try:
					threading.Thread(target=SendInput, args=(ClientStatus, UserName), daemon=True).start()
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
								ShowMessage(line)
					else:
						for line in ClientStatus.stdout:
							ShowMessage(line)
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



