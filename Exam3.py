def main():
    file = open("input.txt", "r")


    print("Name\tDD\tScore")


    for line in file:

        parts = line.strip().split('\t')


        name = parts[0]
        dd = float(parts[1])


        scores = []
        for i in range(2, 9):
            scores.append(float(parts[i]))


        highest = max(scores)
        lowest = min(scores)
        scores.remove(highest)
        scores.remove(lowest)


        total = 0
        for score in scores:
            total += score
        average = total / len(scores)


        final_score = average * dd


        print(name + "\t" + str(format(dd, '.1f')) + "\t" + str(format(final_score, '.1f')))


    file.close()

main()
