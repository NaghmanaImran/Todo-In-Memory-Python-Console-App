from task_manager import TaskManager
from cli_interface import CLIInterface


def main():
    """
    Main function to run the todo application.
    Initializes components and runs the main menu loop.
    """
    # Initialize TaskManager and CLIInterface instances
    task_manager = TaskManager()
    cli_interface = CLIInterface(task_manager)

    print("Welcome to the Todo Application!")

    while True:
        # Display the menu
        cli_interface.display_menu()

        # Get user choice
        choice = cli_interface.get_user_input("Select an option (1-6): ")

        # Route to appropriate handler based on user choice
        if choice == "1":
            cli_interface.handle_add_task()
        elif choice == "2":
            cli_interface.handle_view_tasks()
        elif choice == "3":
            cli_interface.handle_update_task()
        elif choice == "4":
            cli_interface.handle_delete_task()
        elif choice == "5":
            cli_interface.handle_mark_task()
        elif choice == "6":
            print("Thank you for using the Todo Application. Goodbye!")
            break
        else:
            print("Invalid option. Please select a number between 1 and 6.")


if __name__ == "__main__":
    main()