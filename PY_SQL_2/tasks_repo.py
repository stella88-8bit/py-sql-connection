async def add_task(pool, title, description=None, priority=2):
    return await pool.fetchval(
        """
insert into tasks (title, description, priority)
values ($1, $2, $3)
returning id
""",
        title,
        description,
        priority,
    )


async def get_all_tasks(pool):
    tasks = await pool.fetch("select * from tasks;")

    return tasks


async def get_tasks_by_status(pool, is_done):
    tasks = await pool.fetch(
        "select * from tasks where is_done = $1 order by id;", is_done
    )

    return tasks


async def get_task(pool, task_id):
    task = await pool.fetchrow("select * from tasks where id = $1;", task_id)

    return task


async def count_tasks(pool):
    return await pool.fetchval("select count(*) from tasks;")


async def count_done(pool):
    return await pool.fetchval("select count(*) from tasks where is_done = true;")


async def update_title(pool, task_id, new_title):
    result = await pool.execute(
        "update tasks set title = $1 where id = $2;", new_title, task_id
    )

    return result == "UPDATE 1"


async def mark_done(pool, task_id):
    result = await pool.execute(
        "update tasks set is_done = true where id = $1;", task_id
    )

    return result == "UPDATE 1"


async def delete_task(pool, task_id):
    result = await pool.execute("delete from tasks where id = $1;", task_id)

    return result == "DELETE 1"
