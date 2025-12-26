import random

class Chef:
    def __init__(self, name, skill, speed, creativity):
        self.name = name
        self.skill = skill
        self.speed = speed
        self.creativity = creativity
        self.score = 0
        self.active = True

    def compete(self, opponent):
        points = self.skill + self.creativity - opponent.speed
        if points < 1:
            points = 1

        print(f"Chef {self.name} competes with {opponent.name}")
        self.score += points
        opponent.take_points(points)

    def take_points(self, points):
        self.score -= points

        if self.score < 0:
            self.score = 0
            self.active = False
            print(f"{self.name} takes {points} points. Score: {self.score}")
            print(f"{self.name} has been eliminated!")
        else:
            print(f"{self.name} takes {points} points. Score: {self.score}")

    def is_active(self):
        return self.active

    def show_stats(self):
        print(f"Name: {self.name}")
        print(f"Skill: {self.skill}")
        print(f"Speed: {self.speed}")
        print(f"Creativity: {self.creativity}")
        print(f"Score: {self.score}")
        print(f"Active: {self.active}")
        print("-" * 20)

class CookingContest:
    def __init__(self):
        self.chefs = []

    def add_chef(self, chef):
        self.chefs.append(chef)

    def get_active_chefs(self):
        return [chef for chef in self.chefs if chef.is_active()]

    def start_contest(self):
        print(" Contest started!")
        round_number = 1

        while len(self.get_active_chefs()) > 1:
            print(f"Round {round_number}")

            active_chefs = self.get_active_chefs()
            chef1, chef2= random.sample(active_chefs, 2)
            chef1.compete(chef2)

            if chef2.is_active():
                chef2.compete(chef1)
            round_number += 1
        
            

           
            

    def show_winner(self):
        active_chefs = self.get_active_chefs()
        if active_chefs:
            print(f" Winner: {active_chefs[0].name}")
        else:
            print("No winner!")


chef1 = Chef("Kaussar", 12, 5, 8)
chef2 = Chef("Korkem", 8, 7, 6)
chef3 = Chef("Aisha", 15, 4, 9)

contest = CookingContest()
contest.add_chef(chef1)
contest.add_chef(chef2)
contest.add_chef(chef3)

contest.start_contest()
contest.show_winner()