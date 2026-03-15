import os
from contextlib import contextmanager

COLORS=[
    (33,150,243),  #blue color
    (244,67,54),  #red
    (76,175,80), #green
    (255,152,0), #orange
    (121,85,72), #brown
    (158,158,158), #grey
    (96,125,139), #blue grey
    (233,30,99),#pink
    (0,188,212),#cyan
    (205,220,57),#lime
    (63,81,181),#indigo
    (139,195,74),#light green
    (255,193,7),#amber
    (255,87,34),#deep orange
    (103,58,183),#deep purple




]




def check_key_and_bool(config:dict,key:str)->bool:
    """Check the existence of the key and if it is true
    
    
    Args:
    config(dict):dict.
    
    key(str):key name to be checked
    
    Returns:
    bool:Return true only if the key exists in the dict and its value is true
    otherwise return false"""

    return key in config.keys()and config[key]


def uniquify_dir(path):

    filename,extension=os.path.splitext(path)
    counter=1

    while os.path.exists(path):
        path=f'{filename}-{counter}-{extension}'
        counter +=1
        return path
    
@contextmanager


def supress_stdout_strderr():
    """ Context manager to supress stdout and strderr"""
    #save the current file descriptors
    save_stdout=os.dup(1)
    save_strderr=os.dup(2)
    null_fd=os.open(os.devnull,os.O_RDWR)


    #redirct the stdout and strderr to /dev/null

    os.dup2(null_fd,1)
    os.dup2(null_fd,2)

    try:
        yield
    finally:
        #Restore the file descriptors
        os.dup2(save_stdout,1)
        os.dup2(save_strderr,2)
        #clean up

        os.close(null_fd)
        os.close(save_stdout)
        os.close(save_strderr)