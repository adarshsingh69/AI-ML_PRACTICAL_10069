
% Practical 11: Map Coloring using CSP

% 1. Available Colors
color(red).
color(green).
color(blue).

% 2. Neighboring Regions
neighbor(a, b).
neighbor(a, c).
neighbor(b, c).
neighbor(b, d).
neighbor(c, d).

% 3. Check Different Colors
different_color(X, Y) :-
    color(X),
    color(Y),
    X \= Y.

% 4. Map Coloring Rules
coloring(A, B, C, D) :-
    color(A),
    color(B),
    color(C),
    color(D),

    A \= B,
    A \= C,
    B \= C,
    B \= D,
    C \= D.

% 5. Output / Queries

% Query: coloring(A, B, C, D).
% Output:
% A = red,
% B = green,
% C = blue,
% D = red.

