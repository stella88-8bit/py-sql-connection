import asyncpg
from config import DATABASE_URL

def get_connection():
    return asyncpg.create_pool(
        DATABASE_URL,
        min_size=2,
        max_size=10
    )

async def create_tables(pool):
    await pool.execute(
        '''
create table if not exists tgtasks (
    id serial primary key,
    title varchar(200) not null,
    description text null,
    priority int not null default 2 check (priority in (1, 2, 3)),
    is_done boolean not null default false,
    created_at timestamp not null default now()
    );'''
    )