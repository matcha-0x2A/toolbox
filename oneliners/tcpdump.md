# Tcpdump & Analyse Réseau Rapide

## Captures rapides
```bash
# Capturer tout le trafic sur tun0 (VPN CTF) dans un pcap
sudo tcpdump -i tun0 -w capture.pcap

# Capturer uniquement HTTP/ICMP (ex. vérifier un ping RCE blind)
sudo tcpdump -i tun0 icmp -n
sudo tcpdump -i tun0 tcp port 80 or tcp port 8000 -A -n

# Filtrer par hôte et exclure SSH
sudo tcpdump -i eth0 host 10.10.10.5 and not port 22 -n

# Lire un pcap et extraire les chaînes ASCII (requêtes HTTP, creds en clair)
tcpdump -r capture.pcap -A | grep -iE 'pass|user|flag|cookie|authorization'
```

## Tshark (CLI Wireshark)
```bash
# Lister les requêtes HTTP
tshark -r capture.pcap -Y "http.request" -T fields -e http.host -e http.request.uri

# Suivre un flux TCP spécifique
tshark -r capture.pcap -q -z follow,tcp,ascii,0
```
