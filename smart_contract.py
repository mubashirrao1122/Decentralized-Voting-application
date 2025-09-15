class VotingSmartContract:
    """Smart contract enforcing voting rules.

    eligible_users: dict mapping hashed_user_id -> age
    voted: set of hashed_user_id who have voted
    delegates: allowed delegate identifiers
    """

    delegates = [f"D{i}" for i in range(1, 6)]

    def __init__(self, eligible_users):
        # eligible_users should be a mapping of hashed_user_id -> age
        self.eligible_users = dict(eligible_users)
        self.voted = set()

    def is_delegate_valid(self, delegate):
        return delegate in self.delegates

    def can_vote(self, voter_hash, delegate):
        """Return True if the voter (by hashed id) can vote for the delegate.

        Conditions:
        - voter is registered in eligible_users
        - voter age >= 18
        - voter has not already voted
        - delegate is valid
        """
        age = self.eligible_users.get(voter_hash)
        if age is None:
            return False
        if age < 18:
            return False
        if voter_hash in self.voted:
            return False
        if not self.is_delegate_valid(delegate):
            return False
        return True

    def mark_voted(self, voter_hash):
        self.voted.add(voter_hash)

    def get_eligible_nonvoted(self):
        """Return list of voter_hashes that are eligible (age>=18) and haven't voted yet."""
        return [h for h, age in self.eligible_users.items() if age >= 18 and h not in self.voted]

    def get_voted(self):
        return set(self.voted)