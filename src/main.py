"""Main CLI application."""
import argparse
from src.assembler import parse_yaml, translate_to_ir, assemble_to_binary
from src.interpreter import run_program, dump_memory_to_xml


def main():
    """Parse arguments and run assembler or interpreter."""
    parser = argparse.ArgumentParser(description="VM CLI")
    parser.add_argument("mode", choices=["asm", "run"], help="Mode")
    parser.add_argument("input", help="Input file")
    parser.add_argument("output", help="Output file")
    parser.add_argument("--test", action="store_true", help="Test mode")
    args = parser.parse_args()

    if args.mode == "asm":
        program = parse_yaml(args.input)
        ir = translate_to_ir(program)
        binary = assemble_to_binary(ir)

        if args.test:
            print("Intermediate Representation:")
            for cmd in ir:
                print(f"  {cmd['op']}: {cmd['arg']}")
            print(f"Binary size: {len(binary)} bytes")
            print("Bytes:", ", ".join(f"0x{b:02X}" for b in binary))
        else:
            print(f"Assembled successfully. Size: {len(binary)} bytes")

        with open(args.output, "wb") as file:
            file.write(binary)

    elif args.mode == "run":
        with open(args.input, "rb") as file:
            binary = bytearray(file.read())
        
        memory, _ = run_program(binary)
        dump_memory_to_xml(memory, 0, 20, args.output)
        print(f"Execution finished. Dump saved to {args.output}")


if __name__ == "__main__":
    main()