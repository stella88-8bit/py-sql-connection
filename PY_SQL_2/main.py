import asyncio

from db import get_connection, create_tables
from tasks_repo import add_task, get_all_tasks

async def main():
    async with get_connection() as pool:
        await create_tables(pool)
        while True:
            print('''
===== TODO =====
1. Show all tasks
2. Show not done tasks
3. Add a task
4. Show one task
5. Change a title
6. Mark as dote
7. Delete a task
0. Exit
''')
            choose = input('Choose option: ')

            if choose == '1':
                data = await get_all_tasks(pool)

                if not data:
                    print('No tasks')

                for task in data:
                    status = f'{'[ ]' if not task['is_done'] else '[x]'}'
                    priority = ''
                    if task['priority'] == 1:
                        priority = 'high'
                    elif task['priority'] == 2:
                        priority = 'medium'
                    else:
                        priority = 'low'

                    print(status + ' ' + task['title'])

            elif choose == '2':
                pass

            elif choose == '3':
                title = input('Enter task title: ')
                description = input('Enter task description: ')
                priority = int(input('Enter task priority from 1 to 3: '))

                response = await add_task(pool, title, description, priority)
                print('Task added!' if response == 'INSERT 0 1' else 'ERROR')

            elif choose == '0':
                break

            else:
                print('Error! Try again.')
                break

asyncio.run(main())