async def add_student(conn, first_name, last_name, age):
    return await conn.fetchval('''
        insert into students (first_name, last_name, age)
        values ($1, $2, $3)
        returning id
    ''', first_name, last_name, age)


async def get_all_students(conn):
    return await conn.fetch('''
        select * from students
        order by id
    ''')


async def get_student(conn, student_id):
    return await conn.fetchrow('''
        select * from students
        where id = $1
    ''', student_id)


async def update_age(conn, student_id, new_age):
    status = await conn.execute('''
        update students
        set age = $1
        where id = $2
    ''', new_age, student_id)
    return status == 'UPDATE 1'


async def delete_student(conn, student_id):
    status = await conn.execute('''
        delete from students
        where id = $1
    ''', student_id)
    return status == 'DELETE 1'