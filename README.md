# CTF Tools

A curated collection of useful **resources, websites, and tools** to solve CTF challenges. Everything is divided by category to keep it organized during competitions.

It even contains some "obvious" links (like the ASCII table) because this page is meant to be kept open during CTFs — you never know what will come in handy!

This repo is for me, my CTF team, and anyone else who finds it useful.

> **Last verified: 2026-12-11.** Every GitHub link was checked for existence, archive status and renames, and every website link was fetched. Archived projects are removed, and renamed projects link to their current location. Re-check anytime with `python3 tools/check_links.py`.

## Contents

- [Want to contribute?](#want-to-contribute)
- [Training](#training)
- [General](#general)
- [Cryptography](#cryptography-my-favorite)
- [Steganography](#steganography)
- [Web](#web)
- [Pwn](#pwn)
- [Forensics](#forensics)
- [Reversing](#reversing)
- [Advanced Cryptography](#advanced-cryptography-my-favorite)
- [Mobile](#mobile)
- [OSINT](#osint)

---

## Want to contribute?

Feel free to open an **issue** or **pull request** if you have tools to add or improvements to suggest! See [CONTRIBUTING.md](CONTRIBUTING.md) for the entry format and the checks to run.

---

## Training

> A list of useful websites to train our skills and knowledge.

- [picoCTF](https://picoctf.org/): **CTF platform** for beginners and training
- [Google CTF](https://capturetheflag.withgoogle.com/): **CTF resources** from Google's CTF team
- [OverTheWire](https://overthewire.org/wargames/): **wargames** for learning security concepts
- [pwnable.kr](https://pwnable.kr/): **binary exploitation** practice challenges
- [CryptoHack](https://cryptohack.org/): **cryptography challenges** and learning platform
- [CTFtime](https://ctftime.org/): **CTF calendar**, team rankings, and writeups
- [google/google-ctf](https://github.com/google/google-ctf): **Google CTF challenges** and task repository
- [pwncollege/dojo](https://github.com/pwncollege/dojo): **Binary exploitation training** platform and dojo
- [juice-shop/juice-shop](https://github.com/juice-shop/juice-shop): **Vulnerable web app** for security training
- [WebGoat/WebGoat](https://github.com/WebGoat/WebGoat): **Deliberately insecure app** for web security lessons
- [OWASP/SecurityShepherd](https://github.com/OWASP/SecurityShepherd): **AppSec training platform** with gamified lessons
- [digininja/DVWA](https://github.com/digininja/DVWA): **Vulnerable web app** for penetration testing practice
- [vulhub/vulhub](https://github.com/vulhub/vulhub): **Vulnerable environments** based on Docker Compose
- [rapid7/metasploitable3](https://github.com/rapid7/metasploitable3): **Vulnerable VM builder** for Metasploit testing
- [madhuakula/kubernetes-goat](https://github.com/madhuakula/kubernetes-goat): **Kubernetes attack lab** for container security training
- [OWASP/crAPI](https://github.com/OWASP/crAPI): **Vulnerable API lab** for modern API security testing
- [OpenZeppelin/ethernaut](https://github.com/OpenZeppelin/ethernaut): **Web3 security game** based on Ethereum smart contracts
- [ctfs/write-ups-2017](https://github.com/ctfs/write-ups-2017): **CTF writeups archive** from 2017 competitions
- [OWASP/NodeGoat](https://github.com/OWASP/NodeGoat): **Node.js security training** application
- [OWASP/railsgoat](https://github.com/OWASP/railsgoat): **Rails vulnerable app** for framework security training
- [OWASP/Go-SCP](https://github.com/OWASP/Go-SCP): **Go secure coding practices** guide
- [Hack-with-Github/Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking): **Hacking resources index** with curated collections
- [The-Art-of-Hacking/h4cker](https://github.com/The-Art-of-Hacking/h4cker): **Hacking learning materials** and resource repository
- [trimstray/the-book-of-secret-knowledge](https://github.com/trimstray/the-book-of-secret-knowledge): **Security/sysadmin knowledge base** with extensive references
- [microsoft/Security-101](https://github.com/microsoft/Security-101): **Security fundamentals content** for beginners
- [nahamsec/Resources-for-Beginner-Bug-Bounty-Hunters](https://github.com/nahamsec/Resources-for-Beginner-Bug-Bounty-Hunters): **Bug-bounty starter resources** for new hunters

## General

### Tools

- [JohnHammond/katana](https://github.com/JohnHammond/katana): **automatic CTF challenge solver** written in Python 3
- [JohnHammond/ctf-katana](https://github.com/JohnHammond/ctf-katana): **listing of tools and commands** for CTF challenges (2018 reference)
- [gchq/CyberChef](https://github.com/gchq/CyberChef): **Cyber Swiss Army Knife** for encoding, encryption and data analysis ([web app](https://gchq.github.io/CyberChef/), [offline ZIP](https://github.com/gchq/CyberChef/releases/latest))
- [cryptii](https://cryptii.com/): online **modular converter** for encodings and encryption
- [hexed.it](https://hexed.it/): browser-based **hex editor** for online and offline files
- [regex101](https://regex101.com/): online **regular expression** tester and debugger
- [CTFd/CTFd](https://github.com/CTFd/CTFd): **CTF hosting platform** for running your own competition
- [zardus/ctf-tools](https://github.com/zardus/ctf-tools): **setup scripts** for security research tools
- [fortra/impacket](https://github.com/fortra/impacket): **Python classes for network protocols** such as SMB and Kerberos
- [Hackplayers/evil-winrm](https://github.com/Hackplayers/evil-winrm): **WinRM shell** for Windows remote management during testing
- [nmap/nmap](https://github.com/nmap/nmap): **Network discovery and scanning** utility
- [wireshark/wireshark](https://github.com/wireshark/wireshark): **Packet analysis** and network protocol inspection tool
- [secdev/scapy](https://github.com/secdev/scapy): **Packet crafting library** for network manipulation
- [bettercap/bettercap](https://github.com/bettercap/bettercap): **Network attack and monitoring** framework
- [mitmproxy/mitmproxy](https://github.com/mitmproxy/mitmproxy): **Interactive proxy toolkit** for HTTP/HTTPS interception
- [bee-san/RustScan](https://github.com/bee-san/RustScan): **Fast port scanner** with automatic nmap integration
- [zmap/zmap](https://github.com/zmap/zmap): **Internet-wide scanner** for large-scale network surveys
- [Ettercap/Ettercap](https://github.com/Ettercap/Ettercap): **LAN MITM toolkit** for network sniffing and interception
- [netsniff-ng/netsniff-ng](https://github.com/netsniff-ng/netsniff-ng): **Packet capture toolkit** for high-performance networking
- [crowdsecurity/crowdsec](https://github.com/crowdsecurity/crowdsec): **Collaborative IPS engine** with community threat sharing
- [aquasecurity/trivy](https://github.com/aquasecurity/trivy): **Vulnerability/misconfiguration/secrets scanner** for containers and code
- [gitleaks/gitleaks](https://github.com/gitleaks/gitleaks): **Secret scanning** tool for detecting leaked credentials in repos
- [trufflesecurity/trufflehog](https://github.com/trufflesecurity/trufflehog): **Secret discovery** scanner with deep git history analysis
- [rapid7/metasploit-framework](https://github.com/rapid7/metasploit-framework): **Exploit framework** with thousands of modules
- [trustedsec/social-engineer-toolkit](https://github.com/trustedsec/social-engineer-toolkit): **Social engineering toolkit** for phishing and payload delivery
- [beefproject/beef](https://github.com/beefproject/beef): **Browser exploitation framework** for XSS and hooking

### Resources

- [ASCII table](https://www.asciitable.com/): character codes in hex, octal, decimal and HTML
- [CTF-Wiki/CTF-Wiki](https://github.com/CTF-Wiki/CTF-Wiki): **CTF knowledge base** covering the basic techniques, organized by topic
- [apsdehal/awesome-ctf](https://github.com/apsdehal/awesome-ctf): **curated list** of CTF frameworks, libraries, resources and software

**Try a CyberChef recipe.** Enter `NDMgNTQgNDY=` and add **From Base64**. The output is `43 54 46`. Add **From Hex** below it to read `CTF`.

## Cryptography [My Favorite]

### Tools

- [dCode](https://www.dcode.fr/): **crypto heaven**: ciphers, calculators and solvers in one place
- [quipqiup](https://quipqiup.com/): online **substitution cipher solver** (cryptoquip and cryptogram solver)
- [Vigenere Solver](https://www.guballa.de/vigenere-solver): very good online **Vigenere cipher solver** with brute force
- [Substitution Solver](https://www.guballa.de/substitution-solver): very good online **substitution cipher solver** with brute force
- [RSA Calculator](https://www.dcode.fr/rsa-cipher): online **RSA calculator** with encryption and decryption
- [Inverse mod N Calculator](https://www.dcode.fr/modular-inverse): compute the **modular inverse** of a number
- [XOR Cipher](https://www.dcode.fr/xor-cipher): online **XOR calculator** and decoder
- [Sage Cell](https://sagecell.sagemath.org/): online **Sage environment** for big-number and crypto calculations
- [SageMath](https://www.sagemath.org/): comprehensive open-source **math system** for cryptanalysis
- [RsaCtfTool/RsaCtfTool](https://github.com/RsaCtfTool/RsaCtfTool): **RSA attack tool** for CTFs: recover private keys from weak public keys
- [FactorDB](https://factordb.com/): find **well-known integer factorizations**
- [CrackStation](https://crackstation.net/): online **hash lookup** for MD5, SHA1 and other common hashes
- [Online Hash Crack](https://www.onlinehashcrack.com/): online **hash and password recovery** service
- [Zip File Password Recovery](https://www.dcode.fr/zip-password): online **ZIP password** brute-force recovery
- [Crunch](https://www.kali.org/tools/crunch/): Linux tool to **create custom wordlists** for attacks
- [psypanda/hashID](https://github.com/psypanda/hashID): **hash type identification**
- [bee-san/Name-That-Hash](https://github.com/bee-san/Name-That-Hash): **hash type identification** for common hash formats
- [Morse Code Translator](https://www.dcode.fr/morse-code): translate **Morse code**
- [DTMF Decoder](https://www.dcode.fr/dtmf-code): decode **DTMF tones** from audio
- [Boxentriq](https://www.boxentriq.com/code-breaking): **cipher and code-breaking tools** for CTF puzzles
- [Z3](https://github.com/Z3Prover/z3): **SMT solver** for constraint and equation puzzles
- [gmpy2/gmpy2](https://github.com/gmpy2/gmpy2): **multiple-precision arithmetic** for Python (GMP, MPFR, MPC)
- [Legrandin/pycryptodome](https://github.com/Legrandin/pycryptodome): self-contained **Python cryptographic library**
- [hellman/xortool](https://github.com/hellman/xortool): analyze **multi-byte XOR** ciphers
- [kimci86/bkcrack](https://github.com/kimci86/bkcrack): **known-plaintext attack** on legacy ZIP encryption
- [strozfriedberg/PadBuster](https://github.com/strozfriedberg/PadBuster): automated **padding oracle** attacks
- [iagox86/hash_extender](https://github.com/iagox86/hash_extender): **length extension attacks** on MD4, MD5, SHA-1 and SHA-2 hashes
- [openwall/john](https://github.com/openwall/john): **Password cracking** framework with hundreds of hash types
- [hashcat/hashcat](https://github.com/hashcat/hashcat): **Password recovery engine** supporting distributed cracking
- [bee-san/Ciphey](https://github.com/bee-san/Ciphey): **Automated decryption** of ciphertexts without knowing the key or cipher
- [nccgroup/featherduster](https://github.com/nccgroup/featherduster): **Cryptanalysis tool** for automated cipher identification and attacks
- [corkami/collisions](https://github.com/corkami/collisions): **Hash collision examples** for MD5, SHA1, and other algorithms
- [ius/rsatool](https://github.com/ius/rsatool): **RSA key utility** for parameter calculation and manipulation
- [pyca/cryptography](https://github.com/pyca/cryptography): **Python crypto library** for practical encryption operations
- [zmap/zcrypto](https://github.com/zmap/zcrypto): **TLS/crypto research library** for custom certificate analysis
- [openssl/openssl](https://github.com/openssl/openssl): **TLS/crypto library** for encryption and certificate handling
- [jedisct1/libsodium](https://github.com/jedisct1/libsodium): **Modern crypto library** with easy-to-use API

## Steganography

### Tools

- [Aperi'Solve](https://www.aperisolve.fr/): **one of the best online tools**: online image steganography analyzer
- [StegOnline](https://georgeom.net/StegOnline/upload): upload an image to **modify and extract data**
- [Stegseek](https://github.com/RickdeJager/stegseek): fastest **steghide cracker** that recovers hidden data from files
- [steghide](https://steghide.sourceforge.net/): official site for the **Steghide** tool
- [zsteg](https://github.com/zed-0xff/zsteg): **detect hidden data** in PNG and BMP files
- [stegoVeritas](https://github.com/bannsec/stegoVeritas): **Python stego tool**, installable with pip

## Web

### Tools

- [CSP Evaluator](https://csp-evaluator.withgoogle.com/): Google **CSP evaluator** that flags Content Security Policy weaknesses and bypass possibilities
- [crt.sh](https://crt.sh/): search **certificate transparency logs** by domain
- [sqlmapproject/sqlmap](https://github.com/sqlmapproject/sqlmap): **SQL injection testing** automation tool
- [zaproxy/zaproxy](https://github.com/zaproxy/zaproxy): **DAST proxy/scanner** for web application security
- [drwetter/testssl.sh](https://github.com/drwetter/testssl.sh): **TLS/SSL testing** script for server configuration analysis
- [sullo/nikto](https://github.com/sullo/nikto): **Web server scanner** for vulnerabilities and misconfigurations
- [projectdiscovery/nuclei](https://github.com/projectdiscovery/nuclei): **Template-based scanner** for fast vulnerability detection
- [projectdiscovery/nuclei-templates](https://github.com/projectdiscovery/nuclei-templates): **Nuclei detection templates** community collection
- [commixproject/commix](https://github.com/commixproject/commix): **Command-injection testing** automation tool
- [wpscanteam/wpscan](https://github.com/wpscanteam/wpscan): **WordPress scanner** for plugin and theme vulnerabilities
- [epi052/feroxbuster](https://github.com/epi052/feroxbuster): **Content discovery** tool for web path enumeration
- [OJ/gobuster](https://github.com/OJ/gobuster): **Directory, file, DNS and vhost** brute-forcing tool
- [hakluke/hakrawler](https://github.com/hakluke/hakrawler): **Web crawler** for endpoint discovery and link extraction
- [tomnomnom/meg](https://github.com/tomnomnom/meg): **Mass HTTP fetcher** for concurrent request testing
- [ticarpi/jwt_tool](https://github.com/ticarpi/jwt_tool): **JWT testing toolkit** for token manipulation and attacks
- [assetnote/kiterunner](https://github.com/assetnote/kiterunner): **API content discovery** tool for route enumeration
- [EnableSecurity/wafw00f](https://github.com/EnableSecurity/wafw00f): **WAF fingerprinting** tool for firewall identification
- [defparam/smuggler](https://github.com/defparam/smuggler): **HTTP smuggling testing** tool for request tunneling detection
- [PortSwigger/http-request-smuggler](https://github.com/PortSwigger/http-request-smuggler): **HTTP request smuggling** scanner by PortSwigger
- [andresriancho/w3af](https://github.com/andresriancho/w3af): **Web app attack/audit** framework for vulnerability discovery
- [RUB-NDS/CORStest](https://github.com/RUB-NDS/CORStest): **CORS misconfiguration testing** tool for policy bypass checks
- [urbanadventurer/WhatWeb](https://github.com/urbanadventurer/WhatWeb): **Web fingerprinting** tool for technology identification
- [s0md3v/XSStrike](https://github.com/s0md3v/XSStrike): **XSS scanner**
- [hahwul/dalfox](https://github.com/hahwul/dalfox): **XSS scanner and utility** focused on automation
- [swisskyrepo/SSRFmap](https://github.com/swisskyrepo/SSRFmap): **SSRF fuzzer and exploitation** tool
- [ambionics/phpggc](https://github.com/ambionics/phpggc): **PHP unserialize() payload** library and generator
- [frohoff/ysoserial](https://github.com/frohoff/ysoserial): **Java deserialization payload** generator
- [pwntester/ysoserial.net](https://github.com/pwntester/ysoserial.net): **.NET deserialization payload** generator

### Resources

- [swisskyrepo/PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings): **Payloads and bypasses** for web application security and CTFs
- [HackTricks-wiki/hacktricks](https://github.com/HackTricks-wiki/hacktricks): **Techniques and notes** from CTFs and real-world testing

## Pwn

### Tools

- [Syscall Reference](https://filippo.io/linux-syscall-table/): searchable **Linux x86-64 syscall table** with register values
- [Online x86 assembler](https://defuse.ca/online-x86-assembler.htm): **x86 / x64 assembler** in the browser
- [libc database](https://libc.rip/): find **possible libc versions** by symbol name and offset
- [Binary Ninja](https://binary.ninja/): **binary analysis and decompiler** platform (commercial)
- [DogBolt](https://dogbolt.org/): compare **decompiler output** from several tools side by side, including Ghidra and Binary Ninja
- [shellphish/how2heap](https://github.com/shellphish/how2heap): **Heap exploitation techniques** educational repository
- [Gallopsled/pwntools](https://github.com/Gallopsled/pwntools): **CTF/exploit dev framework** for rapid binary exploitation
- [JonathanSalwan/ROPgadget](https://github.com/JonathanSalwan/ROPgadget): **ROP gadget finder** for binaries
- [sashs/Ropper](https://github.com/sashs/Ropper): display file information and **find ROP gadgets** for several architectures
- [david942j/one_gadget](https://github.com/david942j/one_gadget): find **one-gadget RCE** offsets in libc
- [slimm609/checksec](https://github.com/slimm609/checksec): check the **security protections** of binaries
- [io12/pwninit](https://github.com/io12/pwninit): automate the **setup of binary exploit challenges**
- [david942j/seccomp-tools](https://github.com/david942j/seccomp-tools): **seccomp filter analysis** tools
- [RPISEC/MBE](https://github.com/RPISEC/MBE): **Binary exploitation course** with hands-on labs
- [AFLplusplus/AFLplusplus](https://github.com/AFLplusplus/AFLplusplus): **Fuzzing framework** with coverage-guided mutation
- [QilingFramework/qiling](https://github.com/QilingFramework/qiling): **Binary emulation framework** with cross-platform support
- [angr/angr](https://github.com/angr/angr): **Binary analysis platform** with automated exploitation capabilities
- [pwndbg/pwndbg](https://github.com/pwndbg/pwndbg): **GDB exploit-dev plugin** with enhanced debugging features
- [hugsy/gef](https://github.com/hugsy/gef): **GDB enhanced features** for exploit development and reversing
- [longld/peda](https://github.com/longld/peda): **GDB exploit dev assistant** with Python enhancements
- [scwuaptx/Pwngdb](https://github.com/scwuaptx/Pwngdb): **GDB plugin for pwn** with heap and libc helpers
- [niklasb/libc-database](https://github.com/niklasb/libc-database): **Libc identification** database for ROP and ret2libc
- [xairy/linux-kernel-exploitation](https://github.com/xairy/linux-kernel-exploitation): **Kernel exploitation notes** and techniques collection
- [google/honggfuzz](https://github.com/google/honggfuzz): **Security-oriented fuzzer** with feedback-driven fuzzing
- [nomi-sec/PoC-in-GitHub](https://github.com/nomi-sec/PoC-in-GitHub): **PoC tracker** for public proof-of-concept exploits
- [SecWiki/windows-kernel-exploits](https://github.com/SecWiki/windows-kernel-exploits): **Windows kernel exploits** collection and resources
- [googleprojectzero/fuzzilli](https://github.com/googleprojectzero/fuzzilli): **JavaScript engine fuzzer** with structured mutation
- [googleprojectzero/Jackalope](https://github.com/googleprojectzero/Jackalope): **Coverage-guided fuzzer** for binary targets
- [google/syzkaller](https://github.com/google/syzkaller): **Kernel fuzzer** for Linux syscall fuzzing

## Forensics

### Tools

- [Forensically](https://29a.ch/photo-forensics/): **online photo forensics** tools to extract hidden data from images
- [Autopsy](https://www.sleuthkit.org/autopsy/): **digital forensics platform** built on The Sleuth Kit
- [Foremost](https://www.kali.org/tools/foremost/): **file carving** by header and footer signatures
- [ExifTool](https://exiftool.org/): **metadata reader and writer** for images, audio and documents
- [binwalk](https://github.com/ReFirmLabs/binwalk): **firmware analysis** tool for finding and extracting embedded files
- [bulk_extractor](https://github.com/simsong/bulk_extractor): scan files and disk images for **emails, URLs and card numbers** without parsing the file system
- [sleuthkit/sleuthkit](https://github.com/sleuthkit/sleuthkit): **Disk forensic toolkit** for filesystem analysis
- [volatilityfoundation/volatility3](https://github.com/volatilityfoundation/volatility3): **Modern memory forensics** framework (Python 3)
- [Velocidex/velociraptor](https://github.com/Velocidex/velociraptor): **Endpoint visibility/DFIR** platform for incident response
- [google/grr](https://github.com/google/grr): **Remote live forensics** framework for enterprise hunting
- [log2timeline/plaso](https://github.com/log2timeline/plaso): **Timeline generation** engine for super timelining
- [google/timesketch](https://github.com/google/timesketch): **Collaborative timeline analysis** for forensic investigations
- [google/turbinia](https://github.com/google/turbinia): **Forensic automation** framework for scalable processing
- [ForensicArtifacts/artifacts](https://github.com/ForensicArtifacts/artifacts): **Forensic artifact definitions** for cross-tool compatibility
- [DFIR-ORC/dfir-orc](https://github.com/DFIR-ORC/dfir-orc): **Live response collector** for Windows evidence gathering
- [Cyb3rWard0g/HELK](https://github.com/Cyb3rWard0g/HELK): **Hunt ELK stack** for threat hunting and log analysis
- [JPCERTCC/LogonTracer](https://github.com/JPCERTCC/LogonTracer): **Logon event visualization** for attack path analysis
- [WithSecureOpenSource/chainsaw](https://github.com/WithSecureOpenSource/chainsaw): **Windows event hunting** with Sigma rule support
- [Yamato-Security/hayabusa](https://github.com/Yamato-Security/hayabusa): **Windows event triage** with fast forensics parsing
- [EricZimmerman/RegistryPlugins](https://github.com/EricZimmerman/RegistryPlugins): **Registry parser plugins** for Windows artifact extraction
- [EricZimmerman/RECmd](https://github.com/EricZimmerman/RECmd): **Windows registry parser** command-line tool
- [EricZimmerman/AmcacheParser](https://github.com/EricZimmerman/AmcacheParser): **Amcache artifact parser** for execution evidence
- [SekoiaLab/Fastir_Collector](https://github.com/SekoiaLab/Fastir_Collector): **Windows evidence collection** tool for IR
- [mandiant/commando-vm](https://github.com/mandiant/commando-vm): **Windows security distro** for penetration testing and forensics
- [Invoke-IR/PowerForensics](https://github.com/Invoke-IR/PowerForensics): **PowerShell forensics** module for live disk analysis

### Resources

**Packet capture practice.** Which IPv4 address did the DHCP server assign to the client?
Download Wireshark’s four-packet [dhcp.pcap sample](https://raw.githubusercontent.com/wireshark/wireshark/v4.4.0/test/captures/dhcp.pcap) and read it locally with [tcpdump](https://www.tcpdump.org/manpages/tcpdump.1.html).

```sh
tcpdump -nn -v -r dhcp.pcap
```

<details>
<summary>Check your answer</summary>

The client received `192.168.0.10`. Follow DHCP option 53 through Discover, Offer, Request, and ACK. In the ACK packet, `Your-IP` shows the assigned address and `Server-ID` identifies the server as `192.168.0.1`.

</details>

## Reversing

### Tools

- [Java decompilers](https://www.javadecompilers.com/): online **Java decompiler**
- [strings (GNU Binutils)](https://www.gnu.org/software/binutils/): extract **printable strings** from binaries
- [radareorg/radare2](https://github.com/radareorg/radare2): **Reverse engineering framework** with disassembler and debugger
- [rizinorg/rizin](https://github.com/rizinorg/rizin): **Reverse engineering framework** and command-line toolset (a radare2 fork)
- [rizinorg/cutter](https://github.com/rizinorg/cutter): **GUI reverse engineering platform** powered by rizin
- [NationalSecurityAgency/ghidra](https://github.com/NationalSecurityAgency/ghidra): **Software reverse engineering** suite by NSA
- [x64dbg/x64dbg](https://github.com/x64dbg/x64dbg): **Windows debugger** for x64 and x32 applications
- [horsicq/Detect-It-Easy](https://github.com/horsicq/Detect-It-Easy): **File type/packer detection** for malware identification
- [upx/upx](https://github.com/upx/upx): **Executable packer and unpacker**
- [mandiant/capa](https://github.com/mandiant/capa): **Malware capability detection** with rule-based analysis
- [mandiant/capa-rules](https://github.com/mandiant/capa-rules): **Capa rule set** for behavior identification
- [mandiant/flare-vm](https://github.com/mandiant/flare-vm): **Malware analysis VM** with pre-installed reversing tools
- [mandiant/flare-floss](https://github.com/mandiant/flare-floss): **String deobfuscation** for encoded malware strings
- [mandiant/speakeasy](https://github.com/mandiant/speakeasy): **Windows malware emulator** for API behavior analysis
- [avast/retdec](https://github.com/avast/retdec): **Retargetable decompiler** for multiple architectures
- [zrax/pycdc](https://github.com/zrax/pycdc): **Python bytecode decompiler** (C++)
- [rocky/python-uncompyle6](https://github.com/rocky/python-uncompyle6): **Cross-version Python bytecode decompiler**
- [icsharpcode/ILSpy](https://github.com/icsharpcode/ILSpy): **.NET decompiler** with cross-platform support
- [hasherezade/pe-sieve](https://github.com/hasherezade/pe-sieve): **Process scanner** for in-memory malware detection
- [hasherezade/hollows_hunter](https://github.com/hasherezade/hollows_hunter): **Process hollowing detector** for injection analysis
- [lief-project/LIEF](https://github.com/lief-project/LIEF): **Executable parsing/manipulation** library for PE/ELF/MachO
- [DynamoRIO/dynamorio](https://github.com/DynamoRIO/dynamorio): **Dynamic instrumentation** platform for runtime analysis
- [capstone-engine/capstone](https://github.com/capstone-engine/capstone): **Disassembly framework** with multi-architecture support
- [unicorn-engine/unicorn](https://github.com/unicorn-engine/unicorn): **CPU emulator** for lightweight binary execution
- [keystone-engine/keystone](https://github.com/keystone-engine/keystone): **Assembler framework** for multi-platform shellcode
- [WerWolv/ImHex](https://github.com/WerWolv/ImHex): **Hex editor/reverse toolkit** with pattern language
- [corkami/pocs](https://github.com/corkami/pocs): **Binary format PoCs** for file structure research
- [vxunderground/MalwareSourceCode](https://github.com/vxunderground/MalwareSourceCode): **Malware source archive** for analysis and education

## Advanced Cryptography [My Favorite]

### Lattice-Based Cryptography
- [Lattice Challenge](https://www.latticechallenge.org/): online platform to **test and benchmark lattice reduction algorithms** against hard SVP/CVP instances
- [fpylll](https://github.com/fplll/fpylll): Python library for **lattice reduction algorithms** (LLL, BKZ) with exact arithmetic
- [G6K](https://github.com/fplll/g6k): General Sieve Kernel for **lattice sieving**, a state-of-the-art SVP solver

### Elliptic Curve Cryptography
- [SageMath](https://www.sagemath.org/): built-in **elliptic curve operations, point counting, and discrete log** computations
- [jvdsn/crypto-attacks](https://github.com/jvdsn/crypto-attacks): Python implementations of **Smart's attack, ECDSA nonce reuse, MOV attack, Frey-Rück attack and singular curve attacks**, plus RSA attacks such as Bleichenbacher's, CRT fault, partial key exposure, Manger's and stereotyped message attacks
- [ECDSA Nonce Reuse Attack](https://github.com/pcaversaccio/ecdsa-nonce-reuse-attack): Python tool to **recover private keys from reused nonces** in ECDSA signatures
- [ECDSA Nonce Reuse Playground](https://github.com/NotSoSecure/ecdsa-nonce-reuse-attack-playground): educational **CTF-style playground** for practicing ECDSA nonce reuse exploitation

### RSA Advanced Attacks
- [ROCA Detector](https://github.com/crocs-muni/roca): detects **weak RSA keys** from Infineon chips (the ROCA vulnerability)
- [Coppersmith's Method](https://github.com/mimoo/RSA-and-LLL-attacks): attacking RSA via **lattice reduction (LLL)** and Coppersmith's method for small roots of polynomials modulo N
- [RSA-Attacks](https://github.com/Skryptonyte/RSA-Attacks): Sage implementations of **Håstad's broadcast attack, the common modulus attack, Wiener's attack, and the Franklin-Reiter related message attack**
- [Partial Key Exposure Attack](https://github.com/MengceZheng/PKEA_CPRSA): Python/Sage implementation of **lattice-based partial key exposure on Common Prime RSA**

### Post-Quantum Cryptography
- [CRYSTALS-Kyber](https://github.com/pq-crystals/kyber): NIST-selected **post-quantum key encapsulation mechanism** (lattice-based)
- [CRYSTALS-Dilithium](https://github.com/pq-crystals/dilithium): NIST-selected **post-quantum digital signature scheme**
- [SPHINCS+](https://github.com/sphincs/sphincsplus): stateless **hash-based signature scheme** for post-quantum security
- [liboqs](https://github.com/open-quantum-safe/liboqs): C library for **prototyping quantum-resistant cryptography**

### Zero-Knowledge Proofs
- [libsnark](https://github.com/scipr-lab/libsnark): C++ library for **zk-SNARKs** (succinct non-interactive zero-knowledge proofs)
- [circom](https://github.com/iden3/circom): compiler for **zk-SNARK circuits** with practical constraint generation
- [ZoKrates](https://github.com/Zokrates/ZoKrates): toolbox for **zk-SNARKs on Ethereum** with high-level language abstractions

### Cryptanalysis Frameworks
- [CryptoMiniSat](https://github.com/msoos/cryptominisat): advanced **SAT solver** with XOR clause support for algebraic cryptanalysis
- [M4RI](https://github.com/malb/m4ri): library for **fast arithmetic with dense matrices over GF(2)**, useful for linear cryptanalysis

### Advanced Resources
- [Cryptopals](https://cryptopals.com/): modern **hands-on cryptography challenges** covering timing attacks, CBC padding oracles, and more
- [IACR ePrint Archive](https://eprint.iacr.org/): preprint server for **latest cryptography research papers**
- [A Graduate Course in Applied Cryptography](https://toc.cryptobook.us/): free textbook by **Boneh and Shoup** covering advanced topics
- [Handbook of Applied Cryptography](https://cacr.uwaterloo.ca/hac/): classic reference by **Menezes, van Oorschot, and Vanstone**, with all chapters free to download

## Mobile

### Tools

- [MobSF/Mobile-Security-Framework-MobSF](https://github.com/MobSF/Mobile-Security-Framework-MobSF): **Mobile security testing** framework for Android and iOS
- [MobSF/mobsfscan](https://github.com/MobSF/mobsfscan): **Mobile SAST** for static analysis of mobile apps
- [sensepost/objection](https://github.com/sensepost/objection): **Runtime mobile exploration** with Frida-based instrumentation
- [iBotPeaches/Apktool](https://github.com/iBotPeaches/Apktool): **Android APK reverse engineering** for disassembly and rebuilding
- [skylot/jadx](https://github.com/skylot/jadx): **Android decompiler** for Java and Kotlin source recovery from DEX and APK files
- [androguard/androguard](https://github.com/androguard/androguard): **Android analysis framework** for malware and app inspection
- [google/smali](https://github.com/google/smali): **smali/baksmali** assembler and disassembler for Android DEX bytecode (maintained fork)
- [LSPosed/LSPosed](https://github.com/LSPosed/LSPosed): **Android hooking framework** for runtime method interception
- [mvt-project/mvt](https://github.com/mvt-project/mvt): **Mobile verification toolkit** for spyware and compromise detection
- [nowsecure/r2frida](https://github.com/nowsecure/r2frida): **Frida/radare2 integration** for dynamic mobile analysis
- [AloneMonkey/frida-ios-dump](https://github.com/AloneMonkey/frida-ios-dump): **iOS app dump helper** for decrypted binary extraction
- [ptoomey3/Keychain-Dumper](https://github.com/ptoomey3/Keychain-Dumper): **iOS keychain dumper** to check keychain items available after jailbreak
- [nabla-c0d3/ssl-kill-switch2](https://github.com/nabla-c0d3/ssl-kill-switch2): **iOS SSL pinning bypass** for traffic interception
- [ReversecLabs/drozer](https://github.com/ReversecLabs/drozer): **Android security assessment** framework for attack surface mapping
- [linkedin/qark](https://github.com/linkedin/qark): **Android app scanner** for vulnerability identification
- [frida/frida](https://github.com/frida/frida): **Dynamic instrumentation** toolkit for multi-platform runtime manipulation
- [OWASP/igoat](https://github.com/OWASP/igoat): **iOS vulnerable app** for mobile security training

### Resources

- [OWASP/mastg](https://github.com/OWASP/mastg): **Mobile app testing guide** with comprehensive test cases
- [OWASP/masvs](https://github.com/OWASP/masvs): **Mobile security standard** for verification requirements
- [ashishb/android-security-awesome](https://github.com/ashishb/android-security-awesome): **Android security resources** curated list
- [dweinstein/awesome-frida](https://github.com/dweinstein/awesome-frida): **Frida resources** for dynamic instrumentation

## OSINT

- [Wayback Machine](https://web.archive.org/): **webpage archive at a certain time**
- [owasp-amass/amass](https://github.com/owasp-amass/amass): **Attack-surface enumeration** with deep DNS and web mapping
- [projectdiscovery/subfinder](https://github.com/projectdiscovery/subfinder): **Subdomain discovery** with passive and active sources
- [projectdiscovery/dnsx](https://github.com/projectdiscovery/dnsx): **DNS toolkit** for fast multi-purpose DNS probing
- [projectdiscovery/httpx](https://github.com/projectdiscovery/httpx): **HTTP probing toolkit** with advanced fingerprinting
- [projectdiscovery/naabu](https://github.com/projectdiscovery/naabu): **Port scanner** with host discovery capabilities
- [projectdiscovery/katana](https://github.com/projectdiscovery/katana): **Crawling and spidering** tool for modern web endpoints
- [tomnomnom/assetfinder](https://github.com/tomnomnom/assetfinder): **Domain asset discovery** with recursive enumeration
- [tomnomnom/httprobe](https://github.com/tomnomnom/httprobe): **HTTP service probing** for live web server detection
- [tomnomnom/waybackurls](https://github.com/tomnomnom/waybackurls): **Wayback URL collection** from Archive.org historical data
- [tomnomnom/gf](https://github.com/tomnomnom/gf): **Pattern matching wrapper** for grep on URLs and responses
- [lc/gau](https://github.com/lc/gau): **GetAllURLs crawler** with multiple source aggregation
- [ffuf/ffuf](https://github.com/ffuf/ffuf): **Fast web fuzzer** for directory and parameter discovery
- [maurosoria/dirsearch](https://github.com/maurosoria/dirsearch): **Web path brute forcing** with wordlist optimization
- [s0md3v/Photon](https://github.com/s0md3v/Photon): **Web crawler** for OSINT data extraction and API mapping
- [laramies/theHarvester](https://github.com/laramies/theHarvester): **OSINT recon** tool for email and subdomain gathering
- [sherlock-project/sherlock](https://github.com/sherlock-project/sherlock): **Username hunting** across hundreds of social platforms
- [soxoj/maigret](https://github.com/soxoj/maigret): **Account enumeration** with detailed profile parsing
- [smicallef/spiderfoot](https://github.com/smicallef/spiderfoot): **OSINT automation** platform with modular reconnaissance
- [sundowndev/PhoneInfoga](https://github.com/sundowndev/PhoneInfoga): **Phone-number OSINT** with advanced lookup techniques
- [qeeqbox/social-analyzer](https://github.com/qeeqbox/social-analyzer): **Social profile analysis** for identity correlation

