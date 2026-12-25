# Пример работы asyncio: четыре функции ждут одновременно.
# Порядок вывода: salom, stop, ready, start. Всего около 4 секунд, а не 9.

import asyncio

# time в этом файле не используется.
# Важно: time.sleep() остановил бы всю программу, а asyncio.sleep() только одну функцию.
import time


# async def создаёт корутину: функцию, которую можно приостановить на await
async def function1():
    # ждём 4 секунды; в это время event loop выполняет другие корутины
    await asyncio.sleep(4)
    print("start")  # напечатается последним


async def function2():
    await asyncio.sleep(2)
    print("stop")  # вторым, примерно через 2 секунды


async def function3():
    await asyncio.sleep(2)
    print("ready")  # третьим, почти одновременно со stop


async def function4():
    await asyncio.sleep(1)
    print("salom")  # первым: ждёт меньше всех


async def main():

    # gather запускает все корутины вместе и ждёт, пока закончатся все.
    # Скобки function1() здесь не выполняют функцию сразу,
    # а создают корутину, которую выполнит event loop.
    await asyncio.gather(function1(), function2(), function3(), function4())


# точка входа: запускает event loop и main()
asyncio.run(main())
