from web3 import Web3
from solcx import compile_standard, install_solc
import json

install_solc("0.8.0")

with open("../contracts/AttackRegistry.sol", "r") as file:
    contract_source = file.read()

compiled_sol = compile_standard(
    {
        "language": "Solidity",
        "sources": {"AttackRegistry.sol": {"content": contract_source}},
        "settings": {
            "outputSelection": {
                "*": {"*": ["abi", "metadata", "evm.bytecode", "evm.sourceMap"]}
            }
        },
    },
    solc_version="0.8.0",
)

bytecode = compiled_sol["contracts"]["AttackRegistry.sol"]["AttackRegistry"]["evm"]["bytecode"]["object"]
abi = compiled_sol["contracts"]["AttackRegistry.sol"]["AttackRegistry"]["abi"]

with open("../data/contract_abi.json", "w") as f:
    json.dump(abi, f)

ganache_url = "http://127.0.0.1:7545"
web3 = Web3(Web3.HTTPProvider(ganache_url))

account = web3.eth.accounts[0]

AttackRegistry = web3.eth.contract(abi=abi, bytecode=bytecode)

tx_hash = AttackRegistry.constructor().transact({"from": account})
tx_receipt = web3.eth.wait_for_transaction_receipt(tx_hash)

print("Contract deployed!")
print("Contract address:", tx_receipt.contractAddress)