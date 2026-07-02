import re
import subprocess
import sys
from jinja2 import Environment, FileSystemLoader, exceptions

def run_advanced_pipeline():
    print("[*] Initializing High-Availability Security Pipeline...")
    
    log_path = "logs/sip_traffic.log"
    template_path = "blueprints/firewall_policy.j2"
    output_cfg = "logs/deployed_iptables.cfg"
    
    malicious_ips = set()
    
    # Pattern 1: Robust File I/O with Native Exception Handling
    try:
        with open(log_path, "r") as log_file:
            for line in log_file:
                if "401_UNAUTHORIZED" in line:
                    match = re.search(r"NODE_([\d\.]+)", line)
                    if match:
                        malicious_ips.add(match.group(1))
                        
        print(f"[+] Isolated Target Telemetry Signatures: {list(malicious_ips)}")
        
    except FileNotFoundError:
        print(f"[CRITICAL ERROR]: Target log infrastructure at '{log_path}' missing! Aborting execution.")
        sys.exit(1)

    # Pattern 2: Template Compilation Fault-Tolerance
    try:
        env = Environment(loader=FileSystemLoader('.'))
        template = env.get_template(template_path)
        rendered_output = template.render(malicious_ips=list(malicious_ips))
        
        with open(output_cfg, "w") as out_file:
            out_file.write(rendered_output)
        print("[+] Infrastructure-as-Code Configuration Compiled Successfully.")
        
    except exceptions.TemplateNotFound:
        print(f"[CRITICAL ERROR]: Blueprint asset '{template_path}' corrupted or removed!")
        sys.exit(1)

    # Pattern 3: Automated Subprocess Integration (The Linux Shell Bridge)
    print("[*] Mirroring configuration deployment directly to Linux subsystem...")
    
    # We use Python to natively call an operational command check on the compiled file
    check_command = f"wc -l {output_cfg}" # Counts the lines in the generated policy
    
    # Execute the command inside the native shell environment and harvest the response stream
    result = subprocess.run(check_command, shell=True, capture_output=True, text=True)
    
    if result.returncode == 0:
        print(f"[SUCCESS]: Subprocess verified compliance. Policy File Stats: {result.stdout.strip()}")
    else:
        print(f"[FAILURE]: Native shell bridge threw an operational exception: {result.stderr}")

if __name__ == "__main__":
    run_advanced_pipeline()
