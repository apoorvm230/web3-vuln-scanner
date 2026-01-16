import subprocess

def run_slither(contract_path):
    print("[+] Running Slither...")
    result = subprocess.run(
        ["slither", contract_path],
        capture_output=True,
        text=True
    )
    return result.stdout

if __name__ == "__main__":
    print(run_slither("../contracts/Bank.sol"))
