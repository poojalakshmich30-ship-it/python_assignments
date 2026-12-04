# Do not rob two neighbouring houses. Keep the best total at each step.
money = [2, 7, 9, 3, 1]
two_steps_back = 0
one_step_back = 0
for amount in money:
    current = max(one_step_back, two_steps_back + amount)
    two_steps_back = one_step_back
    one_step_back = current
print("Maximum amount:", one_step_back)
