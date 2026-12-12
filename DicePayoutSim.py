import os
import sys



def rolldice1000():
    import random
    payouts = [] # for future use.
    Payoutamount = 0
    countingvariable = 1000 # adjust to how much youd like to roll the dice
    

    # statistic implementation variables.
    DiceCounter6 = 0
    DiceCounter5 = 0
    DiceCounter4 = 0
    DiceCounter3 = 0
    DiceCounter2 = 0
    DiceCounter1 = 0

    rolls = [random.randint(1, 6) for _ in range(countingvariable)]
    for roll in rolls:
        if roll == 6:
            Payoutamount += 12
            DiceCounter6 += 1
            payouts.append(12)
        elif roll == 4:
            Payoutamount += 3
            DiceCounter4 += 1
            payouts.append(3)
        elif roll == 5:
            Payoutamount += 3
            DiceCounter5 += 1
            payouts.append(3)
        elif roll == 1:
            Payoutamount += 0  # does nothing same as the ones below but just for reminder purposes
            DiceCounter1 += 1
            payouts.append(0)
        elif roll == 2:
            Payoutamount += 0  # 
            DiceCounter2 += 1
            payouts.append(0)
        elif roll == 3:
            Payoutamount += 0  # 
            DiceCounter3 += 1
            payouts.append(0)
  
          
            
    # statistic implementation print statements     
    
    print("The total payout amount is: ", Payoutamount)
    print("you rolled a 6 this many times: ", DiceCounter6) 
    print("you rolled a 5 this many times: ", DiceCounter5)
    print("you rolled a 4 this many times: ", DiceCounter4)
    print("you rolled a 3 this many times: ", DiceCounter3)
    print("you rolled a 2 this many times: ", DiceCounter2)
    print("you rolled a 1 this many times: ", DiceCounter1)

    print("The average payout amount is: ", sum(payouts) / len(payouts))
    print("Number of zero-payout rolls: ", payouts.count(0)) # monte carlo quant concept. this is the same number as payout amount but with a .
    return Payoutamount
rolldice1000()
