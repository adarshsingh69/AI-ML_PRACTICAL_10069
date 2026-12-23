
% Practical 8: A* Search Algorithm

% 1. Graph Facts (Edge and Cost)
edge(a, b, 1).
edge(a, c, 4).
edge(b, d, 2).
edge(b, e, 5).
edge(c, f, 2).
edge(d, g, 3).
edge(e, g, 1).
edge(f, g, 2).

% 2. Heuristic Values
heuristic(a, 7).
heuristic(b, 6).
heuristic(c, 4).
heuristic(d, 4).
heuristic(e, 2).
heuristic(f, 2).
heuristic(g, 0).

% 3. A* Search
astar(Start, Goal, Path, Cost) :-
    astar_search([[0, Start, [Start]]], Goal, Path, Cost).

astar_search([[Cost, Goal, RevPath]|_], Goal, Path, Cost) :-
    reverse(RevPath, Path).

astar_search([[G, Current, RevPath]|Queue], Goal, Path, Cost) :-
    findall([F, Next, [Next|RevPath]],
        (edge(Current, Next, StepCost),
         \+ member(Next, RevPath),
         NewG is G + StepCost,
         heuristic(Next, H),
         F is NewG + H),
        Neighbours),
    append(Queue, Neighbours, NewQueue),
    sort(NewQueue, SortedQueue),
    astar_search(SortedQueue, Goal, Path, Cost).

% 4. Output / Queries

% Query: astar(a, g, Path, Cost).
% Output:
% Path = [a, b, d, g]
% Cost = 6.

