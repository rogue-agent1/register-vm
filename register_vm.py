#!/usr/bin/env python3
"""register_vm - Register-based virtual machine with ALU operations."""
import sys

class RegisterVM:
    LOAD, STORE, ADD, SUB, MUL, DIV, MOD = 0, 1, 2, 3, 4, 5, 6
    CMP, JMP, JZ, JNZ, CALL, RET, PUSH, POP = 7, 8, 9, 10, 11, 12, 13, 14
    HALT, PRINT = 15, 16

    def __init__(self, num_regs=16):
        self.regs = [0] * num_regs
        self.memory = [0] * 65536
        self.stack = []
        self.call_stack = []
        self.ip = 0
        self.flags = {"zero": False, "neg": False}
        self.output = []

    def _set_flags(self, val):
        self.flags["zero"] = val == 0
        self.flags["neg"] = val < 0

    def run(self, program):
        self.ip = 0
        while self.ip < len(program):
            op = program[self.ip]
            if op[0] == self.HALT:
                break
            elif op[0] == self.LOAD:
                self.regs[op[1]] = op[2]
            elif op[0] == self.STORE:
                self.memory[op[2]] = self.regs[op[1]]
            elif op[0] == self.ADD:
                self.regs[op[1]] = self.regs[op[2]] + self.regs[op[3]]
                self._set_flags(self.regs[op[1]])
            elif op[0] == self.SUB:
                self.regs[op[1]] = self.regs[op[2]] - self.regs[op[3]]
                self._set_flags(self.regs[op[1]])
            elif op[0] == self.MUL:
                self.regs[op[1]] = self.regs[op[2]] * self.regs[op[3]]
            elif op[0] == self.DIV:
                self.regs[op[1]] = self.regs[op[2]] // self.regs[op[3]]
            elif op[0] == self.MOD:
                self.regs[op[1]] = self.regs[op[2]] % self.regs[op[3]]
            elif op[0] == self.CMP:
                self._set_flags(self.regs[op[1]] - self.regs[op[2]])
            elif op[0] == self.JMP:
                self.ip = op[1]
                continue
            elif op[0] == self.JZ:
                if self.flags["zero"]:
                    self.ip = op[1]
                    continue
            elif op[0] == self.JNZ:
                if not self.flags["zero"]:
                    self.ip = op[1]
                    continue
            elif op[0] == self.PUSH:
                self.stack.append(self.regs[op[1]])
            elif op[0] == self.POP:
                self.regs[op[1]] = self.stack.pop()
            elif op[0] == self.CALL:
                self.call_stack.append(self.ip + 1)
                self.ip = op[1]
                continue
            elif op[0] == self.RET:
                self.ip = self.call_stack.pop()
                continue
            elif op[0] == self.PRINT:
                self.output.append(self.regs[op[1]])
            self.ip += 1
        return self.output

    R = None  # namespace alias
VM = RegisterVM

def test():
    vm = VM()
    prog = [
        (VM.LOAD, 0, 10),
        (VM.LOAD, 1, 20),
        (VM.ADD, 2, 0, 1),
        (VM.PRINT, 2),
        (VM.HALT,),
    ]
    out = vm.run(prog)
    assert out == [30]
    vm2 = VM()
    prog2 = [
        (VM.LOAD, 0, 5),
        (VM.LOAD, 1, 1),
        (VM.LOAD, 2, 0),
        (VM.LOAD, 3, 1),
        (VM.CMP, 0, 2),
        (VM.JZ, 9),
        (VM.ADD, 3, 3, 0),
        (VM.SUB, 0, 0, 1),
        (VM.JMP, 4),
        (VM.PRINT, 3),
        (VM.HALT,),
    ]
    out2 = vm2.run(prog2)
    assert out2 == [16]
    vm3 = VM()
    prog3 = [
        (VM.LOAD, 0, 42),
        (VM.PUSH, 0),
        (VM.LOAD, 0, 0),
        (VM.POP, 1),
        (VM.PRINT, 1),
        (VM.HALT,),
    ]
    assert vm3.run(prog3) == [42]
    print("All tests passed!")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("register_vm: Register VM. Use --test")
