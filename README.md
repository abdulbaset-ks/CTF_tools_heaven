# CTF Tools

A curated collection of useful **resources, websites, and tools** to solve CTF challenges. Everything is divided by category to keep it organized during competitions.

It even contains some "obvious" links (like the ASCII table) because this page is meant to be kept open during CTFs — you never know what will come in handy!

This repo is for me, my CTF team, and anyone else who finds it useful.

---

## Want to contribute?

Feel free to open an **issue** or **pull request** if you have tools to add or improvements to suggest!

---

## Training

> A list of useful websites to train our skills and knowledge.

- picoCTF: **CTF platform** for beginners and training
- capturetheflag: **CTF resources** and competition listings
- overthewire: **wargames** for learning security concepts
- pwnable: **binary exploitation** practice challenges
- [facebook/fbctf](https://github.com/facebook/fbctf): **CTF platform** for hosting competitions and training
- [google/google-ctf](https://github.com/google/google-ctf): **Google CTF challenges** and task repository
- [pwncollege/pwncollege](https://github.com/pwncollege/pwncollege): **Binary exploitation training** platform and dojo
- [juice-shop/juice-shop](https://github.com/juice-shop/juice-shop): **Vulnerable web app** for security training
- [OWASP/WebGoat](https://github.com/OWASP/WebGoat): **Vulnerable training app** for web security lessons
- [OWASP/SecurityShepherd](https://github.com/OWASP/SecurityShepherd): **AppSec training platform** with gamified lessons
- [digininja/DVWA](https://github.com/digininja/DVWA): **Vulnerable web app** for penetration testing practice
- [vulhub/vulhub](https://github.com/vulhub/vulhub): **Vulnerable environments** based on Docker Compose
- [rapid7/metasploitable3](https://github.com/rapid7/metasploitable3): **Vulnerable VM builder** for Metasploit testing
- [madhuakula/kubernetes-goat](https://github.com/madhuakula/kubernetes-goat): **Kubernetes attack lab** for container security training
- [OWASP/crAPI](https://github.com/OWASP/crAPI): **Vulnerable API lab** for modern API security testing
- [OWASP/ServerlessGoat](https://github.com/OWASP/ServerlessGoat): **Serverless security lab** for cloud function testing
- [OpenZeppelin/ethernaut](https://github.com/OpenZeppelin/ethernaut): **Web3 security game** based on Ethereum smart contracts
- [ctfs/write-ups-2017](https://github.com/ctfs/write-ups-2017): **CTF writeups archive** from 2017 competitions
- [OWASP/NodeGoat](https://github.com/OWASP/NodeGoat): **Node.js security training** application
- [OWASP/railsgoat](https://github.com/OWASP/railsgoat): **Rails vulnerable app** for framework security training
- [OWASP/Go-SCP](https://github.com/OWASP/Go-SCP): **Go secure coding practices** guide
- [snoopysecurity/Vulnerable-Code-Snippets](https://github.com/snoopysecurity/Vulnerable-Code-Snippets): **Vulnerable code snippets** for review practice
- [Hack-with-Github/Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking): **Hacking resources index** with curated collections
- [The-Art-of-Hacking/h4cker](https://github.com/The-Art-of-Hacking/h4cker): **Hacking learning materials** and resource repository
- [trimstray/the-book-of-secret-knowledge](https://github.com/trimstray/the-book-of-secret-knowledge): **Security/sysadmin knowledge base** with extensive references
- [sundowndev/hacker-roadmap](https://github.com/sundowndev/hacker-roadmap): **Ethical hacking roadmap** for skill development paths
- [microsoft/Security-101](https://github.com/microsoft/Security-101): **Security fundamentals content** for beginners
- [nahamsec/Resources-for-Beginner-Bug-Bounty-Hunters](https://github.com/nahamsec/Resources-for-Beginner-Bug-Bounty-Hunters): **Bug-bounty starter resources** for new hunters

## General

#### Tools

- John Hammond - Katana: **huge repo of very useful CTF tools**
- [CyberChef](https://gchq.github.io/CyberChef/) chains decoding operations in the browser. For offline use, unzip the [official release](https://github.com/gchq/CyberChef/releases/latest) and open the HTML file.
  - Try `NDMgNTQgNDY=` as input. **From Base64** gives `43 54 46`. Add **From Hex** to the same recipe to read `CTF`.
- Hex Editor: online **hex editor** for files
- Online Converter: **ASCII/Hex/Dec/Bin/b64 converter** tool online
- XOR Calculator
- Resource Saver: Chrome extension to **download all the res of a website**
- Github Secrets: search for **dangling or force-pushed commits** in a Github repo
- Zip Password Cracker: a really useful and free **online zip password finder**
- Regex Check: check **regular expressions** online
- [openwall/john](https://github.com/openwall/john): **Password cracking** framework and hash recovery tool
- [hashcat/hashcat](https://github.com/hashcat/hashcat): **Password recovery engine** with GPU acceleration
- [Ciphey/Ciphey](https://github.com/Ciphey/Ciphey): **Automated crypto decoding** and ciphertext identification tool
- [Darkmoon](https://github.com/ASCIT31/Dark-Moon) : Open source (GPL-3.0) autonomous AI penetration testing platform covering web, API, Active Directory and Kubernetes.
- [nmap/nmap](https://github.com/nmap/nmap): **Network discovery and scanning** utility
- [wireshark/wireshark](https://github.com/wireshark/wireshark): **Packet analysis** and network protocol inspection tool
- [secdev/scapy](https://github.com/secdev/scapy): **Packet crafting library** for network manipulation
- [bettercap/bettercap](https://github.com/bettercap/bettercap): **Network attack and monitoring** framework
- [mitmproxy/mitmproxy](https://github.com/mitmproxy/mitmproxy): **Interactive proxy toolkit** for HTTP/HTTPS interception
- [RustScan/RustScan](https://github.com/RustScan/RustScan): **Fast port scanner** with automatic nmap integration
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
- [cobbr/Covenant](https://github.com/cobbr/Covenant): **C2 and post-exploitation** framework for red teaming

#### Resources

- ASCII Table
- [ory/kratos](https://github.com/ory/kratos): **Identity management** system for user authentication
- [bitwarden/server](https://github.com/bitwarden/server): **Password manager backend** for secure credential storage
- [KeePassXreboot/keepassxc](https://github.com/KeePassXreboot/keepassxc): **Password manager** with cross-platform support

## Cryptography [My Favorite]

#### Tools

- dCode: **crypto heaven**
- QuipQuip: online **substitution cipher solver** with frequency analysis, also allows to insert frequency hints
- Big Numbers Calculator 1: an online **calculator for huge integers**
- Big Numbers Calculator 2: an online **calculator for huge integers**, worse UI but maybe better performance
- RSA Calculator: online **RSA parameters calculator with encryption/decryption**, works also with big numbers
- Inverse mod N Calculator: compute the **modular inverse of a number**, even with big numbers
- RsaCtfTool: Python tool to perform **RSA attacks**
- FactorDB: find **well-known integer factorization**
- CrackStation: online **hash cracker** (md5, sha, ...)
- Vigenere Solver: very good online **Vigenere Cipher solver** with bruteforce
- Substitution Solver: very good online **Substitution Cipher solver** with bruteforce
- Sage Math: online Sage environment to **perform Crypto calculations**
- Crunch: Linux tool to **create custom dictionaries** for attacks (hash, pd, ..)
- Online Hash Crack: big website to **perform hash/pwd cracking and identification** on various files
- Hash Identifier: Linux tool to **perform hash identification**
- Morse Code Translator
- Dual Tone Decoder: find **DTMF tones** within audio clips
- gmpy2: Python library for **multiple-precision arithmetic**
- [openwall/john](https://github.com/openwall/john): **Password cracking** framework with hundreds of hash types
- [hashcat/hashcat](https://github.com/hashcat/hashcat): **Password recovery engine** supporting distributed cracking
- [Ciphey/Ciphey](https://github.com/Ciphey/Ciphey): **Automated crypto decoding** tool for classical and modern ciphers
- [nccgroup/featherduster](https://github.com/nccgroup/featherduster): **Cryptanalysis tool** for automated cipher identification and attacks
- [mimoo/RSA-and-LLL-attacks](https://github.com/mimoo/RSA-and-LLL-attacks): **RSA attack examples** using Coppersmith and lattice reduction
- [corkami/collisions](https://github.com/corkami/collisions): **Hash collision examples** for MD5, SHA1, and other algorithms
- [ScumCoder/Hash-Buster](https://github.com/ScumCoder/Hash-Buster): **Hash lookup tool** with automatic online database querying
- [ius/rsatool](https://github.com/ius/rsatool): **RSA key utility** for parameter calculation and manipulation
- [pyca/cryptography](https://github.com/pyca/cryptography): **Python crypto library** for practical encryption operations
- [zmap/zcrypto](https://github.com/zmap/zcrypto): **TLS/crypto research library** for custom certificate analysis
- [openssl/openssl](https://github.com/openssl/openssl): **TLS/crypto library** for encryption and certificate handling
- [jedisct1/libsodium](https://github.com/jedisct1/libsodium): **Modern crypto library** with easy-to-use API
- [go-acme/lego](https://github.com/go-acme/lego): **ACME certificate client** for automated TLS certificate issuance
- [FiloSottile/age](https://github.com/FiloSottile/age): **File encryption tool** with modern cryptography
- [FiloSottile/mkcert](https://github.com/FiloSottile/mkcert): **Local CA certificate** generator for development testing
- [smallstep/certificates](https://github.com/smallstep/certificates): **Private CA platform** for internal certificate management
- [mozilla/sops](https://github.com/mozilla/sops): **Secrets encryption** editor for YAML/JSON files
- [openquantumsafe/liboqs](https://github.com/openquantumsafe/liboqs): **Post-quantum crypto** library with NIST algorithms
- [ory/hydra](https://github.com/ory/hydra): **OAuth2/OIDC server** for authentication flows

#### Resources

- Weird Ciphers: a list of some **strange cryptography algorithms**
- Symbolic Ciphers: another list of **strange cryptography algorithms**

## Steganography

#### Tools

- Aperi'Solve: **one of the best online tools**, with static analysis and also running zsteg, steghide, exiftool, binwalk, foremost, ..
- StegOnline: big stego tool, upload image and **modify/extract data**
- Stegsolve: JAR file to view **hidden text in images**
- Steg 1: online **encoder/decoder of files in images**
- Steg 2: online **encoder/decoder of files in images**, maybe more powerful
- Images Color picker: get **colors from websites/images in Hex/RGB**
- Stegseek: lightning fast **steghide cracker** that can be used to extract hidden data from files.

#### Resources

- steghide: manual website of the **Steghide** tool
- zsteg: Ruby tool for steganography purposes

## Web

#### Tools

- CSP Evaluator: Google **CSP evaluator** with bypass possibilities
- Subdomain Finder: website to **find subdomains of URLs**, even hidden ones
- Google Certificates: search certificates of a website by domain
- Traversal Archives: samples of archive files in various formats that attempt to exploit (hypothetical) directory traversal bugs
- [sqlmapproject/sqlmap](https://github.com/sqlmapproject/sqlmap): **SQL injection testing** automation tool
- [zaproxy/zaproxy](https://github.com/zaproxy/zaproxy): **DAST proxy/scanner** for web application security
- [drwetter/testssl.sh](https://github.com/drwetter/testssl.sh): **TLS/SSL testing** script for server configuration analysis
- [sullo/nikto](https://github.com/sullo/nikto): **Web server scanner** for vulnerabilities and misconfigurations
- [projectdiscovery/nuclei](https://github.com/projectdiscovery/nuclei): **Template-based scanner** for fast vulnerability detection
- [projectdiscovery/nuclei-templates](https://github.com/projectdiscovery/nuclei-templates): **Nuclei detection templates** community collection
- [commixproject/commix](https://github.com/commixproject/commix): **Command-injection testing** automation tool
- [wpscanteam/wpscan](https://github.com/wpscanteam/wpscan): **WordPress scanner** for plugin and theme vulnerabilities
- [epi052/feroxbuster](https://github.com/epi052/feroxbuster): **Content discovery** tool for web path enumeration
- [hakluke/hakrawler](https://github.com/hakluke/hakrawler): **Web crawler** for endpoint discovery and link extraction
- [tomnomnom/meg](https://github.com/tomnomnom/meg): **Mass HTTP fetcher** for concurrent request testing
- [ticarpi/jwt_tool](https://github.com/ticarpi/jwt_tool): **JWT testing toolkit** for token manipulation and attacks
- [assetnote/kiterunner](https://github.com/assetnote/kiterunner): **API content discovery** tool for route enumeration
- [EnableSecurity/wafw00f](https://github.com/EnableSecurity/wafw00f): **WAF fingerprinting** tool for firewall identification
- [defparam/smuggler](https://github.com/defparam/smuggler): **HTTP smuggling testing** tool for request tunneling detection
- [PortSwigger/http-request-smuggler](https://github.com/PortSwigger/http-request-smuggler): **HTTP request smuggling** scanner by PortSwigger
- [m4ll0k/WAScan](https://github.com/m4ll0k/WAScan): **Web application scanner** for comprehensive auditing
- [andresriancho/w3af](https://github.com/andresriancho/w3af): **Web app attack/audit** framework for vulnerability discovery
- [RUB-NDS/CORStest](https://github.com/RUB-NDS/CORStest): **CORS misconfiguration testing** tool for policy bypass checks
- [urbanadventurer/WhatWeb](https://github.com/urbanadventurer/WhatWeb): **Web fingerprinting** tool for technology identification

#### Resources

- CSP Cheatsheet: list of **CSPs and relative bypass** possibilities
- JSONP Endpoints: list of **well-known JSONP Endpoints**
- Web Payloads: list of **Web Payloads** of various techniques

## Pwn

### Tools

- Syscall Reference: **x86 / x64 syscalls manual** with registers value
- Asm/Disasm: online **x86 / x64 assembler and disassembler**
- LibC Check: find all the **possible libc versions** with symbol name and entry address
- BinaryNinja: online **binary file decompiler**
- DogBolt: online **binary file decompiler** with different options like Ghidra and BinaryNinja
- [shellphish/how2heap](https://github.com/shellphish/how2heap): **Heap exploitation techniques** educational repository
- [Gallopsled/pwntools](https://github.com/Gallopsled/pwntools): **CTF/exploit dev framework** for rapid binary exploitation
- [RPISEC/MBE](https://github.com/RPISEC/MBE): **Binary exploitation course** with hands-on labs
- [AFLplusplus/AFLplusplus](https://github.com/AFLplusplus/AFLplusplus): **Fuzzing framework** with coverage-guided mutation
- [google/AFL](https://github.com/google/AFL): **American Fuzzy Lop** original fuzzing engine
- [QilingFramework/qiling](https://github.com/QilingFramework/qiling): **Binary emulation framework** with cross-platform support
- [trailofbits/manticore](https://github.com/trailofbits/manticore): **Symbolic execution** tool for smart contract and binary analysis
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

### Resources

## Forensics

### Tools

- Forensically: **online forensic analysis tool** to extract cool data from images, ..
- Autopsy: **file recovery tool** with data carving, ..
- Foremost: **file recovery tool** based on their magic bytes, headers, ..
- [volatilityfoundation/volatility](https://github.com/volatilityfoundation/volatility): **Memory forensics framework** for RAM dump analysis
- [volatilityfoundation/volatility3](https://github.com/volatilityfoundation/volatility3): **Modern memory forensics** with Python 3 rewrite
- [sleuthkit/sleuthkit](https://github.com/sleuthkit/sleuthkit): **Disk forensic toolkit** for filesystem analysis
- [Velocidex/velociraptor](https://github.com/Velocidex/velociraptor): **Endpoint visibility/DFIR** platform for incident response
- [google/grr](https://github.com/google/grr): **Remote live forensics** framework for enterprise hunting
- [log2timeline/plaso](https://github.com/log2timeline/plaso): **Timeline generation** engine for super timelining
- [google/timesketch](https://github.com/google/timesketch): **Collaborative timeline analysis** for forensic investigations
- [google/turbinia](https://github.com/google/turbinia): **Forensic automation** framework for scalable processing
- [ForensicArtifacts/artifacts](https://github.com/ForensicArtifacts/artifacts): **Forensic artifact definitions** for cross-tool compatibility
- [DFIR-ORC/dfir-orc](https://github.com/DFIR-ORC/dfir-orc): **Live response collector** for Windows evidence gathering
- [Cyb3rWard0g/HELK](https://github.com/Cyb3rWard0g/HELK): **Hunt ELK stack** for threat hunting and log analysis
- [JPCERTCC/LogonTracer](https://github.com/JPCERTCC/LogonTracer): **Logon event visualization** for attack path analysis
- [WithSecureLabs/chainsaw](https://github.com/WithSecureLabs/chainsaw): **Windows event hunting** with Sigma rule support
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

## OSINT

- Mail from LinkedIn: Chrome extension to **find email addresses from Linkedin page**
- Wayback Machine: **webpage archive at a certain time**
- Sherlock: hunt down **social media accounts by username**
- Email lookup: tool to **retrieve information linked to an email address**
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

## Reversing

### Tools

- Online Decompiler: online tool to decompile **Java classes, APKs,...**
- MobSF: tool to **decompile and reverse APK** files
- JADX: tools for producing Java source code from **Android Dex and APK** files
- NB: strings is useful also on APK files
- [radareorg/radare2](https://github.com/radareorg/radare2): **Reverse engineering framework** with disassembler and debugger
- [NationalSecurityAgency/ghidra](https://github.com/NationalSecurityAgency/ghidra): **Software reverse engineering** suite by NSA
- [x64dbg/x64dbg](https://github.com/x64dbg/x64dbg): **Windows debugger** for x64 and x32 applications
- [horsicq/Detect-It-Easy](https://github.com/horsicq/Detect-It-Easy): **File type/packer detection** for malware identification
- [mandiant/capa](https://github.com/mandiant/capa): **Malware capability detection** with rule-based analysis
- [mandiant/capa-rules](https://github.com/mandiant/capa-rules): **Capa rule set** for behavior identification
- [mandiant/flare-vm](https://github.com/mandiant/flare-vm): **Malware analysis VM** with pre-installed reversing tools
- [mandiant/flare-floss](https://github.com/mandiant/flare-floss): **String deobfuscation** for encoded malware strings
- [mandiant/speakeasy](https://github.com/mandiant/speakeasy): **Windows malware emulator** for API behavior analysis
- [avast/retdec](https://github.com/avast/retdec): **Retargetable decompiler** for multiple architectures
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

### Resources

## Advanced Cryptography [My Favorite]

### Lattice-Based Cryptography
- [Lattice Challenge](https://www.latticechallenge.org/): online platform to **test and benchmark lattice reduction algorithms** against hard SVP/CVP instances
- [fpylll](https://github.com/fplll/fpylll): Python library for **lattice reduction algorithms** (LLL, BKZ) with exact arithmetic
- [G6K](https://github.com/fplll/g6k): General Sieve Kernel for **lattice sieving** — state-of-the-art SVP solver

### Elliptic Curve Cryptography
- SageMath Elliptic Curves: built-in **Elliptic Curve operations, point counting, and discrete log** computations
- [crypto-attacks](https://github.com/jvdsn/crypto-attacks): Python implementations of **Smart's attack, ECDSA nonce reuse, MOV attack, Frey-Rück attack, and singular curve attacks**
- [ECDSA Nonce Reuse Attack](https://github.com/pcaversaccio/ecdsa-nonce-reuse-attack): Python tool to **recover private keys from reused nonces** in ECDSA signatures
- [ECDSA Nonce Reuse Playground](https://github.com/NotSoSecure/ecdsa-nonce-reuse-attack-playground): educational **CTF-style playground** for practicing ECDSA nonce reuse exploitation

### RSA Advanced Attacks
- [ROCA Detector](https://github.com/crocs-muni/roca): detects and exploits **weak RSA keys generated by Infineon TPMs** (CVE-2017-15361)
- [Coppersmith's Method](https://github.com/mimoo/RSA-and-LLL-attacks): Sage implementation for **finding small roots of polynomials modulo N**
- [RSA-Attacks](https://github.com/Skryptonyte/RSA-Attacks): Sage implementations of **Håstad's broadcast attack, Franklin-Reiter related message attack, Wiener's attack, and Boneh-Durfee attack**
- [crypto-attacks](https://github.com/jvdsn/crypto-attacks): comprehensive Python/Sage implementations of **Bleichenbacher's attack, CRT fault attack, partial key exposure, Manger's attack, and stereotyped message attack**
- [Partial Key Exposure Attack](https://github.com/MengceZheng/PKEA_CPRSA): Python/Sage implementation of **lattice-based partial key exposure on Common Prime RSA**

### Post-Quantum Cryptography
- [CRYSTALS-Kyber](https://github.com/pq-crystals/kyber): NIST-selected **post-quantum key encapsulation mechanism** (lattice-based)
- [CRYSTALS-Dilithium](https://github.com/pq-crystals/dilithium): NIST-selected **post-quantum digital signature scheme**
- [SPHINCS+](https://github.com/sphincs/sphincsplus): stateless **hash-based signature scheme** for post-quantum security
- [Classic McEliece](https://github.com/classic-mceliece): code-based **post-quantum public key encryption**

### Zero-Knowledge Proofs
- [libsnark](https://github.com/scipr-lab/libsnark): C++ library for **zk-SNARKs** (succinct non-interactive zero-knowledge proofs)
- [circom](https://github.com/iden3/circom): compiler for **zk-SNARK circuits** with practical constraint generation
- [ZoKrates](https://github.com/Zokrates/ZoKrates): toolbox for **zk-SNARKs on Ethereum** with high-level language abstractions

### Cryptanalysis Frameworks
- [SageMath](https://www.sagemath.org/): comprehensive **symbolic math environment** for advanced cryptanalysis
- [CryptoMiniSat](https://github.com/msoos/cryptominisat): advanced **SAT solver** with XOR clause support for algebraic cryptanalysis
- [M4RI](https://github.com/malb/m4ri): library for **fast arithmetic with dense matrices over GF(2)** — useful for linear cryptanalysis

### Advanced Resources
- [Cryptopals](https://cryptopals.com/): modern **hands-on cryptography challenges** covering timing attacks, CBC padding oracles, and more
- [IACR ePrint Archive](https://eprint.iacr.org/): preprint server for **latest cryptography research papers**
- [A Graduate Course in Applied Cryptography](https://toc.cryptobook.us/): free textbook by **Boneh and Shoup** covering advanced topics
- [Handbook of Applied Cryptography](https://cacr.uwaterloo.ca/hac/): classic reference by **Menezes, van Oorschot, and Vanstone** — all chapters free to download

## Mobile

#### Tools

- [MobSF/Mobile-Security-Framework-MobSF](https://github.com/MobSF/Mobile-Security-Framework-MobSF): **Mobile security testing** framework for Android and iOS
- [MobSF/mobsfscan](https://github.com/MobSF/mobsfscan): **Mobile SAST** for static analysis of mobile apps
- [sensepost/objection](https://github.com/sensepost/objection): **Runtime mobile exploration** with Frida-based instrumentation
- [iBotPeaches/Apktool](https://github.com/iBotPeaches/Apktool): **Android APK reverse engineering** for disassembly and rebuilding
- [skylot/jadx](https://github.com/skylot/jadx): **Android decompiler** for Java and Kotlin source recovery
- [androguard/androguard](https://github.com/androguard/androguard): **Android analysis framework** for malware and app inspection
- [JesusFreke/smali](https://github.com/JesusFreke/smali): **Dex assembler/disassembler** for Android bytecode manipulation
- [LSPosed/LSPosed](https://github.com/LSPosed/LSPosed): **Android hooking framework** for runtime method interception
- [mvt-project/mvt](https://github.com/mvt-project/mvt): **Mobile verification toolkit** for spyware and compromise detection
- [nowsecure/r2frida](https://github.com/nowsecure/r2frida): **Frida/radare2 integration** for dynamic mobile analysis
- [AloneMonkey/frida-ios-dump](https://github.com/AloneMonkey/frida-ios-dump): **iOS app dump helper** for decrypted binary extraction
- [ChiChou/bagbak](https://github.com/ChiChou/bagbak): **iOS app backup/dump** tool for application analysis
- [ptoomey3/Keychain-Dumper](https://github.com/ptoomey3/Keychain-Dumper): **iOS keychain dumper** for credential extraction
- [nabla-c0d3/ssl-kill-switch2](https://github.com/nabla-c0d3/ssl-kill-switch2): **iOS SSL pinning bypass** for traffic interception
- [WithSecureLabs/drozer](https://github.com/WithSecureLabs/drozer): **Android security assessment** framework for attack surface mapping
- [linkedin/qark](https://github.com/linkedin/qark): **Android app scanner** for vulnerability identification
- [frida/frida](https://github.com/frida/frida): **Dynamic instrumentation** toolkit for multi-platform runtime manipulation
- [OWASP/igoat](https://github.com/OWASP/igoat): **iOS vulnerable app** for mobile security training
- [OWASP/AndroidGoat](https://github.com/OWASP/AndroidGoat): **Android vulnerable app** for mobile security training

#### Resources

- [OWASP/owasp-mastg](https://github.com/OWASP/owasp-mastg): **Mobile app testing guide** with comprehensive test cases
- [OWASP/owasp-masvs](https://github.com/OWASP/owasp-masvs): **Mobile security standard** for verification requirements
- [ashishb/android-security-awesome](https://github.com/ashishb/android-security-awesome): **Android security resources** curated list
- [maaaaz/awesome-android-security](https://github.com/maaaaz/awesome-android-security): **Android security list** with tools and guides
- [dweinstein/awesome-frida](https://github.com/dweinstein/awesome-frida): **Frida resources** for dynamic instrumentation
