#!/usr/bin/env python3
"""Expression evaluator — safe math evaluation with variables and functions."""
import math,re
def evaluate(expr,variables=None):
    if variables is None:variables={}
    tokens=tokenize(expr);pos=[0]
    def parse_expr():
        left=parse_term()
        while pos[0]<len(tokens) and tokens[pos[0]] in"+-":
            op=tokens[pos[0]];pos[0]+=1;right=parse_term()
            left=left+right if op=="+" else left-right
        return left
    def parse_term():
        left=parse_power()
        while pos[0]<len(tokens) and tokens[pos[0]] in"*/":
            op=tokens[pos[0]];pos[0]+=1;right=parse_power()
            left=left*right if op=="*" else left/right
        return left
    def parse_power():
        base=parse_unary()
        if pos[0]<len(tokens) and tokens[pos[0]]=="^":
            pos[0]+=1;exp=parse_power();return base**exp
        return base
    def parse_unary():
        if pos[0]<len(tokens) and tokens[pos[0]]=="-":pos[0]+=1;return-parse_atom()
        return parse_atom()
    def parse_atom():
        t=tokens[pos[0]]
        if t=="(":pos[0]+=1;v=parse_expr();pos[0]+=1;return v
        pos[0]+=1
        if t in variables:return variables[t]
        funcs={"sin":math.sin,"cos":math.cos,"sqrt":math.sqrt,"abs":abs,"log":math.log,"exp":math.exp}
        if t in funcs:
            pos[0]+=1;v=parse_expr();pos[0]+=1;return funcs[t](v)
        return float(t)
    return parse_expr()
def tokenize(s):return[t for t in re.findall(r'\d+\.?\d*|[a-z]+|[+\-*/^()]',s)]
def main():
    print(evaluate("2+3*4"))
    print(evaluate("sin(3.14159/2)"))
    print(evaluate("x^2+y",{"x":3,"y":1}))
if __name__=="__main__":main()
