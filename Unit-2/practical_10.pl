
% Practical 10: Simulated Annealing Algorithm

% 1. State Values
value(a, 10).
value(b, 15).
value(c, 12).
value(d, 20).
value(e, 18).

% 2. Neighbour Facts
neighbour(a, b).
neighbour(a, c).
neighbour(b, d).
neighbour(b, e).
neighbour(c, e).

% 3. Simulated Annealing
simulated_annealing(Start, Path) :-
    anneal(Start, 10, [Start], RevPath),
    reverse(RevPath, Path).

anneal(Current, 0, Path, Path).

anneal(Current, Temperature, Visited, Path) :-
    Temperature > 0,
    findall(Next,
        (neighbour(Current, Next),
         \+ member(Next, Visited)),
        Neighbours),
    ( Neighbours = [] ->
        Path = Visited
    ;
        Neighbours = [Next|_],
        value(Current, CurrentValue),
        value(Next, NextValue),
        ( NextValue > CurrentValue ->
            NewTemperature is Temperature - 1,
            anneal(Next, NewTemperature,
                   [Next|Visited], Path)
        ;
            NewTemperature is Temperature - 1,
            anneal(Current, NewTemperature,
                   Visited, Path)
        )
    ).

% 4. Output / Queries

% Query: simulated_annealing(a, Path).
% Output: Path = [a, b, d].

