"""Interpreter module for executing VM binary code."""
import xml.etree.ElementTree as ET
from src.constants import (
    CMD_LOAD_CONST,
    CMD_READ_MEM,
    CMD_WRITE_MEM,
    CMD_BITREVERSE,
    MEMORY_SIZE,
    BITS_8,
)


def bit_reverse(value: int) -> int:
    """Reverse bits of an 8-bit integer."""
    binary_str = format(value, f"0{BITS_8}b")
    reversed_str = binary_str[::-1]
    return int(reversed_str, 2)


def run_program(binary_data: bytearray) -> tuple:
    """Execute the binary program and return memory and stack."""
    memory = bytearray(MEMORY_SIZE)
    stack = []
    pc = 0

    while pc < len(binary_data):
        first_byte = binary_data[pc]
        cmd_id = first_byte & 0x7F

        if cmd_id == CMD_LOAD_CONST:
            word = int.from_bytes(binary_data[pc : pc + 2], "little")
            value = (word >> 7) & 0xFF
            stack.append(value)
            pc += 2
        elif cmd_id == CMD_READ_MEM:
            addr = stack.pop()
            stack.append(memory[addr])
            pc += 1
        elif cmd_id == CMD_WRITE_MEM:
            word = int.from_bytes(binary_data[pc : pc + 2], "little")
            offset = (word >> 7) & 0x7F
            addr = stack.pop()
            value = stack.pop()
            memory[addr + offset] = value
            pc += 2
        elif cmd_id == CMD_BITREVERSE:
            word = int.from_bytes(binary_data[pc : pc + 3], "little")
            addr = (word >> 7) & 0xFFF
            value = stack.pop()
            memory[addr] = bit_reverse(value)
            pc += 3
        else:
            break

    return memory, stack


def dump_memory_to_xml(memory: bytearray, start: int, end: int, path: str):
    """Save memory dump to XML file."""
    root = ET.Element("memory")
    for i in range(start, end):
        cell = ET.SubElement(root, "cell")
        cell.set("address", str(i))
        cell.text = str(memory[i])
    tree = ET.ElementTree(root)
    tree.write(path, encoding="utf-8", xml_declaration=True)