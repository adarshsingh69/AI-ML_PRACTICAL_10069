
% Practical 6: Breadth-First Search (BFS)

% 1. Graph Facts
edge(a, b).
edge(a, c).
edge(b, d).
edge(b, e).
edge(c, f).
edge(d, g).
edge(e, g).
edge(f, g).

% 2. BFS Algorithm
bfs(Start, Goal, Path) :-
    bfs_queue([[Start]], Goal, RevPath),
    reverse(RevPath, Path).

bfs_queue([[Goal|Rest]|_], Goal, [Goal|Rest]).

bfs_queue([[Current|Rest]|Queue], Goal, Path) :-
    findall(Next,
        (edge(Current, Next), \+ member(Next, [Current|Rest])),
        Neighbours),
    extend_paths(Neighbours, [Current|Rest], NewPaths),
    append(Queue, NewPaths, UpdatedQueue),
    bfs_queue(UpdatedQueue, Goal, Path).

% 3. Extend paths
extend_paths([], _, []).

extend_paths([Node|Nodes], Path, [[Node|Path]|NewPaths]) :-
    extend_paths(Nodes, Path, NewPaths).

% 4. Output / Queries

% Query: bfs(a, g, Path).
% Output: Path = [a, b, d, g].

% Query: bfs(a, f, Path).
% Output: Path = [a, c, f].

% Query: bfs(b, g, Path).
% Output: Path = [b, d, g].

