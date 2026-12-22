import asyncio

from db import get_connection, create_tables
from student_repo import (add_student, get_all_students, get_student, update_age, delete_student)


async def main():
    conn = await get_connection()
    try:
        await create_tables(conn)

        while True:
            print('''
1. Add student
2. Get all students
3. Get student by id
4. Update age
5. Delete student
0. Exit
''')
            choose = input('Choose one: ')

            try:
                if choose == '1':
                    firstname = input('Enter your firstname: ')
                    lastname = input('Enter your lastname: ')
                    age = int(input('Enter your age: '))
                    new_id = await add_student(conn, firstname, lastname, age)
                    print('Added student with id:', new_id)

                elif choose == '2':
                    students = await get_all_students(conn)
                    for row in students:
                        print(row['id'], row['first_name'], row['last_name'], row['age'])

                elif choose == '3':
                    student_id = int(input('Enter student id: '))
                    student = await get_student(conn, student_id)
                    if student is None:
                        print('Not found')
                    else:
                        print(dict(student))

                elif choose == '4':
                    student_id = int(input('Enter student id: '))
                    new_age = int(input('Enter new age: '))
                    if await update_age(conn, student_id, new_age):
                        print('Age updated')
                    else:
                        print('Student not found')

                elif choose == '5':
                    student_id = int(input('Enter student id: '))
                    if await delete_student(conn, student_id):
                        print('Student deleted')
                    else:
                        print('Student not found')

                elif choose == '0':
                    break

            except Exception as e:
                print('Error:', e)

    finally:
        await conn.close()


asyncio.run(main())