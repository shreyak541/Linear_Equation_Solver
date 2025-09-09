# Linear Equation Solver (2x2)

This Python script solves a system of **two linear equations with two variables** using the determinant method.

---

## What Are Linear Equations?

A linear equation is an equation of the form **ax + by = c**, where a, b, and c are constants.  
A system of two linear equations can be solved to find the values of **x** and **y**.

---

## How It Works

1. Prompts you to enter the coefficients and constants: a1, b1, c1, a2, b2, c2.  
2. Calculates the determinant of the coefficient matrix.  
3. Checks if the determinant is zero (no unique solution).  
4. If determinant is non-zero, calculates x and y using Cramer’s Rule.  
5. Prints the solution.

---

## How to Run

Save the file as `linear_equation_solver.py` and run it:

```bash
python linear_equation_solver.py
