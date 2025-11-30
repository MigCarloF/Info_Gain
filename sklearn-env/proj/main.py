import numpy as np

def entropy(items: list[int]) -> float: 
    # Count each unique value
    values, counts = np.unique(items, return_counts=True)

    total = counts.sum()
    ent = 0

    for count in counts:
        p = count / total
        if p > 0:               # avoid log2(0)
            ent += p * np.log2(p)

    return -ent

def weighted_entropy(feature, items, output_entropy, output_counts, output_counts_values, output_items):
    feature_values = items[feature]
    feature_unique_values, feature_unique_counts = np.unique(feature_values, return_counts=True)
    total = len(feature_values)

    weighted_entropy = 0

    # loop through set of unique items
    for val, feature_count in zip(feature_unique_values, feature_unique_counts):

        counts = []

        # loop through set of unique output
        for out in output_counts_values:
            # iterate through main DATA
            out_count = 0
            for i in range(total):
                if output_items[i] == out:
                    out_count+=1
            counts.append(out_count)

        # divide one feature count over each output

def info_gain(items : dict) -> dict:

    # output values
    output_entropy = entropy(items["hasSpring"])
    output_counts_values, output_counts = np.unique(items["hasSpring"], return_counts=True)
    output_items = items["hasSpring"]

    output_dic = {
        "output_entropy" : output_entropy,
        "output_counts" : output_counts,
        "output_counts_values" : output_counts_values,
        "output_items" : output_items
    }

    feature_entropy = []

    # loop through all DATA
    for feature in items:
        if feature != "hasSpring":
            weighted_entropy = weighted_entropy(feature, items, **output_dic)

    return feature_entropy

def main():

    DATA = {
        "hasSpring" : [1, 1, 0, 0, 1, 1, 0, 0, 0, 0],
        "Soil" : [0, 0, 0, 0, 1, 1, 1, 1, 1, 0],
        "Rainfall" : [1, 1, 0, 0, 1, 1, 0, 0, 1, 1],
        "Geology" : [0, 0, 1, 1, 0, 0, 1, 1, 1, 1]
    }
    
    print(DATA)
    print(DATA["hasSpring"])
    for feat in DATA:
        print(feat)

    # print(info_gain(DATA))

if __name__ == "__main__":
    main()