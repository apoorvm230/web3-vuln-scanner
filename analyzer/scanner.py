from .slither_scan import run_slither
from .mythril_scan import run_mythril

def scan(contract_path):
    return {
        "slither": run_slither(contract_path),
        "mythril": run_mythril(contract_path)
    }

if __name__ == "__main__":
    report = scan("../contracts/Bank.sol")
    print(report)
