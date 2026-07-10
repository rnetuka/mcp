import platform
import psutil
import subprocess


def get_cpu_name(os: str) -> str:
    if os == 'Windows':
        return get_cpu_name_windows()
    elif os == 'Linux':
        return get_cpu_name_linux()
    else:
        return 'Unknown'


def get_cpu_name_windows() -> str:
    output = subprocess.check_output(
        ['wmic', 'cpu', 'get', 'name'],
        text=True
    )
    lines = [l.strip() for l in output.splitlines() if l.strip() and l.strip() != 'Name']
    return lines[0] if lines else 'Unknown'


def get_cpu_name_linux() -> str:
    with open('/proc/cpuinfo', 'r') as f:
        for line in f:
            if 'model name' in line:
                return line.split(':')[1].strip()
        return 'Unknown'

def get_gpu_linux() -> list[str]:
    output = subprocess.check_output(['lspci'], text=True)
    gpus = [line for line in output.splitlines() if 'VGA' in line or '3D' in line]
    return gpus


def get_gpu_windows() -> list[str]:
    output = subprocess.check_output(['wmic', 'path', 'win32_VideoController', 'get', 'name'], text=True)
    gpus = [line.strip() for line in output.splitlines() if line.strip() and line.strip() != 'Name']
    return gpus


def get_system_info() -> dict:
    os = platform.system()
    cpu = {
        'name': get_cpu_name(os),
        'physical_cores': psutil.cpu_count(logical=False),
        'logical_cores': psutil.cpu_count(logical=True),
        'max_frequency_mhz': psutil.cpu_freq().max if psutil.cpu_freq() else None
    }
    ram_bytes = psutil.virtual_memory().total
    ram_gb = round(ram_bytes / (1024 ** 3), 1)

    if os == 'Windows':
        gpu = get_gpu_windows()
    elif os == 'Linux':
        gpu = get_gpu_linux()
    else:
        gpu = 'Unknown'

    return {
        'cpu': cpu,
        'ram': f'{ram_gb} GB',
        'gpu': gpu
    }


if __name__ == '__main__':
    info = get_system_info()
    print(info)
