
% Practical 3: List Operations in Prolog

% 1. Append two lists
append_lists(List1, List2, Result) :-
    append(List1, List2, Result).

% 2. Reverse a list
reverse_list(List, Result) :-
    reverse(List, Result).

% 3. Search an element in a list
search_element(Element, List) :-
    member(Element, List).

% 4. Find length of a list
list_length(List, Length) :-
    length(List, Length).

% 5. Output / Queries

% Append two lists
% Query: append_lists([1,2,3], [4,5], R).
% Output: R = [1,2,3,4,5].

% Reverse a list
% Query: reverse_list([1,2,3,4], R).
% Output: R = [4,3,2,1].

% Search an element
% Query: search_element(3, [1,2,3,4]).
% Output: true.

% Find list length
% Query: list_length([1,2,3,4,5], R).
% Output: R = 5.

