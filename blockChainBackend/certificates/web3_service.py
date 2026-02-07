from web3 import Web3
import json

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8585"))

with open("contract_abi.json") as f:
    abi = json.load(f)


CONTRACT_ADDRESS = Web3.to_checksum_address("0x5FbDB2315678afecb367f032d93F642f64180aa3")

contract = w3.eth.contract()