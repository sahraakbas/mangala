<div align="center">

# 🪨 Mangala

**The traditional Mangala (Mancala) board game for two players in the terminal, built on a hand-written circular linked list.**

![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)
![No dependencies](https://img.shields.io/badge/dependencies-none-2a9d8f?style=for-the-badge)

<img src="docs/mancala_board.webp" alt="Mancala board" width="420">

</div>

---

## 📖 About

Mangala is one of the oldest strategy games in the world. This version was built as a **data structures project**: the board isn't a list or an array. It's a **circular singly linked list** with 14 nodes (12 pits + 2 stores), so "sowing" stones around the board is a natural walk through the list.

```
======================================================================
            B-6   B-5   B-4   B-3   B-2   B-1
Store B[ 0]   4 |  4 |  4 |  4 |  4 |  4
               4 |  4 |  4 |  4 |  4 |  4  Store A[ 0]
            A-1   A-2   A-3   A-4   A-5   A-6
======================================================================
current turn: player A
select a pit ex:A1,A2,B3...
```

## 🎮 How to Play

1. Run the game. Player **A** starts.
2. On your turn, type the name of one of your own pits (for example `A3` or `B5`).
3. All stones in that pit are picked up and dropped one by one into the following pits, counter-clockwise. Your opponent's store is skipped.
4. Turns alternate. The game ends when all six pits on one side are empty.
5. The player with more stones in their **store** wins.

Invalid moves (your opponent's pit, an empty pit, a store) are rejected and you can try again.

## 🚀 Running

No external libraries are needed.

```bash
python mangala.py
```

## 🛠️ Technical Details

- **`Node`**: one pit or store (name, stone count, `is_store`, pointer to the next node)
- **`CircularLinkedList`**: builds the 14-node ring and handles drawing the board, finding pits and moves
- Moves walk the ring node by node, and the opponent's store is skipped during sowing
- The game is over when every pit on one side is empty

## 📄 Documents

| Document | Contents |
|---|---|
| [Design Document](docs/design_document_mangala_project.pdf) | Design decisions and data structure choice |
| [User Manual](docs/User_Manual_Mangala.pdf) | How to play, step by step |
| [Complexity Analysis](docs/Mangala_Complexity_Analysis.pdf) | Time and space complexity of the operations |

<div align="center">
<img src="docs/circular_diagram.jpeg" alt="Circular linked list diagram" width="380">
&nbsp;&nbsp;
<img src="docs/flow_chart.png" alt="Game flow chart" width="380">
</div>
