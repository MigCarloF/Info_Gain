def info_gain(items : dict) -> dict:
    
    # output values
    output_entropy = entropy(items["hasSpring"])
    output_values, output_counts = np.unique(items["hasSpring"], return_counts=True)

    feature_entropy = []

    for feature in items:
        if feature != "hasSpring":

            feature_values = items[feature]
            feature_unique_values, feature_unique_counts = np.unique(feature_values, return_counts=True)
            total = len(feature_values)

            weighted_entropy = 0
            for val, count in zip(feature_unique_values, feature_unique_counts):

                subset = []
                for i in range(total):
                    if feature_values[i] == val:
                        subset.append(items["hasSpring"][i])

                weight = count / total
                subset_entropy = entropy(subset)

                weighted_entropy += weight * subset_entropy

            info_gain_val = output_entropy - weighted_entropy
            feature_entropy.append(info_gain_val)

    return feature_entropy