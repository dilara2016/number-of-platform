def findplatform(arr,dep,n):
    """Accepts two arrays wtih arrival and departure time and the size of the array. Returns minimum number of platforms required"""

    plat_needed = 1
    result = 1

    for i in range(n):
        plat_needed = 1
        for j in range(n):
            if i != j:
                if(arr[i] >= arr[j] and dep[i]):
                    plat_needed += 1

        result = max(result,plat_needed)
    return result

def main():
    source =[200,450,700]
    destination = [800,250,300]
    n = len(arr)
    print("{}".format(findplatform(arr,dep,n)))

if __name__ == "__main__":
    main()