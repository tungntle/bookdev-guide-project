import os, subprocess
from google.genai import types

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

	try:
		working_dir_abs = os.path.abspath(working_directory)
		target = os.path.normpath(os.path.join(working_dir_abs, file_path))
		command = ["python", target]
		output = []

		if os.path.commonpath([working_dir_abs, target]) == working_dir_abs:
			valid_target_dir = os.path.commonpath([working_dir_abs, target])
		else:
			return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

		if not os.path.isfile(target):
			return f'Error: "{file_path}" does not exist or is not a regular file'

		if not target.endswith('.py'):
			return f'Error: "{file_path}" is not a Python file'

		if args:
			command.extend(args)

		result = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)
		if result.returncode != 0:
			output.append(f"Process exited with code {result.returncode}")
		if not result.stdout and not result.stderr:
			output.append("No output produced")

		if result.stdout:
			output.append(f"STDOUT: {result.stdout}")
		if result.stderr:
			output.append(f"STDERR: {result.stderr}")

		return "\n".join(output)

	except Exception as e:
		return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file within the working directory and returns its output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional list of arguments to pass to the Python script",
            ),
        },
        required=["file_path"],
    ),
)