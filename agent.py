goal="find the todays weather"
print("goal:",goal)
print("planning...!")
steps=[
    "search the weather api",
    "prioritize the location",
    "read the results ",
    "summerize"
]
for i in steps:
    print("executing:",i)
    print()
print("goal finished")

# WAP to understand agent workflow

goal_completed= False

while not goal_completed:
    print("Thinking...!")
    action=input("enter the next action:")

    if action="search":
        print("searching")
        print("obeservation:Articles found")
    elif action="read":
        print("searching")
        print("read:the articles")
    elif action="reasoning":
        print("reasoning")
        print("why/what we need...!")
    else action="finish":
        goal_completed=True
print("task completed")


# WAP to understand FUNCTION CALLING
def weather(city):
    return{
        "city":city,
        "temperature":39,
        "condition":"sunny"
    }
#calling the function
result=weather("Bangalore")
print("weather summery at:",result)

#WAP to implement calculator usin func declaration and calling
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return  a*b
def div(a,b):
    return a/b
def mod(a,b):
    return a%b
op=input("give any operator:")
if "add" in op.lower():
    nums=[int(x) for x in op.spilt() if x.isdigit()]
    result=add(nums[0],nums[1])
    print("additon:",result)

elif "sub" in op.lower():
    nums=[int(x) for x in op.spilt() if x.isdigit()]
    result=sub(nums[0],nums[1])
    print("additon:",result)
elif "mul" in op.lower():
    nums=[int(x) for x in op.spilt() if x.isdigit()]
    result=mul(nums[0],nums[1])
    print("additon:",result)  
elif "div" in op.lower():
    nums=[int(x) for x in op.spilt() if x.isdigit()]
    result=div(nums[0],nums[1])
    print("additon:",result)
elif "mod" in op.lower():
    nums=[int(x) for x in op.spilt() if x.isdigit()]
    result=mod(nums[0],nums[1])
    print("additon:",result)
else:
    print("INVALID operator")





