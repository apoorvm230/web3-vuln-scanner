
import json
from scanner import scan

result =  scan("../contracts/BankSecure.sol")

with open("../reports/final_report.json", "w") as f:
    json.dump(result, f, indent=4)

print("[+] Final security report generated")
