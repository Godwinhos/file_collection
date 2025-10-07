
import os
with open("user_input", "w") as file:
    file.write("best in docker")
    if os.path.exists("user_input"):
        print("file exists")
    elif not os.path.exists("user_input"):
        with open("user_input", "w") as file:
            file.write("best in docker")
            print("file created successfully")
with open("user_input", "r") as file:
    content = file.read()
    print(content)
