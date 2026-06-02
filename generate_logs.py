import random

codes = [200, 404, 500]

with open("sample.log", "w") as f:

    for i in range(1000):

        hour = random.randint(10, 23)
        minute = random.randint(10, 59)

        code = random.choice(codes)

        line = f'127.0.0.1 - - [10/Oct/2025:{hour}:{minute}:20] "GET /index HTTP/1.1" {code}\n'

        f.write(line)

print("Log file generated")