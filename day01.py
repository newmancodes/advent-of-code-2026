def main():
    with open("./data/day01-part1.txt") as f:
        input = [int(line.strip()) for line in f]
    tracker = {}
    for number in input:
        if number in tracker:
            tracker[number] += 1
        else:
            tracker[number] = 1

    sorted_tracker = sorted(tracker.items(), key=lambda x: x[1], reverse=True)
    product_of_top_three = 1
    for number, count in sorted_tracker[0:3]:
        product_of_top_three *= number
    print(product_of_top_three)

    product_of_bottom_three = 1
    for number, count in sorted_tracker[-3:]:
        product_of_bottom_three *= number
    print(product_of_bottom_three)

if __name__ == "__main__":
    main()