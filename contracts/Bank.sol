// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Bank {
    mapping(address => uint256) public balances;

    function deposit() public payable {
        balances[msg.sender] += msg.value;
    }

    function withdraw(uint256 _amount) public {
        require(balances[msg.sender] >= _amount);

        // Reentrancy vulnerability
        (bool success,) = msg.sender.call{value: _amount}("");
        require(success);

        balances[msg.sender] -= _amount;
    }
}
