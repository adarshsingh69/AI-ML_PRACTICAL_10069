
% Practical 9: Hill Climbing Algorithm

% 1. Neighbour Facts
neighbour(a, b).
neighbour(a, c).
neighbour(b, d).
neighbour(b, e).
neighbour(c, f).
neighbour(c, g).

% 2. Heuristic Values
value(a, 1).
value(b, 3).
value(c, 2).
value(d, 5).
value(e, 4).
value(f, 6).
value(g, 3).

% 3. Hill Climbing Algorithm
hill_climb(Current, Path) :-
    hill_climb_search(Current, [Current], Path).

hill_climb_search(Current, Visited, Path) :-
    findall(V-Next,
        (neighbour(Current, Next),
         \+ member(Next, Visited),
         value(Next, V)),
        Neighbours),
    ( Neighbours = [] ->
        reverse(Visited, Path)
    ;
        sort(Neighbours, Sorted),
        last(Sorted, Best-Next),
        value(Current, CurrentValue),
        ( Best > CurrentValue ->
            hill_climb_search(Next, [Next|Visited], Path)
        ;
            reverse(Visited, Path)
        )
    ).

% 4. Output / Queries

% Query: hill_climb(a, Path).
% Output: Path = [a, b, d].

