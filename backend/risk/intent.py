def classify_intent(decoded):
    fn = decoded["function"]

    if fn == "approve":
        return "TOKEN_SPENDING_PERMISSION"

    if fn == "setApprovalForAll":
        return "NFT_FULL_ACCESS"

    if fn == "delegatecall":
        return "EXECUTION_HIJACK"

    if fn == "transferFrom":
        return "THIRD_PARTY_FUND_MOVEMENT"

    return "UNKNOWN_INTENT"
