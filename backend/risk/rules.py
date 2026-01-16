def assess_risk(intent, contract_verified=False):
    if intent == "EXECUTION_HIJACK":
        return {
            "level": "CRITICAL",
            "reason": "Delegatecall allows execution of external code"
        }

    if intent in ["TOKEN_SPENDING_PERMISSION", "NFT_FULL_ACCESS"]:
        if not contract_verified:
            return {
                "level": "HIGH",
                "reason": "Approval to unverified contract"
            }
        return {
            "level": "MEDIUM",
            "reason": "Approval granted"
        }

    return {
        "level": "LOW",
        "reason": "No immediate risk detected"
    }
