# CRUD задач. conn — готовое соединение asyncpg, его передают снаружи.

# SQL-параметры передавай через $1, $2, ...; не подставляй значения f-строкой.

# TODO: INSERT title, description, priority; fetchval с RETURNING id вернёт id.

async def add_task(pool, title, description=None, priority=2):
    return await pool.fetchval(
        '''
insert into tgtasks (title, description, priority)
values ($1, $2, $3)
returning id;''',
        title, description, priority
    )
# TODO: SELECT через fetch; сортировка: is_done, priority (1–3), id.

async def get_all_tasks(pool):
    tasks = await pool.fetch('select * from tgtasks;')
    
    return tasks
# TODO: SELECT по id через fetchrow; вернуть Record или None.

async def get_task(pool, task_id):
    task = await pool.fetchrow('select * from tgtasks where id = $1;', task_id)

    return task

# TODO: UPDATE title по id через execute; по статусу UPDATE 0/1 вернуть False/True.

async def update_title(pool, task_id, new_title):
    result = await pool.execute(
        '''
update tgtasks set title = $1 when id = $2;''', new_title, task_id
    )

    return result == 'UPDATE 1'

# TODO: UPDATE is_done = TRUE по id через execute; вернуть False/True по статусу.

async def mark_done(pool, task_id):
    result = await pool.execute('update tgtasks set is_done = true where id = $1', task_id)
    return result == 'UPDATE 1'
# TODO: DELETE по id через execute; по статусу DELETE 0/1 вернуть False/True.

async def delete_task(pool, task_id):
    result = await pool.execute(
        '''
delete from tgtasks where id = $1''', task_id
    )

    return result == 'DELETE 1'