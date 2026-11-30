class Node:
    def __init__(self, name, is_store=False, initial_stones=4):
        self.name = name
        self.stones = initial_stones
        self.is_store = is_store
        self.next = None

        if self.is_store == True:
            self.stones = 0


class CircularLinkedList:

    def create_board(self):
        # Counter-clockwise order: each player's store comes right after their own pits.
        names = [
            "A1", "A2", "A3", "A4", "A5", "A6", "Store A",
            "B1", "B2", "B3", "B4", "B5", "B6", "Store B"
        ]

        self.head = Node(names[0])
        current = self.head

        i = 1
        while i < 14:
            if names[i] == "Store A" or names[i] == "Store B":
                new_node = Node(names[i], is_store=True)
            else:
                new_node = Node(names[i]) 

            current.next = new_node
            current = new_node
            i += 1

        current.next = self.head

    def show_board(self):
        current_node = self.head
        row_A = []
        row_B = []
        store_a = 0
        store_b = 0

        while True:
            node_name = current_node.name

            if current_node.is_store:
                if node_name == "Store A":
                    store_a = current_node.stones
                elif node_name == "Store B":
                    store_b = current_node.stones
            else:
                if node_name.startswith("A"):
                    row_A.append(current_node.stones)
                elif node_name.startswith("B"):
                    row_B.append(current_node.stones)

            current_node = current_node.next
            if current_node == self.head:
                break

        row_B.reverse()

        formatted_b_stones = [f"{x:2d}" for x in row_B]
        formatted_a_stones = [f"{x:2d}" for x in row_A]

        pits_str_b = " | ".join(formatted_b_stones)
        pits_str_a = " | ".join(formatted_a_stones)

        print("\n" + "=" * 70)

        b_headers = ["B-6", "B-5", "B-4", "B-3", "B-2", "B-1"]
        print(" " * 12 + "   ".join(b_headers))

        print(f"Store B[{store_b:2d}]  {pits_str_b}")
        print(f"{' ' * 12}  {pits_str_a}  Store A[{store_a:2d}]")

        a_headers = ["A-1", "A-2", "A-3", "A-4", "A-5", "A-6"]
        print(" " * 12 + "   ".join(a_headers))

        print("=" * 70)

    def find_pit(self, pit_name):
        current_node = self.head
        while True:
            if current_node.name == pit_name:
                return current_node
            current_node = current_node.next
            if current_node == self.head:
                return None

    def move(self, start_pit_name, player_turn):
        start_node = self.find_pit(start_pit_name)  

        if start_node is None:
            print("error: pit could not find")
            return "error"

        if player_turn == 'A' and not start_node.name.startswith("A"):
            print("Error: Player A can only move stones from A pits!")
            return "error"

        if player_turn == 'B' and not start_node.name.startswith("B"):
            print("Error: Player B can only move stones from B pits!")
            return "error"

        if start_node.is_store:
            print("Error: You Can Not Take Stones From a Store")
            return "error"

        if start_node.stones == 0:
            print("Error: Not Allowed To make A move From An Empty Pit")
            return "error"

        stones_in_hand = start_node.stones
        start_node.stones = 0
        current = start_node.next

        while stones_in_hand > 0:
            if player_turn == 'A' and current.name == "Store B":
                current = current.next
            elif player_turn == 'B' and current.name == "Store A":
                current = current.next
            else:
                current.stones += 1
                stones_in_hand -= 1
                if stones_in_hand > 0:
                    current = current.next

        return False


def is_game_over(board):
    stones_a = 0
    for i in range(1, 7):
        pit_name = f"A{i}"
        pit = board.find_pit(pit_name)
        stones_a = stones_a + pit.stones

    stones_b = 0
    for i in range(1, 7):
        pit_name = f"B{i}"
        pit = board.find_pit(pit_name)
        stones_b = stones_b + pit.stones

    return stones_a == 0 or stones_b == 0


if __name__ == "__main__":
    mancala = CircularLinkedList()
    mancala.create_board()

    current_player = "A"
    print("..........WELCOME TO MANGALA GAME.......")

    while is_game_over(mancala) == False:
        mancala.show_board()
        print(f"current turn: player {current_player}")

        choice = input("select a pit ex:A1,A2,B3...").upper()

        result = mancala.move(choice, current_player)

        if result == "error":
            continue

        if current_player == "A":
            current_player = "B"
        else:
            current_player = "A"

    print("\n" + "=" * 20)
    print("........GAME OVER.......")
    print("=" * 20)

    mancala.show_board()

    score_a = mancala.find_pit("Store A").stones
    score_b = mancala.find_pit("Store B").stones

    print(f"final score......... Player A: {score_a}.......Player B: {score_b}")

    if score_a > score_b:
        print("WINNER IS PLAYER A")
    elif score_b > score_a:
        print("WINNER IS PLAYER B")
    else:
        print("DRAW")
