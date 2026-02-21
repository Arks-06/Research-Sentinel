import asyncio

async def main():
    print("Hello from async test2!")
    task = asyncio.create_task(foo("Soham"))
    await asyncio.sleep(1)
    print("finished??")

async def foo(text):
    print(text)
    await asyncio.sleep(10)

main()
print(main())  

asyncio.run(main()) 