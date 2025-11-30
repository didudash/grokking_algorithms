from typing import Dict


def check_voter(voter_name: str, voted: Dict) -> None:
    if voted.get(voter_name):
        print(f"Dear {voter_name}, you can't vote again!")
    else:
        print(f"Dear {voter_name}, you can vote!")
        voted[voter_name] = True


voted = {"Ana": True, "Cynthia": True, "John": False}
check_voter("John", voted)
check_voter("Ana", voted)
print(voted)
