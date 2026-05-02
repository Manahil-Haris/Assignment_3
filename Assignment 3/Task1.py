import hashlib   # Import Python's built-in hashing library for SHA256
import time      # Import time module to generate timestamps for blocks

# Define a Block class to represent each block in the blockchain
class Block:
    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index                # Position of the block in the chain
        self.timestamp = timestamp        # Time when the block was created
        self.data = data                  # Data stored in the block (e.g., transactions)
        self.previous_hash = previous_hash # Hash of the previous block (linking blocks)
        self.hash = self.calculate_hash() # Current block's hash, calculated from its contents

    def calculate_hash(self):
        # Concatenate block attributes into a string
        value = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}"
        # Generate SHA256 hash of the string to ensure immutability
        return hashlib.sha256(value.encode("utf-8")).hexdigest()

# Define a Blockchain class to manage the chain of blocks
class Blockchain:
    def __init__(self):
        # Initialize chain with the genesis block (first block)
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        # Create the first block with index 0 and no previous hash
        return Block(0, time.time(), "Genesis Block", "0")

    def get_latest_block(self):
        # Return the most recent block in the chain
        return self.chain[-1]

    def add_block(self, data):
        # Create a new block linked to the latest block
        latest_block = self.get_latest_block()
        new_block = Block(len(self.chain), time.time(), data, latest_block.hash)
        self.chain.append(new_block)  # Append new block to the chain

    def is_chain_valid(self):
        # Verify integrity of the blockchain
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i-1]

            # Check if current block's hash is still valid
            if current.hash != current.calculate_hash():
                print(f"Block {i} has been tampered!")
                return False
            # Check if current block correctly links to previous block
            if current.previous_hash != previous.hash:
                print(f"Block {i} is not linked correctly!")
                return False
        return True

# Demo run
if __name__ == "__main__":
    blockchain = Blockchain()             # Create a new blockchain
    blockchain.add_block("Block 1 Data")  # Add block with sample data
    blockchain.add_block("Block 2 Data")
    blockchain.add_block("Block 3 Data")
    blockchain.add_block("Block 4 Data")

    # Display the blockchain
    print("\nBlockchain:")
    for block in blockchain.chain:
        print(f"Index: {block.index}, Data: {block.data}, Hash: {block.hash}, PrevHash: {block.previous_hash}")

    # Demonstrate tampering
    print("\nTampering with Block 2...")
    blockchain.chain[2].data = "Hacked Data"   # Modify block data
    print("Is blockchain valid?", blockchain.is_chain_valid()) # Check validity
