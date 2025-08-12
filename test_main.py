import main
import random

def test_create_packets():
    packets = main.create_packets(main.MESSAGE, main.PACKET_SIZE)
    # Check correct number of packets
    expected_count = -(-len(main.MESSAGE) // main.PACKET_SIZE)  # ceiling division
    assert len(packets) == expected_count, "Wrong number of packets"
    # Check sequence numbers
    for i, packet in enumerate(packets):
        assert packet[0] == i, f"Packet {i} has wrong sequence number"
    # Check content
    reconstructed = "".join(p[1] for p in packets)
    assert reconstructed == main.MESSAGE, "Packets don't reconstruct the message correctly"


def test_shuffle_packets():
    packets = main.create_packets(main.MESSAGE, main.PACKET_SIZE)
    shuffled = main.shuffle_packets(packets[:])  # Pass a copy
    assert sorted(shuffled, key=lambda p: p[0]) == packets, "Shuffled packets lost or changed data"
    assert shuffled != packets, "Packets were not shuffled"


def test_reassemble_packets():
    packets = main.create_packets(main.MESSAGE, main.PACKET_SIZE)
    random.shuffle(packets)
    reassembled = main.reassemble_packets(packets)
    assert reassembled == main.MESSAGE, "Reassembled message is incorrect"