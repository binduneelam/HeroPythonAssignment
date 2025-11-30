import psutil

CPU_THRESHOLD = 80

def monitor_cpu_usage():

    print("Starting CPU usage monitoring... Press Ctrl+C to exit.")

    try:

        while True:

            cpu_usage = psutil.cpu_percent(interval=1)

            print(f"CPU Usage: {cpu_usage}%")

            if cpu_usage > CPU_THRESHOLD:

                print(f"ALERT: CPU usage is HIGH! Current usage: {cpu_usage}%")

            else:

                print(f"CPU usage is normal: {cpu_usage}%")

    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")

    except Exception as e:
            print(f"An error occurred: {e}")
            
        

if __name__ == "__main__":
    monitor_cpu_usage()
