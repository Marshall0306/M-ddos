import requests
import threading
import argparse
from colorama import Fore, Style, init
from time import sleep
import pyfiglet  

init(autoreset=True)


banner = pyfiglet.figlet_format("M-DDoS", font="slant")
print(Fore.CYAN + banner)
print(Fore.YELLOW + "Educational DDoS Simulation Tool | By Marshall\n")


parser = argparse.ArgumentParser(description="M-DDoS: Educational DDoS Simulation Tool")
parser.add_argument("url", help="Target URL (your local server)")
parser.add_argument("-t", "--threads", type=int, default=10, help="Number of concurrent threads")
parser.add_argument("-r", "--requests", type=int, default=100, help="Requests per thread")
parser.add_argument("-s", "--safe", action="store_true", help="Enable safe demo mode (limited requests)")
args = parser.parse_args()

url = args.url
threads_count = args.threads
requests_per_thread = args.requests

if args.safe:
    print(Fore.YELLOW + "Safe demo mode enabled: requests per thread limited to 5\n")
    requests_per_thread = min(requests_per_thread, 5)

lock = threading.Lock()
total_sent = 0
total_errors = 0

def send_requests(thread_id):
    global total_sent, total_errors
    for i in range(requests_per_thread):
        try:
            response = requests.get(url)
            with lock:
                total_sent += 1
            print(Fore.GREEN + f"[Thread {thread_id}] Request {i+1} sent! Status code: {response.status_code}")
        except Exception as e:
            with lock:
                total_errors += 1
            print(Fore.RED + f"[Thread {thread_id}] Error: {e}")
        sleep(0.01)


threads = []
print(Fore.CYAN + f"Starting simulation: {threads_count} threads, {requests_per_thread} requests per thread\n")
for i in range(threads_count):
    t = threading.Thread(target=send_requests, args=(i+1,))
    t.start()
    threads.append(t)


for t in threads:
    t.join()


print(Style.BRIGHT + Fore.MAGENTA + "\nSimulation complete!")
print(Fore.CYAN + f"Total requests sent: {total_sent}")
print(Fore.RED + f"Total errors: {total_errors}")
success_rate = (total_sent / (total_sent + total_errors) * 100) if (total_sent + total_errors) > 0 else 0
print(Fore.GREEN + f"Success rate: {success_rate:.2f}%")
