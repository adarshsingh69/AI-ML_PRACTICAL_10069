
% Practical 7: Greedy Best-First Search

% 1. Graph Facts
edge(a, b).
edge(a, c).
edge(b, d).
edge(b, e).
edge(c, f).
edge(c, g).
edge(d, h).
edge(e, h).
edge(f, h).
edge(g, h).

% 2. Heuristic Values
heuristic(a, 7).
heuristic(b, 6).
heuristic(c, 4).
heuristic(d, 5).
heuristic(e, 3).
heuristic(f, 2).
heuristic(g, 1).
heuristic(h, 0).

% 3. Greedy Best-First Search
greedy_search(Start, Goal, Path) :-
    greedy([[Start]], Goal, RevPath),
    reverse(RevPath, Path).

greedy([[Goal|Rest]|_], Goal, [Goal|Rest]).

greedy([[Current|Rest]|Queue], Goal, Path) :-
    findall(H-[Next|[Current|Rest]],
        (edge(Current, Next),
         \+ member(Next, [Current|Rest]),
         heuristic(Next, H)),
        Neighbours),
    sort(Neighbours, Sorted),
    extract_paths(Sorted, NewPaths),
    append(Queue, NewPaths, UpdatedQueue),
    greedy(UpdatedQueue, Goal, Path).

% 4. Extract Paths
extract_paths([], []).

extract_paths([_-Path|Rest], [Path|Paths]) :-
    extract_paths(Rest, Paths).

% 5. Output / Queries

% Query: greedy_search(a, h, Path).
% Output: Path = [a, c, g, h].

