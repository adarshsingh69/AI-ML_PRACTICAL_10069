
% Practical 12: N-Queens Problem using Backtracking

% 1. Check Safe Position
safe(_, []).
safe(Queen, [Next|Rest]) :-
    Queen = queen(Row, Col),
    Next = queen(NextRow, NextCol),

    Col =\= NextCol,
    abs(Row - NextRow) =\= abs(Col - NextCol),

    safe(Queen, Rest).

% 2. Place Queens
place_queens(N, Queens) :-
    place(1, N, [], Queens).

place(Row, N, Placed, Queens) :-
    Row > N,
    Queens = Placed.

place(Row, N, Placed, Queens) :-
    Row =< N,
    between(1, N, Col),
    Queen = queen(Row, Col),
    safe(Queen, Placed),
    NextRow is Row + 1,
    place(NextRow, N, [Queen|Placed], Queens).

% 3. Output / Queries

% Query: place_queens(4, Queens).
% Output:
% Queens = [queen(4,3), queen(3,1),
%           queen(2,4), queen(1,2)].

