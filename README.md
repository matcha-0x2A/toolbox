# Toolbox

Boîte à outils perso : utilitaires pour la sécurité, le CTF, le réseau, l'encodage, le reverse et le développement CLI.

---

## Encodage, Crypto & Data
- [**CyberChef**](https://gchq.github.io/CyberChef/) — Le couteau suisse web du GCHQ (encodages, chiffrement, compression, parsing binaire, recettes chaînées).
- [**Hashcat**](https://hashcat.net/hashcat/) — Outil de cassage de mots de passe accéléré par GPU/CPU (dictionnaire, force brute, règles, masques).

  Exemples pour **MD5** (`-m 0` brut, `-m 20` salé `md5($salt.$pass)`) :
  ```bash
  # Attaque par dictionnaire (-a 0)
  hashcat -m 0 -a 0 hashes.txt rockyou.txt

  # Attaque par dictionnaire avec règles
  hashcat -m 0 -a 0 hashes.txt rockyou.txt -r rules/best64.rule

  # Attaque par masque / brute-force (-a 3), ex. 4 chiffres
  hashcat -m 0 -a 3 hashes.txt ?d?d?d?d

  # MD5 salé en préfixe (-m 20, format hash:salt — ex. APOP POP3)
  hashcat -m 20 -a 0 apop.hash rockyou.txt

  # Afficher les hash déjà cassés (depuis le potfile)
  hashcat -m 0 hashes.txt --show
  ```

---

## Wordlists & Payloads
- [**SecLists**](https://github.com/danielmiessler/SecLists) — La référence pour les wordlists (mots de passe, usernames, fuzzing, découverte de chemins/sous-domaines, patterns…).
  ```bash
  git clone --depth 1 https://github.com/danielmiessler/SecLists.git
  ```
- [**PayloadsAllTheThings**](https://github.com/swisskyrepo/PayloadsAllTheThings) — Collection de payloads, bypasses et méthodologies pour le pentest web et les CTF (SQLi, XSS, SSTI, SSRF, RCE…).
  ```bash
  git clone --depth 1 https://github.com/swisskyrepo/PayloadsAllTheThings.git
  ```

---

## Web & Proxy
- *(À compléter : ex. Burp Suite, mitmproxy, ffuf, curl, jq…)*

---

## Réseau & Recon
- *(À compléter : ex. nmap, tcpdump, Wireshark, socat, netcat…)*

---

## Reverse, Binary & Pwn
- *(À compléter : ex. Ghidra, radare2, gdb/pwndbg, pwntools, binwalk…)*

---

## Forensics & OSINT
- *(À compléter : ex. strings, exiftool, volatility, steghide…)*

---

## CLI & Dev
- *(À compléter : ex. ripgrep, fd, fzf, tmux, jq…)*
