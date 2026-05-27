// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract AttackRegistry {

    struct Attack {
        string ip;
        string attackType;
        uint timestamp;
        string hash;
    }

    Attack[] public attacks;

    function recordAttack(
        string memory ip,
        string memory attackType,
        uint timestamp,
        string memory hash
    ) public {

        attacks.push(
            Attack(ip, attackType, timestamp, hash)
        );
    }
}