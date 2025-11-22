import random
def pick_ball_experiment():
    balls=['red','blue','green','red']
    result=random.choice(balls)

    pro=balls.count('red')/len(balls)
    print(f"probability of picking a red ball is : {pro}")
    if result=='red':
        return 'red ball was picked'
    else:
        return 'better luck next time'
    
res=pick_ball_experiment()
print(res)