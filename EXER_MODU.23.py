def ex23():
    nums = []
    for i in range(4):
        nums.append(int(input(f"Digite o {i+1}º número: ")))
    nums.sort()
    print(nums)

def main():
    ex23()

main()