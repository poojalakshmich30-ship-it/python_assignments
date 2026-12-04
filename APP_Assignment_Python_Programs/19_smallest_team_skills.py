# Use a bit mask for each skill and dynamic programming to find the smallest team.
required = ["Python", "SQL", "MachineLearning", "DataStructures"]
people = [
    ["Python", "SQL"],
    ["SQL", "MachineLearning"],
    ["MachineLearning", "DataStructures"],
    ["DataStructures"]
]
skill_number = {skill: i for i, skill in enumerate(required)}
full_mask = (1 << len(required)) - 1
dp = {0: []}
for person_index, skills in enumerate(people):
    person_mask = 0
    for skill in skills:
        if skill in skill_number:
            person_mask |= 1 << skill_number[skill]
    for old_mask, team in list(dp.items()):
        new_mask = old_mask | person_mask
        if new_mask not in dp or len(team) + 1 < len(dp[new_mask]):
            dp[new_mask] = team + [person_index]
print("Smallest team indices:", dp[full_mask])
