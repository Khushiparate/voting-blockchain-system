import hashlib
import time

# --- STEP 1: ENTITIES ---
class Voter:
    def __init__(self, voter_id, name):
        self.voter_id = voter_id
        self.name = name
        self.has_voted = False

class Candidate:
    def __init__(self, candidate_id, name):
        self.candidate_id = candidate_id
        self.name = name

# --- STEP 2: BLOCK STRUCTURE ---
class Block:
    def __init__(self, index, previous_hash, data):
        self.index = index
        self.timestamp = time.time()
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        # Uses SHA-256 to create a unique fingerprint for the block
        block_string = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}"
        return hashlib.sha256(block_string.encode()).hexdigest()

# --- STEP 3: BLOCKCHAIN LOGIC ---
class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, "0", "Election Genesis Block")

    def get_latest_block(self):
        return self.chain[-1]

    def add_vote(self, vote_info):
        new_block = Block(len(self.chain), self.get_latest_block().hash, vote_info)
        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i-1]
            if current.hash != current.calculate_hash():
                return False
            if current.previous_hash != previous.hash:
                return False
        return True

# --- STEP 4: MENU-DRIVEN APP ---
def main():
    election_chain = Blockchain()
    voters = {}      # Dictionary to store Voter objects
    candidates = {}  # Dictionary to store Candidate objects

    while True:
        print("\n" + "="*30)
        print(" VOTING MANAGEMENT SYSTEM")
        print("="*30)
        print("1. Add Candidate (Admin)")
        print("2. Add Voter (Admin)")
        print("3. Cast Vote")
        print("4. Print Blockchain")
        print("5. Validate Chain")
        print("6. Exit")
        
        choice = input("\nEnter choice (1-6): ")

        if choice == '1':
            c_id = input("Enter unique Candidate ID: ")
            if c_id in candidates:
                print("!! Error: Candidate ID already exists.")
            else:
                name = input("Enter Candidate Name: ")
                candidates[c_id] = Candidate(c_id, name)
                print(f"Candidate {name} added successfully.")

        elif choice == '2':
            v_id = input("Enter unique Voter ID: ")
            if v_id in voters:
                print("!! Error: Voter ID already exists.")
            else:
                name = input("Enter Voter Name: ")
                voters[v_id] = Voter(v_id, name)
                print(f"Voter {name} registered.")

        elif choice == '3':
            v_id = input("Your Voter ID: ")
            if v_id not in voters:
                print("!! Error: Voter not registered.")
                continue
            
            if voters[v_id].has_voted:
                print("!! Error: This ID has already cast a vote.")
                continue

            print("\nAvailable Candidates:")
            for cid, obj in candidates.items():
                print(f"ID: {cid} | Name: {obj.name}")
            
            c_choice = input("Enter Candidate ID to vote for: ")
            if c_choice in candidates:
                vote_data = {
                    "voter_name": voters[v_id].name,
                    "candidate_voted": candidates[c_choice].name
                }
                election_chain.add_vote(vote_data)
                voters[v_id].has_voted = True
                print("Success: Vote recorded on the blockchain!")
            else:
                print("!! Error: Invalid Candidate ID.")

        elif choice == '4':
            print("\n--- BLOCKCHAIN LEDGER ---")
            for block in election_chain.chain:
                print(f"Block #{block.index}")
                print(f"Data: {block.data}")
                print(f"Prev Hash: {block.previous_hash[-10:]}...")
                print(f"Hash: {block.hash[-10:]}...")
                print("-" * 20)

        elif choice == '5':
            valid = election_chain.is_chain_valid()
            print(f"\nBlockchain Integrity: {'SECURE' if valid else 'CORRUPTED'}")

        elif choice == '6':
            print("Exiting... Happy Voting!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()