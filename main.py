import random

def randInt(mine =0, max = 100):
	#the bonus :
	if mine > max:
		return "Error: mine should be less than max"
	if max < 0:
		return "Error: max should be greater than 0"
	#end of bonus
	range = max - mine
	num = random.random() * range + mine
	return round(num)
print(randInt())
print(randInt(max=50))
print(randInt(mine=50))
print(randInt(mine=50, max=500))