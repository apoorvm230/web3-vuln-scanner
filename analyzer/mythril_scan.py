import subprocess

def run_mythril(contract_path):
    print("[+] Running Mythril...")
    result = subprocess.run(
        ["myth", "analyze", contract_path],
        capture_output=True,
        text=True
    )
    return result.stdout

if __name__ == "__main__":
    print(run_mythril("../contracts/Bank.sol"))
