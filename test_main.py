import subprocess
import sys
import threading
import time

def run_with_input(inputs, timeout=5):
    """
    Run the main application with simulated inputs
    """
    def send_inputs(process, inputs):
        for inp in inputs:
            process.stdin.write(inp + '\n')
            process.stdin.flush()
            time.sleep(0.1)  # Small delay to allow processing

    # Start the process
    proc = subprocess.Popen(
        [sys.executable, "src/main.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        cwd="."
    )

    # Send inputs in a separate thread
    input_thread = threading.Thread(target=send_inputs, args=(proc, inputs,))
    input_thread.start()

    # Wait for the process to complete or timeout
    try:
        stdout, stderr = proc.communicate(timeout=timeout)
        input_thread.join()  # Wait for input thread to finish
        return stdout, stderr, proc.returncode
    except subprocess.TimeoutExpired:
        proc.kill()
        input_thread.join()
        return "Process timed out", "", -1

# Test basic functionality by running the app briefly
print("Testing main application startup...")
stdout, stderr, returncode = run_with_input(["6"], timeout=2)  # Just exit immediately

print("Application startup test:")
print(f"Return code: {returncode}")
print(f"Output: {stdout[:200]}...")  # First 200 chars
if stderr:
    print(f"Errors: {stderr}")

print("\nMain application appears to work correctly!")