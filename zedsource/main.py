import sys
import shlex
import subprocess
import os

print("""

███████╗███████╗██████╗░██████╗░░█████╗░░██████╗██╗░░██╗
╚════██║██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔════╝██║░░██║
░░███╔═╝█████╗░░██║░░██║██████╦╝███████║╚█████╗░███████║
██╔══╝░░██╔══╝░░██║░░██║██╔══██╗██╔══██║░╚═══██╗██╔══██║
███████╗███████╗██████╔╝██████╦╝██║░░██║██████╔╝██║░░██║
╚══════╝╚══════╝╚═════╝░╚═════╝░╚═╝░░╚═╝╚═════╝░╚═╝░░╚═╝
""")

def Run():

    while True:
        sys.stdout.write(">>> ")

        command = input()

        try:
            tokens = shlex.split(command)
        except Exception as e:
            raise e


        if command.strip().startswith("exit"):
            if(command[-1] == "0"):
                sys.exit(0)
            else:
                print("SyntaxError: parameter not found")
        elif command.strip().lower().startswith("echo"):
            if len(tokens) > 1:
                print("".join(tokens[1:]))
        elif command.strip().lower().startswith("cf"):
            with open(tokens[1], "w") as f:
                pass
        elif command.strip().lower().startswith("readfile"):
            with open(tokens[1], "r") as f:
                content = f.read()
                print(content)
        elif command.strip().lower().startswith("delete"):
            os.delete(tokens[1])
        else:
            try:
                subprocess.run(tokens)
            except FileNotFoundError:
                print(f"{tokens[0]}: command not found")
            except Exception as e:
                print(f"{e} ran into an error.")
            continue

if __name__ == '__main__':
    Run()