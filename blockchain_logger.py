from web3 import Web3
import json, os

ganache_url = "http://127.0.0.1:7545"
web3 = Web3(Web3.HTTPProvider(ganache_url))

base = os.path.dirname(os.path.abspath(__file__))

abi_path = os.path.join(base, "data", "contract_abi.json")
with open(abi_path) as f:
    abi = json.load(f)

address_path = os.path.join(base, "data", "contract_address.txt")
with open(address_path) as f:
    contract_address = f.read().strip()

contract = web3.eth.contract(address=contract_address, abi=abi)
account = web3.eth.accounts[0]

def send_to_blockchain(ip, attack_type, timestamp, hash_value):
    try:
        if not web3.is_connected():
            print("[BLOCKCHAIN ERROR] Ganache not running!")
            return
        tx = contract.functions.recordAttack(
            ip, attack_type, timestamp, hash_value
        ).transact({"from": account})
        receipt = web3.eth.wait_for_transaction_receipt(tx)
        print(f"[BLOCKCHAIN] Stored! TxHash: {receipt.transactionHash.hex()[:20]}...")
    except Exception as e:
        print(f"[BLOCKCHAIN ERROR] {e}")