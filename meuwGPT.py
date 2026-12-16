# get data parameters/tokens
# read prompt
# tokenize prompt
# perform WFW algorithm

parameters = ["Lorem", "ipsum", "dolor", "sit", "amet"]
tokens = []

print("meuw Generative Pre-Trained Transformer v1.0")
prompt = input(">:")
tokenBuffer = ""
oneWorded = False

for p in prompt:
    if p != " ":
        oneWorded = True

if oneWorded == True:
    prompt += " "

for x in prompt:
    if x != " ":
        tokenBuffer += x
    else:
        tokens.append(tokenBuffer)

for f in tokens:
    print(f)

for i in range(len(tokens)):
    tokenCurrent = tokens[i]
    for j in range(len(parameters)):
        currentParameter = parameters[j]
        if (tokenCurrent == currentParameter):
            if j+1 != len(parameters):
                print(parameters[j+1])
