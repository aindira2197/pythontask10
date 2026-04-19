class TimeoutManager:
    def __init__(self):
        self.timeouts = []

    def add_timeout(self, timeout):
        self.timeouts.append(timeout)

    def remove_timeout(self, timeout):
        self.timeouts.remove(timeout)

    def check_timeouts(self):
        current_time = time.time()
        for timeout in self.timeouts:
            if timeout['time'] < current_time:
                print(f"Timeout: {timeout['name']}")

    def start(self):
        while True:
            self.check_timeouts()
            time.sleep(1)

import time
import threading

timeout_manager = TimeoutManager()

def add_timeout(name, timeout):
    timeout_manager.add_timeout({'name': name, 'time': time.time() + timeout})

def remove_timeout(name):
    for timeout in timeout_manager.timeouts:
        if timeout['name'] == name:
            timeout_manager.remove_timeout(timeout)

thread = threading.Thread(target=timeout_manager.start)
thread.start()

add_timeout('test', 5)
time.sleep(6)
remove_timeout('test')

class Task:
    def __init__(self, name, timeout):
        self.name = name
        self.timeout = timeout

    def run(self):
        time.sleep(self.timeout)
        print(f"Task {self.name} finished")

def run_task(task):
    threading.Thread(target=task.run).start()

task = Task('test', 5)
run_task(task)

import signal

class SignalTimeout:
    def __init__(self, seconds):
        self.seconds = seconds

    def timeout_handler(self, signum, frame):
        raise TimeoutError()

    def start(self):
        signal.signal(signal.SIGALRM, self.timeout_handler)
        signal.alarm(self.seconds)

    def stop(self):
        signal.alarm(0)

def run_with_timeout(func, args, seconds):
    signal_timeout = SignalTimeout(seconds)
    signal_timeout.start()
    try:
        func(*args)
    except TimeoutError:
        print(f"Timeout after {seconds} seconds")
    finally:
        signal_timeout.stop()

def test_function():
    time.sleep(5)
    print("Test function finished")

run_with_timeout(test_function, [], 3)