with open("inputs.txt") as f:
    set_of_inputs = {}

    for line in f:
        if line.strip() in set_of_inputs:
            set_of_inputs[line.strip()] += 1
        else:
            set_of_inputs[line.strip()] = 1
    
    top3 = sorted(set_of_inputs.items(), key=lambda x: x[1], reverse=True)[:3]

    product = 1
    for item in top3:
        product *= int(item[0])

    print(product)
