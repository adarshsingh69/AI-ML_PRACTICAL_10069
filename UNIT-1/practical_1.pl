
% Practical 1: Student-Course Knowledge Base
% Using Facts, Predicates, Clauses and Goals

% 1. Student Facts
student(adarsh).
student(rahul).
student(rohit).
student(aman).

% 2. Course Facts
course(python).
course(java).
course(ai_ml).
course(c_programming).

% 3. Enrollment Facts
enrolled(adarsh, python).
enrolled(adarsh, ai_ml).
enrolled(rahul, java).
enrolled(rohit, c_programming).
enrolled(aman, python).

% 4. Rules
studies(Student, Course) :-
    enrolled(Student, Course).

student_in_course(Student, Course) :-
    student(Student),
    course(Course),
    enrolled(Student, Course).

% 5. Goals / Queries

% Check whether Adarsh is a student
% ?- student(adarsh).
% Output: true.

% Check whether Adarsh is enrolled in Python
% ?- enrolled(adarsh, python).
% Output: true.

% Find all courses of Adarsh
% ?- studies(adarsh, Course).
% Output:
% Course = python ;
% Course = ai_ml.

% Find all students enrolled in Python
% ?- enrolled(Student, python).
% Output:
% Student = adarsh ;
% Student = aman.

% Check student and course relationship
% ?- student_in_course(rahul, java).
% Output: true.

