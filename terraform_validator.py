import subprocess
import tempfile
import os


def validate_terraform(terraform_code):

    with tempfile.TemporaryDirectory() as temp_dir:

        main_tf = os.path.join(temp_dir, "main.tf")

        with open(main_tf, "w") as file:
            file.write(terraform_code)

        result = subprocess.run(
            ["terraform", "fmt", "-check"],
            cwd=temp_dir,
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            return {
                "valid": False,
                "error": result.stderr or result.stdout
            }

        result = subprocess.run(
            ["terraform", "validate"],
            cwd=temp_dir,
            capture_output=True,
            text=True
        )

        return {
            "valid": result.returncode == 0,
            "error": result.stderr or result.stdout
        }
    
