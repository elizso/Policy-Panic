from state import GameState
from policy import Policy
from event import Event
from data import policies
from data import events
from chaos import OppositionLeader
import random

class Game:
    def __init__(self):
        self.state = GameState()
        self.policies = random.choices(policies.policies, k = 5)
        self.eventP = 0.5
        self.game_over_reason = ""
        self.event = None
        self.eventHappened = False
        self.isOver = False
        self.opposition = random.choice(policies.opposition_leaders)
        self.oppositionP = 0.75
        self.oppositionAttack = False
        self.oppositionAttackStr = ""
        self.electionNight = False
        self.electionHeadline = ""

    def take_turn(self, policyInd):
        self.eventHappened = False
        self.oppositionAttack = False
        self.electionNight = False

        policy = self.policies[policyInd]
        policy.apply(self.state)
        self.policies.pop(policyInd)
        self.policies.append(random.choice(policies.policies))

        self.state.year += 1
        if self.state.year % 4 == 0:
            self.election()

        if self.isOver:
            return

        if random.random() > self.eventP:
            self.eventHappened = True
            self.event = random.choice(events.events)
            self.event.apply(self.state)
        if random.random() > self.oppositionP:
            self.oppositionAttack = True
            self.oppositionAttackStr = self.opposition.attack(self.state)



    def is_over(self):
        if self.isOver:
            return self.isOver
        if self.state.budget <= 0:
            self.game_over_reason = "Good job for bankrupting the country! You get a medal for that."
            return True
        if self.state.approval <= 0:
            self.game_over_reason = "No one likes you in this country. Even your mom hates you. "
            return True
        if self.state.gdp <= 0:
            self.game_over_reason = "The economics went down and everyone was unhappy with you. Maybe come back after you've taken ECON101."
            return True
        if self.state.inequality > 100:
            self.game_over_reason = "The inequality is insane. How did you get there? No wonder your house got set on fire. "
            return False
        if self.state.happiness <= 0:
            self.game_over_reason = "You got the rich unhappy too? That's some crazy work. I see how you got overthrown and put in jail."
            return True
        return False

    def show_state(self):
        print ("----------REPORT-----------")
        print ("Year:", self.state.year)
        if (self.eventHappened):
            print ("Event:", self.event.headline)
            print ("Event effect")
            for effect in self.event.effects.keys():
                print("\t"+effect+": " + str(self.event.effects[effect]))
        print ("Budget:", self.state.budget)
        print ("Approval:", self.state.approval)
        print ("GDP:", self.state.gdp)
        print ("Inequality:", self.state.inequality)
        print ("Happiness:", self.state.happiness)

    def show_policies(self):
        print("-----Available Policies-----")
        for policy in self.policies:
            print ("Policy:", policy.name)

            for effect in policy.effects.keys():
                print(effect+": " + str(policy.effects[effect]))
            print("--------------------")

    def election(self):
        self.electionNight = True

        government_vote = self.state.approval + random.randint(-8, 8)
        opposition_vote = self.opposition.support + random.randint(-8, 8)

        print("\n🗳️ Election night!")
        print(f"Government: {government_vote}%")
        print(f"Opposition: {opposition_vote}%")

        if opposition_vote > government_vote:
            self.electionHeadline = (
                f"Election Night: {self.opposition.name} wins "
                f"({opposition_vote}% vs {government_vote}%)"
            )

            self.game_over_reason = (
                f"The voters examined your record and decided "
                f"to try literally anyone else."
            )

            self.isOver = True
            return True
        else:
            self.electionHeadline = (
                f"Election Night: You survive "
                f"({government_vote}% vs {opposition_vote}%)"
            )
            self.isOver = False
            return False

    def getBudget(self):
        return self.state.budget

    def getYear(self):
        return self.state.year

    def getApproval(self):
        return self.state.approval

    def getGDP(self):
        return self.state.gdp

    def getIneq(self):
        return self.state.inequality

    def getHappy(self):
        return self.state.happiness

    def getPolicies(self):
        return self.policies
