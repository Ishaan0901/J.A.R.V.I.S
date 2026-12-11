import psutil
import platform
from langchain_core.tools import tool
GB=(1024**3)


#               Tool to check CPU Status...
@tool
def get_cpu_usage():
    ''' check and return the CPU percentage of the system '''
    
    cpu_per = psutil.cpu_percent(interval=1)  
 
    return {"cpu_percent": cpu_per}


#               Tool To check RAM status...
@tool 
def get_ram_usage():
    '''Check and return the RAM status'''

    mem = psutil.virtual_memory()

    total_in_system = round(mem.total / GB ,2)
    total_free = round(mem.available / GB ,2)
    total_used = round(mem.used / GB ,2)
    per_used =  mem.percent 

    return {
        'total_GB':total_in_system,
        'total_GB_available':total_free,
        'total_GB_used':total_used,
        'percentage_used':per_used
    }


#               Tool to check disk usage...
@tool
def get_disk_usage(path: str = "C:\\"):
    '''Return disk usage in GB and percent. path is a drive like C:\\ or D:\\.'''

    dsk=psutil.disk_usage(path)

    total_disk_space=round(dsk.total /GB,2)
    disk_space_used=round(dsk.used /GB,2)
    disk_space_free=round(dsk.free /GB,2)
    disk_percent_used=dsk.percent 

    return {'total_disk_space_GB':total_disk_space,
            'disk_space_used_GB':disk_space_used,
            'disk_space_free_GB':disk_space_free,
            'disk_percent_used':disk_percent_used
            }


#               Tool to get system information...
@tool 
def get_system_info():
    '''Checks and returns the information about the system'''

    system_name=platform.system()    
    system_version=platform.release()  
    CPU_name=platform.processor()

    return {
        'system_name':system_name,
        'system_version':system_version,
        'CPU_name':CPU_name
    }


SYSTEM_TOOLS = [get_cpu_usage,get_disk_usage,get_ram_usage,get_system_info]


#               Testing if all the tools are working...

if __name__ == "__main__":
    print(get_cpu_usage.invoke({}))
    print(get_ram_usage.invoke({}))
    print(get_disk_usage.invoke({"path": "C:\\"}))
    print(get_system_info.invoke({}))

