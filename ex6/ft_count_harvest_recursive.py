def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))

    def count(i):
        if i > days:
            return
        print("Day", i)
        count(i + 1)

    count(1)
    print("Harvest time!")
