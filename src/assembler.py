"""Assembler module for translating YAML to machine code."""
import yaml
from src.constants import (
    CMD_LOAD_CONST,
    CMD_READ_MEM,
    CMD_WRITE_MEM,
    CMD_BITREVERSE,
)


def parse_yaml(file_path: str) -> list:
    """Parse YAML file into intermediate representation."""
    with open(file_path, "r", encoding="utf-8") as file:
        data = yaml.safe_load(file)
    return data["program"]


def translate_to_ir(program: list) -> list:
    """Translate parsed YAML to internal representation (list of dicts)."""
    ir = []
    for item in program:
        op = list(item.keys())[0]
        arg = item[op]
        ir.append({"op": op, "arg": arg})
    return ir


def assemble_to_binary(ir: list) -> bytearray:
    """Translate internal representation to binary machine code."""
    binary = bytearray()
    for cmd in ir:
        op = cmd["op"]
        arg = cmd["arg"]

        if op == "load_const":
            code = CMD_LOAD_CONST | (arg << 7)
            binary.extend(code.to_bytes(2, byteorder="little"))
        elif op == "read_mem":
            code = CMD_READ_MEM
            binary.extend(code.to_bytes(1, byteorder="little"))
        elif op == "write_mem":
            code = CMD_WRITE_MEM | (arg << 7)
            binary.extend(code.to_bytes(2, byteorder="little"))
        elif op == "bitreverse":
            code = CMD_BITREVERSE | (arg << 7)
            binary.extend(code.to_bytes(3, byteorder="little"))
    return binary