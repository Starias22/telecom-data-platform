import subprocess

class PsqlClient:
    def __init__(self, user, host , db=None,env=None,variable_assignment:str | list[str]=None):
        command = [
                "psql",
                "-U", user,
                "-h", host,
                "-d", db if db is not None else user,
                "-v", "ON_ERROR_STOP=1"
                        ]
 
        if isinstance(variable_assignment, str):
            command.extend(["-v", variable_assignment])
        elif isinstance(variable_assignment, list):
            for assignment in variable_assignment:
                command.extend(["-v", assignment])
        
        self.command = command
        self.env = env

    def execute(self, input, is_sql_file=False):
        try:
            command = self.command if not is_sql_file else self.command+ ["-f", input]
            print(command)
            result = subprocess.run(
                        command,
                        input=input if not is_sql_file else None,
                        env=self.env,
                        capture_output=True,
                        text=True,
                        check=True
                        )
        except subprocess.CalledProcessError as e:
            raise RuntimeError(e.stderr) from e

        return result.stdout
  
if __name__ == "__main__":
    pass
