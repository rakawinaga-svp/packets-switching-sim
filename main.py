import random

PACKET_SIZE = 8  # Characters per packet
MESSAGE = "This is a long message that will be sent over the network."


def create_packets(message, packet_size):
    """
    Split the message into packets of size `packet_size`.
    Each packet is a list: [sequence_number, data]
    """
    packets = []
    # TODO: Loop through the message in steps of packet_size
    #       Create a packet [sequence_number, data_chunk]
    #       Append it to packets
    return packets


def shuffle_packets(packets):
    """
    Shuffle the packets to simulate out-of-order arrival.
    """
    # TODO: Shuffle the packets list and return it
    return packets


def reassemble_packets(packets):
    """
    Reassemble packets into the original message.
    """
    # TODO: Sort packets by sequence number
    #       Join all the data parts
    return ""


if __name__ == "__main__":
    # This part is for manual testing
    print("Original message:")
    print(MESSAGE)

    packets = create_packets(MESSAGE, PACKET_SIZE)
    print("\nPackets created:")
    print(packets)

    shuffled = shuffle_packets(packets)
    print("\nShuffled packets:")
    print(shuffled)

    reassembled = reassemble_packets(shuffled)
    print("\nReassembled message:")
    print(reassembled)