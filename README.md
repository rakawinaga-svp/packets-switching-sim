# Packet Switching Simulation – Split, Send, Shuffle, Reassemble

## Overview
In real computer networks, large data is split into **packets** before being sent.  
Packets can arrive **out of order** and must be **reassembled** to reconstruct the original data.

In this activity, you will write Python code to:
1. Split a message into fixed-size packets with sequence numbers.
2. Shuffle the packets to simulate network transmission.
3. Reassemble the packets back into the original message.

This models the **packet switching** process in networks and gives practice with **array/list manipulation**.

## Learning Goals
By completing this exercise, you will:
- Understand the basic concept of packet switching in networks.
- Practice:
  - Splitting strings into chunks.
  - Using lists to store structured data.
  - Sorting lists based on a key.
  - Joining list elements to reconstruct data.

## Your Task
Edit **`main.py`** and implement the following functions:

### 1. `create_packets(message, packet_size)`
- **Input:** A string `message` and an integer `packet_size`.
- **Output:** A list of packets, where each packet is a list: `[sequence_number, data_chunk]`.
- Sequence numbers should start at `0` and increase by 1 for each packet.

### 2. `shuffle_packets(packets)`
- **Input:** A list of packets.
- **Output:** The same list, but shuffled randomly (use `random.shuffle()`).
- You must not lose or change packet data.

### 3. `reassemble_packets(packets)`
- **Input:** A list of shuffled packets.
- **Output:** A string representing the reassembled message.
- Must sort the packets by sequence number before joining.

## Example Output
When you run `main.py` with the provided `MESSAGE` and `PACKET_SIZE = 8`:

```
Original message:
This is a long message that will be sent over the network.

Packets created:
\[\[0, 'This is '], \[1, 'a long m'], \[2, 'essage t'], \[3, 'hat will'], \[4, ' be sent'], \[5, ' over th'], \[6, 'e networ'], \[7, 'k.']]

Shuffled packets:
\[\[5, ' over th'], \[1, 'a long m'], \[7, 'k.'], \[0, 'This is '], \[4, ' be sent'], \[2, 'essage t'], \[6, 'e networ'], \[3, 'hat will']]

Reassembled message:
This is a long message that will be sent over the network.

```

**Note:** Your output will differ in the shuffled packets section because of randomness.

## Autograding
Your code will be tested automatically using `pytest` when you push to GitHub Classroom.

## Files in this Repository

* **`main.py`** → The file you edit.
* **`test_main.py`** → The tests (do not edit).
* **`README.md`** → This file.

Good luck, and have fun packet-switching!
