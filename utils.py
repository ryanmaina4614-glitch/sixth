import subprocess
import platform

def unzip_with_7z(zip_file_path, dest_path, password):
    os_type = platform.system()
    
    if isinstance(password, bytes):
        password = password.decode('utf-8')
    
    cmd_output = ""
    
    def run7z(cmd_args):
        try:
            return subprocess.run(cmd_args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        except FileNotFoundError:
            # fall back to a common install location on Windows
            if os_type == 'Windows':
                alt = r"C:\Program Files\7-Zip\7z.exe"
                try:
                    return subprocess.run([alt] + cmd_args[1:], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                except FileNotFoundError:
                    raise
            else:
                raise

    if os_type == 'Darwin':  # macOS
        result = run7z(['7za', 'x', '-p' + password, '-o' + dest_path, zip_file_path])
        cmd_output = result.stdout + result.stderr
    elif os_type == 'Windows':  # Windows
        result = run7z(['7z', 'x', '-p' + password, '-o' + dest_path, zip_file_path])
        cmd_output = result.stdout + result.stderr
    elif os_type == 'Linux':  # Linux
        result = run7z(['7z', 'x', '-p' + password, '-o' + dest_path, zip_file_path])
        cmd_output = result.stdout + result.stderr
    else:
        print(f"Unsupported OS type: {os_type}")
        return False

    if "Everything is Ok" in cmd_output:
        print(f"Successfully extracted all files to {dest_path} with password {password}")
        return True
    else:
        return False
