#!/usr/bin/env python3
"""
LogForge Advanced Edition - Random Log Generator for CTF / Linux Practice
"""

import argparse
import random
import datetime
import ipaddress
import json
import uuid
import sys
import re
import base64
import codecs

# ---------------- Colors ----------------
class Colors:
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    END = "\033[0m"

# ---------------- Random Data ----------------
users = ["admin","root","guest","test","dev","backup","service","operator"]
services = ["sshd","nginx","apache2","mysql","sudo","systemd"]
methods = ["GET","POST","PUT","DELETE"]
paths = ["/admin","/login","/api","/config","/backup","/private","/dashboard"]
status_codes = [200,301,302,403,404,500,502,503]
domains = ["example.com","test.local","secure.net","dev.org","company.io"]
attacks = [
"Failed password","Invalid user","SQL injection attempt",
"Directory traversal","Brute force attempt","Privilege escalation"
]
flags = [
"FLAG{grep_master}",
"FLAG{sed_wizard}",
"FLAG{linux_hacker}",
"FLAG{log_ninja}"
]
ports = [22,80,443,3306,8080,21,25,3389]

# ---------------- Encoding ----------------
def encode_solution(solution):

    rot = codecs.encode(solution, "rot_13")
    encoded = base64.b64encode(rot.encode()).decode()

    return encoded

def decode_solution(encoded):

    decoded = base64.b64decode(encoded).decode()
    solution = codecs.decode(decoded, "rot_13")

    return solution

# ---------------- Utility Functions ----------------
def random_ip():
    return str(ipaddress.IPv4Address(random.randint(0,2**32-1)))

def random_date():
    start = datetime.datetime(2023,1,1)
    end = datetime.datetime.now()
    return start + datetime.timedelta(
        seconds=random.randint(0,int((end-start).total_seconds()))
    )

# ---------------- Log Generators ----------------
def syslog_format(message=None):
    date = random_date().strftime("%b %d %H:%M:%S")
    host = f"server{random.randint(1,5)}"
    service = random.choice(services)
    msg = message if message else random.choice(attacks)
    ip = random_ip()
    return f"{date} {host} {service}: {msg} from {ip}"

def apache_format(message=None):

    ip = random_ip()
    date = random_date().strftime("%d/%b/%Y:%H:%M:%S +0000")
    method = random.choice(methods)
    path = random.choice(paths)
    code = random.choice(status_codes)
    msg = message if message else "-"

    ua = f"Mozilla/5.0 (compatible; Bot/{random.randint(1,100)})"

    return f'{ip} - - [{date}] "{method} {path} HTTP/1.1" {code} {random.randint(200,5000)} "{ua}" {msg}'

def nginx_format(message=None):
    return apache_format(message)

def json_format(message=None):

    log = {
        "timestamp": str(random_date()),
        "ip": random_ip(),
        "user": random.choice(users),
        "event": message if message else random.choice(attacks),
        "status": random.choice(status_codes)
    }

    return json.dumps(log)

def custom_format(message=None):

    return f"{random.choice(users)}::{random_ip()}::{message if message else random.choice(attacks)}::{random.choice(paths)}"

# ---------------- Difficulty ----------------
def generate_easy(message=None):
    return random.choice([syslog_format, apache_format])(message)

def generate_intermediate(message=None):
    return random.choice([
        syslog_format,
        apache_format,
        nginx_format,
        json_format,
        custom_format
    ])(message)

def generate_hard(message=None):

    log = random.choice([
        syslog_format,
        apache_format,
        nginx_format,
        json_format,
        custom_format
    ])(message)

    if random.random() > 0.7:
        log = log.replace(" ", random.choice(["  ","\t"," | "]))

    if random.random() > 0.8:
        log = log.upper()

    return log

# ---------------- Target ----------------
def select_target(target_type):

    if target_type=="FLAG":
        return random.choice(flags)

    elif target_type=="IP":
        return random_ip()

    elif target_type=="DOMINIO":
        return random.choice(domains)

    elif target_type=="USER":
        return random.choice(users)

    elif target_type=="PATH":
        return random.choice(paths)

    elif target_type=="EVENT":
        return random.choice(attacks)

    elif target_type=="PORT":
        return str(random.choice(ports))

    elif target_type=="URL":
        return f"https://{random.choice(domains)}{random.choice(paths)}"

    else:
        return "TARGET_UNKNOWN"

# ---------------- Fragmentation ----------------
def fragment_target(target):

    if len(target) < 6:
        return [target]

    fragments = []

    positions = sorted(
        random.sample(
            range(1,len(target)-1),
            random.randint(2,4)
        )
    )

    last = 0

    for pos in positions:
        fragments.append(target[last:pos])
        last = pos

    fragments.append(target[last:])

    return fragments

def insert_fragments(logs, fragments):

    patterns = [
        "fragment={}",
        "token:{}",
        "piece->{}",
        "data_fragment={}"
    ]

    for frag in fragments:

        for _ in range(random.randint(1,3)):

            line = random.choice(patterns).format(frag)

            pos = random.randint(0,len(logs)-1)

            logs.insert(pos,line)

    return logs

# ---------------- Hidden Solution ----------------
def embed_solution(logs, solution):

    file_id = str(uuid.uuid4())

    encoded_solution = encode_solution(solution)

    hidden_line = f"#LFID:{file_id}:{encoded_solution}"

    pos = random.randint(0,len(logs)-1)

    logs.insert(pos, hidden_line)

    return file_id, logs

# ---------------- Log Generation ----------------
def generate_logs(count, difficulty, target_type, scenario=None):

    generator_map = {
        "easy": generate_easy,
        "intermediate": generate_intermediate,
        "hard": generate_hard
    }

    generator = generator_map[difficulty]

    target = select_target(target_type)

    logs = []

    for _ in range(count):

        if random.random() < 0.03:
            logs.append(generator())

        logs.append(generator())

    fragments = fragment_target(target)

    logs = insert_fragments(logs, fragments)

    file_id, logs = embed_solution(logs, target)

    return logs, target, file_id

# ---------------- Validation ----------------
def validate_file(file_path, answer):

    with open(file_path,"r") as f:
        content = f.read()

    match = re.search(r"#LFID:.*?:(.*)", content)

    if not match:

        print(f"{Colors.RED}[!] No solution found in file{Colors.END}")
        return False

    encoded_solution = match.group(1).strip()

    solution = decode_solution(encoded_solution)

    if answer.strip() == solution:

        print(f"{Colors.GREEN}[+] Correct!{Colors.END}")
        return True

    else:

        print(f"{Colors.RED}[-] Incorrect!{Colors.END}")
        return False

# ---------------- Banner ----------------
def banner():

    print(f"""{Colors.CYAN}
██╗      ██████╗  ██████╗ ███████╗ ██████╗ ██████╗  ██████╗ ███████╗
██║     ██╔═══██╗██╔════╝ ██╔════╝██╔═══██╗██╔══██╗██╔═══██╗██╔════╝
██║     ██║   ██║██║  ███╗█████╗  ██║   ██║██████╔╝██║   ██║███████╗
██║     ██║   ██║██║   ██║██╔══╝  ██║   ██║██╔══██╗██║   ██║╚════██║
███████╗╚██████╔╝╚██████╔╝██║     ╚██████╔╝██║  ██║╚██████╔╝███████║
╚══════╝ ╚═════╝  ╚═════╝ ╚═╝      ╚═════╝ ╚═╝  ╚═╝ ╚═════╝ ╚══════╝
LogForge Advanced - CTF Log Generator
{Colors.END}""")

# ---------------- CLI ----------------
def main():

    parser = argparse.ArgumentParser(description="LogForge Advanced CLI")

    subparsers = parser.add_subparsers(dest="command")

    gen = subparsers.add_parser("generate")

    gen.add_argument("-o","--output",default="logs.txt")
    gen.add_argument("-n","--lines",type=int,default=500)

    gen.add_argument(
        "-d","--difficulty",
        choices=["easy","intermediate","hard"],
        default="easy"
    )

    gen.add_argument(
        "--target",
        choices=["FLAG","IP","DOMINIO","USER","PATH","EVENT","PORT","URL"],
        required=True
    )

    gen.add_argument(
        "--scenario",
        choices=["web_attack","brute_force","insider_threat","misconfig"]
    )

    gen.add_argument("--seed",type=int)

    val = subparsers.add_parser("validate")

    val.add_argument("--file",required=True)
    val.add_argument("--answer",required=True)

    train = subparsers.add_parser("training")

    train.add_argument("-o","--output",default="training.log")
    train.add_argument("-n","--lines",type=int,default=300)
    train.add_argument("--seed",type=int)

    args = parser.parse_args()

    banner()

    if args.command=="generate":

        if args.seed:
            random.seed(args.seed)

        logs, target, file_id = generate_logs(
            args.lines,
            args.difficulty,
            args.target,
            args.scenario
        )

        with open(args.output,"w") as f:
            for log in logs:
                f.write(log+"\n")

        print(f"{Colors.GREEN}[+] Logs generated!{Colors.END}")
        print(f"{Colors.BLUE}[*] Target fragmented and hidden{Colors.END}")

    elif args.command=="validate":

        validate_file(args.file,args.answer)

    elif args.command=="training":

        if args.seed:
            random.seed(args.seed)

        logs, target, file_id = generate_logs(
            args.lines,
            "intermediate",
            "FLAG"
        )

        with open(args.output,"w") as f:
            for log in logs:
                f.write(log+"\n")

        print(f"{Colors.GREEN}[+] Training logs generated!{Colors.END}")
        print(f"{Colors.YELLOW}[!] Try to reconstruct the FLAG from fragments{Colors.END}")

    else:
        parser.print_help()

if __name__ == "__main__":
    main()
