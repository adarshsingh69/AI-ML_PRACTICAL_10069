
% Practical 2: Arithmetic Operations, Factorial
% and Fibonacci Series using Recursion

% 1. Arithmetic Operations

% Addition
add(A, B, Result) :-
    Result is A + B.

% Subtraction
subtract(A, B, Result) :-
    Result is A - B.

% Multiplication
multiply(A, B, Result) :-
    Result is A * B.

% Division
divide(A, B, Result) :-
    B =\= 0,
    Result is A / B.

% 2. Factorial using Recursion

factorial(0, 1).

factorial(N, Result) :-
    N > 0,
    N1 is N - 1,
    factorial(N1, R),
    Result is N * R.

% 3. Fibonacci Series using Recursion

fibonacci(0, 0).

fibonacci(1, 1).

fibonacci(N, Result) :-
    N > 1,
    N1 is N - 1,
    N2 is N - 2,
    fibonacci(N1, R1),
    fibonacci(N2, R2),
    Result is R1 + R2.

% 4. Output / Queries

% Query: add(10, 5, R).
% Output: R = 15.

% Query: subtract(10, 5, R).
% Output: R = 5.

% Query: multiply(10, 5, R).
% Output: R = 50.

% Query: divide(10, 5, R).
% Output: R = 2.

% Query: factorial(5, R).
% Output: R = 120.

% Query: fibonacci(6, R).
% Output: R = 8.

