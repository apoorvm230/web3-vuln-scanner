
COMMON_FUNCTIONS = {
    "0x095ea7b3": "approve",
    "0xa22cb465": "setApprovalForAll",
    "0x23b872dd": "transferFrom",
    "0x3659cfe6": "upgradeTo",
    "0x5c60da1b": "implementation"
}

def decode_tx(calldata):
    if not calldata or len(calldata) < 10:
        return {
            "selector": None,
            "function": "ETH_TRANSFER"
        }

    selector = calldata[:10]
    function = COMMON_FUNCTIONS.get(selector, "unknown")

    return {
        "selector": selector,
        "function": function
    }

