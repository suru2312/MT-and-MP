from sequential import run_sequential
from multithreading import run_multithreading
from timer import measure_execution_time


def main():
    while True:
        print("==================================================")
        print("              TASK MANAGER SIMULATOR              ")
        print("==================================================")
        print("1. Sequential Execution")
        print("2. Multithreading")
        print("3. Multiprocessing (Coming Soon)")
        print("4. Exit")

        choice = input("\nEnter your choice: ")
        if choice == "1":
            execution_time = measure_execution_time(run_sequential)
            print("\nExecution Time:", round(execution_time, 5), "seconds")
            input("\nPress Enter to return to the Main Menu...")
        elif choice == "2":
            execution_time = measure_execution_time(run_multithreading)
            print("\nExecution Time:", round(execution_time, 5), "seconds")
            input("\nPress Enter to return to the Main Menu...")
        elif choice == "3":
            print("\nMultiprocessing is not implemented yet.")
            input("\nPress Enter to return to the Main Menu...")
        elif choice == "4":
            print("\nThank you for using Task Manager Simulator.")
            break
        else:
            print("\nInvalid Choice!")
            input("\nPress Enter to return to the Main Menu...")

if __name__ == "__main__":
    main()