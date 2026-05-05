import json

class User:
    def __init__(self, username):
        self.username = username
        self.level = 1
        self.xp = 0
        self.stats = {'strength': 1, 'agility': 1, 'intelligence': 1}

    def add_xp(self, amount):
        self.xp += amount
        self.check_level_up()

    def check_level_up(self):
        xp_needed = self.level * 100  # Sample XP requirement for leveling up
        while self.xp >= xp_needed:
            self.xp -= xp_needed
            self.level += 1
            print(f"{self.username} leveled up to level {self.level}!")
            xp_needed = self.level * 100

    def to_dict(self):
        return {'username': self.username, 'level': self.level, 'xp': self.xp, 'stats': self.stats}

    @classmethod
    def from_dict(cls, data):
        user = cls(data['username'])
        user.level = data['level']
        user.xp = data['xp']
        user.stats = data['stats']
        return user


# Example of how to use the User class:
# user = User('Player1')
# user.add_xp(150)
# print(user.to_dict())
