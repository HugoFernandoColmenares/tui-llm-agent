import subprocess
import tempfile
import os

class CodeExecutor:
    def __init__(self, config):
        self.max_lines = config.get("max_lines", 50)
        self.timeout = config.get("timeout", 30)

    def execute(self, code):
        try:
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
                f.write(code)
                temp_path = f.name

            result = subprocess.run(
                ['python', temp_path],
                capture_output=True, text=True, timeout=self.timeout
            )
            os.unlink(temp_path)

            return {"success": result.returncode == 0, 
                    "output": result.stdout if result.returncode == 0 else result.stderr}
        except Exception as e:
            return {"success": False, "error": str(e)}