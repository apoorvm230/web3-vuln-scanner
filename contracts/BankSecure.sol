// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract BankSecure {
    mapping(address => uint256) public balances;

    function deposit() public payable {
        balances[msg.sender] += msg.value;
    }

    function withdraw(uint256 _amount) public {
        require(balances[msg.sender] >= _amount, "Insufficient balance");

        // ✅ EFFECTS FIRST
        balances[msg.sender] -= _amount;

        // ✅ INTERACTION LAST
        (bool success,) = msg.sender.call{value: _amount}("");
        require(success, "Transfer failed");
    }
}
