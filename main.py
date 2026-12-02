
# Step 1: Import required modules
import sqlite3
import csv

# Step 2: Connect to the database
conn = sqlite3.connect("students.db")

# Step 3: Create a cursor
cursor = conn.cursor()

# Step 4: Display confirmation
print("Connected to students.db")

# Step 5: Create the students table
create_table_query = """
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    course TEXT NOT NULL,
    year_level INTEGER NOT NULL
)
"""

# Step 6: Execute the SQL command
cursor.execute(create_table_query)

# Step 7: Commit changes
conn.commit()

# Step 8: Display success message
print("Table 'students' created successfully.")

# Step 9: Define sample student records
students = [
    ("Anna Reyes", "BS ECE", 3),
    ("Carlos Dela Cruz", "BS EE", 2),
    ("Mika Santos", "BS CE", 1)
]

# Step 10: Create parameterized INSERT query
insert_query = """
INSERT INTO students (full_name, course, year_level)
VALUES (?, ?, ?)
"""

# Step 11: Insert all records
cursor.execute("DELETE FROM students")
cursor.execute("DELETE FROM sqlite_sequence WHERE name='students'")
cursor.executemany(insert_query, students)

# Step 12: Commit transaction
conn.commit()

# Step 13: Display confirmation
print("Sample data inserted into 'students' table.")

# Step 14: Query all students
cursor.execute("SELECT * FROM students")

# Step 15: Fetch and display records
rows = cursor.fetchall()

print("\nAll Students:")
for row in rows:
    print(row)

# Step 16: Retrieve BS ECE students
cursor.execute("SELECT * FROM students WHERE course = 'BS ECE'")

print("\nBS ECE Students:")
print(cursor.fetchall())

# Step 17: Sort students by year level
cursor.execute("SELECT * FROM students ORDER BY year_level DESC")

print("\nSorted by Year Level:")
print(cursor.fetchall())

# Step 18: Limit results to two records
cursor.execute("SELECT * FROM students LIMIT 2")

print("\nTop 2 Students:")
print(cursor.fetchall())

# Step 19: Update a student's year level
cursor.execute("""
    UPDATE students
    SET year_level = 4
    WHERE full_name = 'Anna Reyes'
""")

conn.commit()

print("\nStudent record updated successfully.")

# Step 20: Display updated student
cursor.execute("SELECT * FROM students WHERE full_name = 'Anna Reyes'")

print("Updated Student:")
print(cursor.fetchone())

# Step 21: Delete a student record
cursor.execute("""
    DELETE FROM students
    WHERE full_name = 'Mika Santos'
""")

conn.commit()

print("\nStudent record deleted successfully.")

# Step 22: Display remaining students
cursor.execute("SELECT * FROM students")

print("Remaining Students:")
print(cursor.fetchall())

# Step 23: Count total students
cursor.execute("SELECT COUNT(*) FROM students")
print("\nTotal Students:", cursor.fetchone()[0])

# Step 24: Calculate average year level
cursor.execute("SELECT AVG(year_level) FROM students")
print("Average Year Level:", cursor.fetchone()[0])

# Step 25: Get highest year level
cursor.execute("SELECT MAX(year_level) FROM students")
print("Highest Year Level:", cursor.fetchone()[0])

# Step 26: Get lowest year level
cursor.execute("SELECT MIN(year_level) FROM students")
print("Lowest Year Level:", cursor.fetchone()[0])

# Step 27: Accept student information
name = input("\nEnter student name: ")
course = input("Enter course: ")
year = int(input("Enter year level: "))

# Step 28: Insert new student
cursor.execute("""
    INSERT INTO students (full_name, course, year_level)
    VALUES (?, ?, ?)
""", (name, course, year))

conn.commit()

print("New student added successfully.")

# Step 29: Delete all student records
cursor.execute("DELETE FROM students")
conn.commit()

print("\nAll student records have been deleted.")

# Step 30: Check if table is empty
cursor.execute("SELECT * FROM students")

print("Remaining Records:", cursor.fetchall())

# Step 31: Export student records to CSV
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Full Name", "Course", "Year Level"])
    writer.writerows(rows)

print("\nStudent records exported to students.csv successfully.")

# Step 32: Create a courses table
create_courses_table = """
CREATE TABLE IF NOT EXISTS courses (
    course_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_name TEXT NOT NULL,
    department TEXT NOT NULL
)
"""

cursor.execute(create_courses_table)
conn.commit()

print("\nCourses table created successfully.")

# Step 33: Insert course records
courses = [
    ("BS ECE", "Engineering"),
    ("BS EE", "Engineering"),
    ("BS CE", "Engineering")
]

# Clear previous course records
cursor.execute("DELETE FROM courses")
cursor.execute("DELETE FROM sqlite_sequence WHERE name='courses'")

insert_courses_query = """
INSERT INTO courses (course_name, department)
VALUES (?, ?)
"""

cursor.executemany(insert_courses_query, courses)
conn.commit()

print("Course records inserted successfully.")

# Step 34: Insert student records for JOIN
join_students = [
    ("Anna Reyes", "BS ECE", 3),
    ("Carlos Dela Cruz", "BS EE", 2),
    ("Mika Santos", "BS CE", 1)
]

cursor.execute("DELETE FROM students")
cursor.execute("DELETE FROM sqlite_sequence WHERE name='students'")

insert_join_students = """
INSERT INTO students (full_name, course, year_level)
VALUES (?, ?, ?)
"""

cursor.executemany(insert_join_students, join_students)
conn.commit()

print("Student records for JOIN inserted successfully.")

# Step 35: Join students and courses tables
cursor.execute("""
    SELECT students.full_name, students.course,
           courses.department, students.year_level
    FROM students
    INNER JOIN courses
    ON students.course = courses.course_name
""")

joined_records = cursor.fetchall()

print("\nJoined Student and Course Records:")
for record in joined_records:
    print(record)

# Step 36: Sort students alphabetically
cursor.execute("""
    SELECT * FROM students
    ORDER BY full_name ASC
""")

alphabetical_students = cursor.fetchall()

print("\nStudents in Alphabetical Order:")
for student in alphabetical_students:
    print(student)

# Step 37: Retrieve BS CE students and sort alphabetically
cursor.execute("""
    SELECT students.full_name, students.course,
           courses.department
    FROM students
    INNER JOIN courses
    ON students.course = courses.course_name
    WHERE students.course = 'BS CE'
    ORDER BY students.full_name ASC
""")

print("\nBS CE Students in Alphabetical Order:")
for row in cursor.fetchall():
    print(row)

# Step 38: Retrieve BS ECE students
cursor.execute("""
    SELECT students.full_name, students.course,
           courses.department
    FROM students
    INNER JOIN courses
    ON students.course = courses.course_name
    WHERE students.course = 'BS ECE'
    ORDER BY students.full_name ASC
""")

print("\nBS ECE Students:")
for row in cursor.fetchall():
    print(row)

# Step 39: Search records using a static LIKE query
cursor.execute("""
    SELECT * FROM students
    WHERE full_name LIKE '%Reyes%'
""")

print("\nStatic Search Result:")
for row in cursor.fetchall():
    print(row)

# Step 40: Search records using user input
keyword = input("\nEnter a name keyword to search: ")

cursor.execute("""
    SELECT * FROM students
    WHERE full_name LIKE ?
""", ('%' + keyword + '%',))

print("\nSearch Results:")
for row in cursor.fetchall():
    print(row)

# Step 41: Retrieve students with the highest year level
cursor.execute("""
    SELECT full_name, course
    FROM students
    WHERE year_level = (
        SELECT MAX(year_level) FROM students
    )
""")

print("\nHighest Year Level:")
print(cursor.fetchall())

# Step 42: Retrieve students enrolled in Engineering courses
cursor.execute("""
    SELECT * FROM students
    WHERE course IN (
        SELECT course_name
        FROM courses
        WHERE department LIKE '%Engineering%'
    )
""")

print("\nEngineering Students:")
print(cursor.fetchall())

# Step 43: Find courses with more than one student
cursor.execute("""
    SELECT course, COUNT(*) AS total
    FROM students
    GROUP BY course
    HAVING total > 1
""")

print("\nCourses with Multiple Students:")
print(cursor.fetchall())

# Step 44: Display student graduation status
cursor.execute("""
    SELECT *,
    CASE
        WHEN year_level >= 4 THEN 'Graduating'
        ELSE 'Regular'
    END AS status
    FROM students
""")

print("\nStudent Status:")
print(cursor.fetchall())

# Step 45: Use LEFT JOIN to display all students
cursor.execute("""
    SELECT students.full_name, courses.department
    FROM students
    LEFT JOIN courses
    ON students.course = courses.course_name
""")

print("\nLEFT JOIN:")
print(cursor.fetchall())

# Step 46: Count students with three-part names
cursor.execute("""
    SELECT COUNT(*)
    FROM students
    WHERE full_name LIKE '% % %'
""")

print("\nThree-Part Names:")
print(cursor.fetchone())

# Step 47: Get highest year level per course
cursor.execute("""
    SELECT course, MAX(year_level)
    FROM students
    GROUP BY course
    ORDER BY MAX(year_level) DESC
""")

print("\nHighest Year Level per Course:")
print(cursor.fetchall())

# Step 48: Retrieve every second student
cursor.execute("""
    SELECT * FROM students
    WHERE rowid % 2 = 0
""")

print("\nEven-Numbered Records:")
print(cursor.fetchall())

# Step 49: Search names with at least two e's
cursor.execute("""
    SELECT full_name
    FROM students
    WHERE full_name GLOB '*e*e*'
""")

print("\nNames with Two E's:")
print(cursor.fetchall())

# Step 50: Find students without a matching course
cursor.execute("""
    SELECT full_name, course
    FROM students
    WHERE NOT EXISTS (
        SELECT 1
        FROM courses
        WHERE course_name = students.course
    )
""")

print("\nStudents Without Matching Courses:")
print(cursor.fetchall())

# Step 51: Display course count and average year level
cursor.execute("""
    SELECT course, COUNT(*), AVG(year_level)
    FROM students
    GROUP BY course
""")

print("\nCourse Statistics:")
print(cursor.fetchall())

# Step 52: Display each student's initial
cursor.execute("""
    SELECT full_name,
           SUBSTR(full_name, 1, 1) AS initial
    FROM students
""")

print("\nStudent Initials:")
print(cursor.fetchall())

# Step 53: Search for a student using a keyword
search_keyword = input("\nEnter keyword: ")

cursor.execute("""
    SELECT * FROM students
    WHERE full_name LIKE ?
    LIMIT 1
""", ('%' + search_keyword + '%',))

print("\nDynamic Search:")
print(cursor.fetchone())

# Step 54: Find the most popular course
cursor.execute("""
    SELECT course, COUNT(*)
    FROM students
    GROUP BY course
    ORDER BY COUNT(*) DESC
    LIMIT 1
""")

print("\nMost Popular Course:")
print(cursor.fetchall())

# Step 55: Find unique courses matching conditions
cursor.execute("""
    SELECT DISTINCT course
    FROM students
    WHERE full_name LIKE '%a%'
    AND year_level BETWEEN 2 AND 4
""")

print("\nUnique Courses:")
print(cursor.fetchall())

# Step 56: Find students with the longest name
cursor.execute("""
    SELECT *
    FROM students
    WHERE LENGTH(full_name) = (
        SELECT MAX(LENGTH(full_name))
        FROM students
    )
""")

print("\nLongest Student Name:")
print(cursor.fetchall())

# Step 57: Count BS CE students in the lowest year level
cursor.execute("""
    SELECT COUNT(*)
    FROM students
    WHERE course = 'BS CE'
    AND year_level = (
        SELECT MIN(year_level)
        FROM students
        WHERE course = 'BS CE'
    )
""")

print("\nLowest Year Level BS CE Count:")
print(cursor.fetchall())

# Step 58: Find students in Computer-related courses
cursor.execute("""
    SELECT students.full_name,
           students.year_level,
           courses.department
    FROM students
    INNER JOIN courses
    ON students.course = courses.course_name
    WHERE courses.department LIKE '%Computer%'
""")

print("\nComputer-Related Students:")
print(cursor.fetchall())

# Step 59: Handle errors for a non-existent table
try:
    cursor.execute("SELECT * FROM unknown_table")
except Exception as e:
    print("\nError Handling:")
    print("Error:", e)

# Step 60: Find course(s) with the highest number of students
cursor.execute("""
    SELECT course, COUNT(*)
    FROM students
    GROUP BY course
    HAVING COUNT(*) = (
        SELECT MAX(cnt)
        FROM (
            SELECT COUNT(*) AS cnt
            FROM students
            GROUP BY course
        )
    )
""")

print("\nCourse(s) with Highest Enrollment:")
print(cursor.fetchall())

# Close database connection
conn.close()

print("\nDatabase connection closed.")