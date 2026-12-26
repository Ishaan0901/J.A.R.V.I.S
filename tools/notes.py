from database.db import add_note, add_task, complete_task, get_notes, get_tasks
from langchain_core.tools import tool
from datetime import datetime


@tool
def get_current_datetime() -> dict:
    """Returns current day, date and time."""
    return {"now": datetime.now().strftime("%A, %Y-%m-%d %H:%M")}



@tool
def save_note(title:str, content:str)->dict:
    '''
    takes the notes from the user and saves them
    '''

    try:
        add_note(title,content)
        return {'success':'note saved successfully !'}
    except Exception as e:
        return {'error':f'error occured: {e}'}



@tool
def list_notes()->dict:
    '''
    returns the already saved notes
    '''

    try:
        notes=get_notes()
        return {'notes':[dict(n) for n in notes]}
    except Exception as e:
        return {'error':f'error occured :{e}'}



@tool
def create_task(description:str, due_time:str| None=None)->dict:
    '''
    create tasks in database by taking description and due_time as input from the user . due_time is in YYYY-MM-DD HH:MM format.
    '''

    try:
        add_task(description,due_time)
        return {'success':'succesfully created task...'}

    except Exception as e:
        return {'error':f'error occured {e}'}



@tool
def list_tasks(status:str="pending")->dict:
    '''
    lists the tasks from database based on their status.
    values of status can be "pending" or "done" where pending is the default value
    '''
    try:
        rows=get_tasks(status)
        return {'rows':[dict(r) for r in rows]}
    except Exception as e:
        return {'error':f'error occured :{e}'}



@tool
def finish_task(task_id:int)->dict:
    '''
    changes the status of a task to done by taking task_id as input
    '''

    try:
        task=complete_task(task_id)
        if not task:
            return {'error': 'task not found'}
        return {'success':f'task completed {task}'}
    except Exception as e:
        return {'error':f'error occured :{e}'}


NOTES_TOOLS = [save_note, list_notes, create_task, list_tasks, finish_task, get_current_datetime]