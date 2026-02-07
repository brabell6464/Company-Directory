class EmployeeNode:
    '''
    A class to represent a node in the binary tree.
    Attributes:
        name (str): The name of the employee.
        left (EmployeeNode): The left child node, representing the left subordinate.
        right (EmployeeNode): The right child node, representing the right subordinate.
    '''
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None


class TeamTree:
    '''
    A class to represent a binary tree for managing a team structure.
    Attributes:
        root (EmployeeNode): The root node of the tree, representing the team lead.
    Methods:
        insert(manager_name, employee_name, side, current_node=None): Inserts a new employee under the specified manager.
        print_tree(node=None, level=0): Prints the tree structure starting from the given node.
    '''
    def __init__(self):
        self.root = None

    def insert(self, manager_name, employee_name, side, current_node=None):
        # Step 1: start from root on first call
        if current_node is None:
            current_node = self.root
            if current_node is None:
                print("Error: Tree is empty. No manager exists.")
                return

        # Step 2: found manager -> attempt insert and STOP
        if current_node.name == manager_name:
            if side == "left":
                if current_node.left is None:
                    current_node.left = EmployeeNode(employee_name)
                    return
                else:
                    print(f"Error: {manager_name}'s left side is already occupied.")
                    return

            elif side == "right":
                if current_node.right is None:
                    current_node.right = EmployeeNode(employee_name)
                    return
                else:
                    print(f"Error: {manager_name}'s right side is already occupied.")
                    return

            else:
                print("Error: side must be 'left' or 'right'.")
                return

        # Step 3: not manager -> search both sides
        if current_node.left:
            self.insert(manager_name, employee_name, side, current_node.left)

        if current_node.right:
            self.insert(manager_name, employee_name, side, current_node.right)

    def print_tree(self, node=None, level=0):
        # Step 1: on first call, set node to root
        if node is None:
            if level == 0:
                node = self.root
                if node is None:
                    print("Tree is empty.")
                    return
            else:
                return  # reached child of a leaf

        # Step 2: print current node with indentation
        print("  " * level + f"- {node.name}")

        # Step 3: recurse deeper
        self.print_tree(node.left, level + 1)
        self.print_tree(node.right, level + 1)


# CLI functionality (renamed to avoid name conflict)
def run_company_directory():
    tree = TeamTree()

    while True:
        print("\n📋 Team Management Menu")
        print("1. Add Team Lead (root)")
        print("2. Add Employee")
        print("3. Print Team Structure")
        print("4. Exit")
        choice = input("Choose an option (1–4): ").strip()

        if choice == "1":
            if tree.root:
                print("⚠️ Team lead already exists.")
            else:
                name = input("Enter team lead's name: ").strip()
                if not name:
                    print("❌ Name cannot be empty.")
                    continue
                tree.root = EmployeeNode(name)
                print(f"✅ {name} added as the team lead.")

        elif choice == "2":
            if tree.root is None:
                print("❌ Add the team lead first (option 1).")
                continue

            manager = input("Enter the manager's name: ").strip()
            employee = input("Enter the new employee's name: ").strip()
            side = input("Should this employee be on the LEFT or RIGHT of the manager? ").strip().lower()

            if side not in ("left", "right"):
                print("❌ Invalid side. Type 'left' or 'right'.")
                continue

            tree.insert(manager, employee, side)

        elif choice == "3":
            print("\n🌳  Current Team Structure:")
            tree.print_tree()

        elif choice == "4":
            print("Good Bye!")
            break

        else:
            print("❌ Invalid option. Try again.")


# ✅ Actually run the CLI when you execute the file
if __name__ == "__main__":
    run_company_directory()