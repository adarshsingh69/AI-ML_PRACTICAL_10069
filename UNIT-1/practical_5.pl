
% Practical 5: Student Performance Analysis

% 1. Student Marks
marks(adarsh, 95).
marks(rahul, 75).
marks(rohit, 55).
marks(aman, 30).
marks(raj, 85).

% 2. Rules for Classification

% Topper
performance(Student, topper) :-
    marks(Student, Marks),
    Marks >= 90.

% Average
performance(Student, average) :-
    marks(Student, Marks),
    Marks >= 40,
    Marks < 90.

% Fail
performance(Student, fail) :-
    marks(Student, Marks),
    Marks < 40.

% 3. Output / Queries

% Query: performance(adarsh, Result).
% Output: Result = topper.

% Query: performance(rahul, Result).
% Output: Result = average.

% Query: performance(aman, Result).
% Output: Result = fail.

% Query: performance(raj, Result).
% Output: Result = average.

