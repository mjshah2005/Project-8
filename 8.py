import numpy as np

def main():
    print("Welcome to the Numpy Analyzer!")
    arr = None

    while True:
        print("Main Menu:")
        print("1. Create/Modify Array")
        print("2. Math Operations")
        print("3. Combine/Split")
        print("4. Search/Sort/Filter")
        print("5. Statistics")
        print("6. Exit")
        choice = input("Enter your choice")

        if choice == '1':
            r = int(input("Enter the rows:"))
            c = int(input("Enter the columns:"))
            elems = list(map(int,input(f"Enter {r*c} elements:").split()))
            #arr.shape is a property that stores the dimensions of your first array (e.g., (3, 2)).
            arr = np.array(elems).reshape(r,c)

            print("\n 1.Indexing \n2. Slicing \n.3 Go Back")
            sub = input("Choose an operation:")
            if sub == '2':
                r_range = input("Enter row range (start:end):").split(':')
                c_range = input("Enter column range (start:end):").split(':')
                sliced =  arr[int(r_range[0]):int(r_range[1]), int(c_range[0]):int(c_range[1])]
                print("Sliced Array:\n",sliced)

        elif choice in ['2', '3', '4', '5']:
            if arr is not None:
                if choice == '2':
                    print("1.Add")
                    print("2.Substract")
                    print("3.Multiply")
                    print("4.divide")
                    op = input("Choice:")
                    e2 = list(map(int, input(f"Enter {arr.size} elements: ").split()))
                    arr2 = np.array(e2).reshape(arr.shape)
                    if op == '1':
                        print("Result:\n", arr + arr2)
                    elif op == '2':
                        print("Result:\n", arr - arr2)
                    elif op == '3':
                        print("Result:\n", arr * arr2)
                    elif op == '4':
                        print("Result:\n", arr / arr2)

        elif choice == '3':
            print("1. Combine\n2. Split")
            if input("Choice: ") == '1':
                e2 = list(map(int, input(f"Enter {arr.size} elements: ").split()))
                arr2 = np.array(e2).reshape(arr.shape)
                print("Combined:\n", np.vstack((arr, arr2)))

        
            
        elif choice == '4':
            print("1. Search")
            print("2. Search")
            print("3. Filter")
            if input("Choice: ") == '2':
                print("Sorted (row-wise):\n", np.sort(arr, axis=1))

        elif choice == '5':
            print("1. Sum\n2. Mean\n3. Median\n4. Std Dev\n5. Variance")
            st = input("Choice: ")
            if st == '1': print("Sum:", np.sum(arr))
            elif st == '2': print("Mean:", np.mean(arr))
            elif st == '3': print("Median:", np.median(arr))
            elif st == '4': print("Std Dev:", np.std(arr))
            elif st == '5': print("Variance:", np.var(arr))

        elif choice == '6':
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()

                         
