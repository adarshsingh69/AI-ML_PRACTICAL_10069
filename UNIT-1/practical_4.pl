
% Practical 4: College Timetable Database

% 1. Faculty Facts
faculty(surya, ai_ml).
faculty(rahul, python).
faculty(amit, java).
faculty(priya, mathematics).

% 2. Subject Facts
subject(ai_ml).
subject(python).
subject(java).
subject(mathematics).

% 3. Classroom Facts
classroom(room101).
classroom(room102).
classroom(room103).
classroom(room104).

% 4. Timetable Facts
timetable(monday, 10, ai_ml, surya, room101).
timetable(monday, 11, python, rahul, room102).
timetable(tuesday, 10, java, amit, room103).
timetable(wednesday, 12, mathematics, priya, room104).
timetable(thursday, 10, ai_ml, surya, room101).

% 5. Rules

% Find faculty teaching a subject
teaches(Teacher, Subject) :-
    faculty(Teacher, Subject).

% Find classroom for a subject
subject_room(Subject, Room) :-
    timetable(_, _, Subject, _, Room).

% Find timetable for a faculty
faculty_schedule(Teacher, Day, Time, Subject, Room) :-
    timetable(Day, Time, Subject, Teacher, Room).

% 6. Output / Queries

% Query: faculty(surya, ai_ml).
% Output: true.

% Query: teaches(rahul, python).
% Output: true.

% Query: subject_room(ai_ml, Room).
% Output: Room = room101.

% Query: faculty_schedule(surya, Day, Time, Subject, Room).
% Output:
% Day = monday, Time = 10,
% Subject = ai_ml, Room = room101 ;
% Day = thursday, Time = 10,
% Subject = ai_ml, Room = room101.

