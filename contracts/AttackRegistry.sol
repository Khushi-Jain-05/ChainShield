// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract AttackRegistry {

    struct Attack {
        string ip;
        string attackType;
        string timestamp;
        string hash;
    }

    Attack[] public attacks;

    function recordAttack(
        string memory ip,
        string memory attackType,
        string memory timestamp,
        string memory hash
    ) public {
        attacks.push(Attack(ip, attackType, timestamp, hash));
    }

    function getAttackCount() public view returns (uint256) {
        return attacks.length;
    }

    function getAttack(uint256 index) public view returns (
        string memory,
        string memory,
        string memory,
        string memory
    ) {
        Attack memory a = attacks[index];
        return (a.ip, a.attackType, a.timestamp, a.hash);
    }
}