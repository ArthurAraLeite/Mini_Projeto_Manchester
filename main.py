import Node
import Line

def show_menu():
    print("\n" + "="*30)
    print(" Screening patient system ")
    print("="*30)
    print("1 - Add patient to queue")
    print("2 - Attend next patient")
    print("3 - Display queues")
    print("0 - Exit")
    print("-" * 30)

def main():
    manager = Line.PriorityQueueManager()
    while True:
        show_menu()
        
        choose = input("Choose a option: ") 
        
        if choose == '1':
            name = input("Insert name patient: ")
            manager.queue_patient(name)
        elif choose == '2':
            manager.dequeue_next_patient()
        elif choose == '3':
            manager.display_queues()
        elif choose == '0':
            print("Exiting program. See you later!")
            break
        else:
            print("Invalid option. Please, try again.")
            
if __name__ == "__main__":
    main()